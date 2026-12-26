"""VMR0017 / ACM0002 v22.0 calculation.

This is not the VMR0015 drinking-water engine. The equations are the ones
issue 7708 checked:

- ACM0002 Eq. 11 baseline, Eq. 12-13 retrofit / rehabilitation / replacement,
  Eq. 7 and Eq. 9 reservoir, Eq. 2-6 geothermal.
- VMR0017 Eq. 17 net reductions, Eq. 18 fire suppression, Eq. 19 greenfield
  leakage, Eq. 20 capacity-addition leakage.
- VT0011 v1.0 paragraph 86 weights, and paragraph 86 Case 2 for grid charging.
- VCS Standard v5.0 section 3.14.4: AR5 GWP, CH4 = 28.
"""

import math

GWP_CH4 = 28
EF_RES = 100  # kg CO2e/MWh, VMR0017 section 9.1. Not the ACM0002 value of 90.

# g CO2e/kWh. VMR0017 table of embodied factors. "other" is the only override.
EF_EMBODIED = {
    "hydro": 21,
    "wind": 13,
    "solar": 43,
    "geothermal": 37,
    "wave": 8,
    "tidal": 8,
    "ocean": 8,
}


def weights(technology, crediting_period, ldc_option):
    """VT0011 paragraph 86. The two weights always sum to 1."""
    if ldc_option:
        return 1.0, 0.0
    if technology in ("wind", "solar"):
        table = {1: (0.50, 0.50), 2: (0.40, 0.60), 3: (0.30, 0.70)}
    else:
        table = {1: (0.40, 0.60), 2: (0.25, 0.75), 3: (0.25, 0.75)}
    return table[crediting_period]


def historical(annual_mwh, entered_mean, entered_sigma):
    """ACM0002 Eq. 14. Sample standard deviation of the annual series.

    A series shorter than two years cannot define a sample standard deviation,
    so the entered mean and sigma are used. They are not a silent zero.
    """
    values = [v for v in annual_mwh if v is not None]
    if len(values) < 2:
        return entered_mean, entered_sigma
    n = len(values)
    mean = sum(values) / n
    variance = sum((v - mean) ** 2 for v in values) / (n - 1)
    return mean, math.sqrt(variance)


def embodied(technology, other_value):
    if technology == "other":
        return other_value
    return EF_EMBODIED[technology]


def project_electricity(project_type, eg_facility, eg_historical, sigma, report_year, date_baseline, eg_add):
    """Returns (EG_PJ,y, electricity used in the leakage term)."""
    if project_type == "greenfield":
        # VMR0017 Eq. 19 uses EG_facility,y
        return eg_facility, eg_facility
    if project_type == "capacity_addition":
        # VMR0017 Eq. 20 uses EG_PJ_Add,y
        return eg_add, eg_add
    # retrofit, rehabilitation, replacement. ACM0002 Eq. 12 until the
    # baseline date, Eq. 13 after it (credited electricity is zero).
    if report_year >= date_baseline:
        eg = 0.0
    else:
        eg = max(0.0, eg_facility - eg_historical - sigma)
    return eg, eg


def geothermal(plant, w_co2, w_ch4, m_steam, m_in, m_out, m_working, gwp_working):
    """ACM0002 Eq. 2 sums the dry/flash and binary terms. Eq. 6 is mass times GWP.

    CH4 uses AR5 GWP 28. The working-fluid GWP is its own value, not the CH4 GWP.
    A term is zero when its quantity is zero, so a dry plant and a binary plant
    can both be reported in the same year.
    """
    factor = w_co2 + w_ch4 * GWP_CH4
    return factor * m_steam + (m_in - m_out) * factor + m_working * gwp_working


def calculate(d):
    """One monitoring report. Returns a dict. Nothing here is VMR0015 math."""
    technology = d["technology"]
    project_type = d["projectType"]
    w_om, w_bm = weights(technology, d["creditingPeriod"], d.get("ldcOption", 0))
    ef_cm = w_om * d["efom"] + w_bm * d["efbm"]
    eg_hist, sigma = historical(d.get("years") or [], d.get("eghist", 0.0), d.get("sigma", 0.0))
    # Twelve monthly meter readings. If any month is entered, the period total
    # is their sum. A blank table falls back to the single EG_facility,y field.
    monthly = sum(d.get("months") or [])
    eg_facility = monthly if monthly > 0 else d["egfacility"]
    eg_pj, elec_le = project_electricity(
        project_type,
        eg_facility,
        eg_hist,
        sigma,
        d.get("reportYear", 0),
        d.get("dateBaselineRetrofit", 0),
        d.get("egadd", 0.0),
    )
    ef_emb = embodied(technology, d.get("efother", 0.0))
    leakage = elec_le * ef_emb * 0.001

    # Eq. 8: up to three reservoirs. Extra plants count only when the
    # integrated-project flag (ACM0002 para 9(d)) is set. Zeros leave a
    # single-reservoir project unchanged.
    integrated = 1 if d.get("integrated") else 0
    capacity = d.get("capacity", 0.0) + integrated * (d.get("cap2", 0.0) + d.get("cap3", 0.0))
    resarea = d.get("resarea", 0.0) + integrated * (d.get("area2", 0.0) + d.get("area3", 0.0))
    teg = d.get("teg", 0.0) + integrated * (d.get("teg2", 0.0) + d.get("teg3", 0.0))

    power_density = None
    pe_hp = 0.0
    applicable = True
    reason = ""
    if technology == "hydro" and d.get("reservoir"):
        denom = resarea - d.get("abl", 0.0)
        if denom <= 0:
            applicable = False
            reason = "reservoir area is missing, so power density is not demonstrated"
        else:
            power_density = (capacity - d.get("capbl", 0.0)) / denom
            if power_density <= 4 and not integrated:
                applicable = False
                reason = "power density is at or below 4 W/m2 and ACM0002 para 9(d) is not documented"
            elif 4 < power_density <= 10:
                pe_hp = EF_RES * teg / 1000.0

    # VMR0017 Table 1, as stated in issue 7708. Wave, tidal and ocean are not
    # given that rule there, so this gate does not invent one for them.
    if True:
        if technology == "hydro" and (capacity > 15 or not d.get("ldcCountry")):
            applicable = False
            reason = reason or "VMR0017 Table 1: hydro is up to 15 MW and LDC only"
        if technology in ("wind", "solar", "geothermal") and d.get("income") == "high":
            applicable = False
            reason = reason or "VMR0017 Table 1: technology is limited to low, lower-middle and upper-middle income"

    # One report is one period. YYYYMMDD numbers, not necessarily a calendar year.
    # A blank pair does not fail. An end on or before the start does.
    p_start = d.get("periodStart") or 0
    p_end = d.get("periodEnd") or 0
    if p_start and p_end and p_end <= p_start:
        applicable = False
        reason = reason or "monitoring period end is not after the start"

    # TOOL03 v03.0. Option B is energy (GJ) times EF (tCO2/GJ). Option A is
    # mass (t) times carbon fraction times 44/12. Up to three fuels each.
    # Biomass co-firing is not an example: ACM0002 para 12(b) excludes it.
    if d.get("cofire"):
        opt_b = (
            d.get("fuelqty", 0.0) * d.get("fuelef", 0.0)
            + d.get("fuelb2", 0.0) * d.get("efb2", 0.0)
            + d.get("fuelb3", 0.0) * d.get("efb3", 0.0)
        )
        opt_a = (44.0 / 12.0) * (
            d.get("massa1", 0.0) * d.get("wca1", 0.0)
            + d.get("massa2", 0.0) * d.get("wca2", 0.0)
            + d.get("massa3", 0.0) * d.get("wca3", 0.0)
        )
        pe_ff = opt_b + opt_a
    else:
        pe_ff = 0.0
    pe_gp = geothermal(
        d.get("geoType", "not_geothermal"),
        d.get("wco2", 0.0),
        d.get("wch4", 0.0),
        d.get("msteam", 0.0),
        d.get("minflow", 0.0),
        d.get("moutflow", 0.0),
        d.get("mworking", 0.0),
        d.get("gwpWorking", 0.0),
    ) if technology == "geothermal" else 0.0
    # Grid charging uses VT0011 Case 2: w_OM = 1, so the factor is EF_OM.
    # Project consumption TDL is 0.20 unless a grid-specific value is supplied.
    tdl_bess = d.get("tdlbess", 0.20)
    tdl_psp = d.get("tdlpsp", 0.20)
    pe_bess = d.get("ecbess", 0.0) * d["efom"] * (1 + tdl_bess)
    pe_psp = d.get("ecpsp", 0.0) * d["efom"] * (1 + tdl_psp)
    # Up to three release events. A single mass field still works when the
    # event rows are blank.
    released = d.get("massfss", 0.0) + d.get("rel2", 0.0) + d.get("rel3", 0.0)
    pe_fss = (released / 1000.0) * d.get("gwpfss", 0.0)
    pe_fossil = d.get("fossilmwh", 0.0) * d["efom"]
    pe = pe_ff + pe_gp + pe_hp + pe_bess + pe_psp + pe_fss + pe_fossil

    be = eg_pj * ef_cm
    raw = be - pe - leakage
    charged = d.get("ecbess", 0.0) + d.get("ecpsp", 0.0) + d.get("fossilmwh", 0.0)
    blocked = eg_facility > 0 and charged > 0.02 * eg_facility
    prior = d.get("priorNegative", 0.0)

    if not applicable:
        mint = 0.0
        carry = prior
    elif blocked:
        # No issuance this period. A negative result is still carried.
        mint = 0.0
        carry = prior + max(0.0, -raw)
    else:
        net = raw - prior
        if net >= 0:
            mint = net
            carry = 0.0
        else:
            mint = 0.0
            carry = -net

    return {
        "w_om": w_om,
        "w_bm": w_bm,
        "ef_cm": ef_cm,
        "eg_historical": eg_hist,
        "sigma": sigma,
        "eg_pj": eg_pj,
        "ef_embodied": ef_emb,
        "ef_res": EF_RES,
        "gwp_ch4": GWP_CH4,
        "power_density": power_density,
        "pe_hp": pe_hp,
        "pe_gp": pe_gp,
        "pe_bess": pe_bess,
        "pe_psp": pe_psp,
        "pe": pe,
        "be": be,
        "leakage": leakage,
        "raw": raw,
        "applicable": applicable,
        "blocked": blocked,
        "mint": mint,
        "carry": carry,
        "reason": reason,
    }
