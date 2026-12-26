"""Review cases from issue 7708. Each expected number is the review's number."""

import unittest
from engine import calculate


def base(**kw):
    d = {
        "technology": "hydro",
        "projectType": "greenfield",
        "creditingPeriod": 1,
        "ldcOption": 0,
        "efom": 0.8,
        "efbm": 0.5,
        "egfacility": 50000,
        "capacity": 12,
        "ldcCountry": True,
        "reservoir": 0,
        "cofire": 0,
        "fuelqty": 0,
        "fuelef": 0,
        "checkTable1": False,
    }
    d.update(kw)
    return d


class ReviewCases(unittest.TestCase):
    def test_rehabilitation_not_the_full_metered_quantity(self):
        # 60,000 - (45,000 + 3,000) = 12,000 MWh credited.
        # BE 7,440; leakage 252; ER 7,188. The old policy minted 37,200 of baseline.
        r = calculate(base(
            projectType="rehabilitation",
            egfacility=60000,
            eghist=45000,
            sigma=3000,
            reportYear=2030,
            dateBaselineRetrofit=2035,
            efom=0.62,
            efbm=0.62,
        ))
        self.assertAlmostEqual(r["eg_pj"], 12000)
        self.assertAlmostEqual(r["be"], 7440)
        self.assertAlmostEqual(r["leakage"], 252)
        self.assertAlmostEqual(r["mint"], 7188)

    def test_after_baseline_retrofit_date_credits_nothing(self):
        r = calculate(base(
            projectType="rehabilitation",
            egfacility=60000,
            eghist=45000,
            sigma=3000,
            reportYear=2036,
            dateBaselineRetrofit=2035,
            efom=0.62,
            efbm=0.62,
        ))
        self.assertEqual(r["eg_pj"], 0)
        self.assertEqual(r["mint"], 0)

    def test_historical_sigma_is_the_sample_standard_deviation(self):
        # mean 45,000; values 42,000 and 48,000; sample sigma = 3,000 * sqrt(2)? 
        # (42000-45000)^2 = 9e6, (48000-45000)^2 = 9e6, /1 = 18e6, sqrt = 4242.640687
        # Use the review's own 45,000 and 3,000 as entered values when no series.
        r = calculate(base(
            projectType="rehabilitation",
            egfacility=60000,
            years=[42000, 48000],
            reportYear=2030,
            dateBaselineRetrofit=2035,
            efom=0.62,
            efbm=0.62,
        ))
        self.assertAlmostEqual(r["eg_historical"], 45000)
        self.assertAlmostEqual(r["sigma"], (18e6) ** 0.5)

    def test_hydro_first_period_weights_not_half(self):
        # 0.40/0.60 -> EF 0.62 -> BE 31,000 -> leakage 1,050 -> 29,950.
        # 0.50/0.50 would have minted 31,450.
        r = calculate(base())
        self.assertEqual((r["w_om"], r["w_bm"]), (0.40, 0.60))
        self.assertAlmostEqual(r["mint"], 29950)

    def test_hydro_outside_an_ldc_mints_nothing(self):
        r = calculate(base(ldcCountry=False))
        self.assertEqual(r["mint"], 0)

    def test_wind_first_period_is_half(self):
        r = calculate(base(technology="wind", reservoir=0))
        self.assertEqual((r["w_om"], r["w_bm"]), (0.50, 0.50))

    def test_second_period_other_technologies(self):
        r = calculate(base(creditingPeriod=2))
        self.assertEqual((r["w_om"], r["w_bm"]), (0.25, 0.75))

    def test_ldc_option_is_operating_margin_only(self):
        r = calculate(base(ldcOption=1))
        self.assertEqual((r["w_om"], r["w_bm"]), (1.0, 0.0))

    def test_geothermal_terms_sum_and_working_fluid_gwp_is_separate(self):
        # Dry term 12,000 plus binary steam term 0 plus 2 t * GWP 1,300 = 2,600.
        r = calculate(base(
            technology="geothermal",
            wco2=0.01,
            wch4=0.0005,
            msteam=500000,
            mworking=2,
            gwpWorking=1300,
            egfacility=0,
            efom=0,
            efbm=0,
        ))
        self.assertAlmostEqual(r["pe_gp"], 12000 + 2600)
        # (0.01 + 0.0005*28) * 500,000 = 12,000. GWP 25 would give 11,250.
        r = calculate(base(
            technology="geothermal",
            geoType="dry_or_flash",
            wco2=0.01,
            wch4=0.0005,
            msteam=500000,
            egfacility=0,
            efom=0,
            efbm=0,
        ))
        self.assertAlmostEqual(r["pe_gp"], 12000)
        self.assertEqual(r["gwp_ch4"], 28)

    def test_bess_uses_operating_margin_and_twenty_percent_loss(self):
        # 500 * 0.9 * 1.20 = 540. The old policy used EF_CM and got 390.
        r = calculate(base(ecbess=500, tdlbess=0.20, efom=0.9, efbm=0.4, egfacility=50000))
        self.assertAlmostEqual(r["pe_bess"], 540)

    def test_two_percent_rule_blocks_issuance_and_keeps_a_negative(self):
        blocked = calculate(base(ecbess=2000, egfacility=50000))  # 4%
        self.assertTrue(blocked["blocked"])
        self.assertEqual(blocked["mint"], 0)
        negative = calculate(base(
            ecbess=2000, egfacility=50000, efom=0, efbm=0, fuelqty=0,
        ))
        # BE is 0 because EF is 0, PE_BESS = 2000 * 0 * 1.2 = 0, leakage still 1050.
        self.assertLess(negative["raw"], 0)
        self.assertGreater(negative["carry"], 0)

    def test_negative_result_is_not_floored_away(self):
        first = calculate(base(egfacility=0, efom=0.8, efbm=0.5, ecpsp=1000, tdlpsp=0.20))
        self.assertEqual(first["mint"], 0)
        self.assertAlmostEqual(first["carry"], 1000 * 0.8 * 1.20)  # PE_PSP, no generation, no leakage
        second = calculate(base(priorNegative=first["carry"]))
        self.assertAlmostEqual(second["mint"], 29950 - first["carry"])

    def test_power_density_at_or_below_4_does_not_mint(self):
        # 12 MW / 4 km2 = 3 W/m2. The old policy minted about 29,950 with PE_HP = 0.
        r = calculate(base(reservoir=1, capacity=12, capbl=0, resarea=4, abl=0, teg=50000, egfacility=50000))
        self.assertAlmostEqual(r["power_density"], 3)
        self.assertFalse(r["applicable"])
        self.assertEqual(r["mint"], 0)

    def test_blank_reservoir_area_does_not_mint(self):
        r = calculate(base(reservoir=1, capacity=12, capbl=0, resarea=0, abl=0, teg=52000))
        self.assertFalse(r["applicable"])
        self.assertEqual(r["mint"], 0)

    def test_reservoir_between_4_and_10_uses_100_not_90(self):
        # PD = 8. PE = 100 * 52,000 / 1000 = 5,200. Using 90 would be 4,680 (+520 ER).
        r = calculate(base(
            reservoir=1, capacity=12, capbl=4, resarea=2, abl=1, teg=52000, egfacility=50000,
        ))
        self.assertAlmostEqual(r["power_density"], 8)
        self.assertAlmostEqual(r["pe_hp"], 5200)
        self.assertEqual(r["ef_res"], 100)

    def test_embodied_factor_is_not_a_free_zero(self):
        r = calculate(base(technology="solar"))
        self.assertEqual(r["ef_embodied"], 43)
        self.assertAlmostEqual(r["leakage"], 50000 * 43 * 0.001)

    def test_table_1_hydro_above_15_mw_does_not_mint(self):
        r = calculate(base(checkTable1=True, capacity=20, ldcCountry=1))
        self.assertFalse(r["applicable"])
        self.assertEqual(r["mint"], 0)

    def test_table_1_high_income_wind_does_not_mint(self):
        r = calculate(base(checkTable1=True, technology="wind", income="high", capacity=10))
        self.assertFalse(r["applicable"])
        self.assertEqual(r["mint"], 0)

    def test_tool03_option_a_and_option_b_add(self):
        # Option B: 10 GJ * 0.05 t/GJ = 0.5 t. Option A: 12 t * 0.5 * 44/12 = 22 t.
        plain = calculate(base())
        fired = calculate(base(
            cofire=1, fuelqty=10, fuelef=0.05, massa1=12, wca1=0.5,
        ))
        self.assertAlmostEqual(fired["pe"] - plain["pe"], 0.5 + 22.0)
        self.assertAlmostEqual(fired["mint"], plain["mint"] - 22.5)

    def test_period_end_on_or_before_start_does_not_mint(self):
        r = calculate(base(periodStart=20260101, periodEnd=20260101))
        self.assertFalse(r["applicable"])
        self.assertEqual(r["mint"], 0)
        ok = calculate(base(periodStart=20260101, periodEnd=20261231))
        self.assertTrue(ok["applicable"])

    def test_monthly_readings_replace_the_single_total(self):
        # 12 months of 5,000 MWh. The typed annual field is ignored.
        r = calculate(base(egfacility=1, months=[5000] * 12, efom=0.62, efbm=0.62))
        # greenfield hydro, weights 0.40/0.60, both factors 0.62 so EF is 0.62
        # BE = 60,000 * 0.62 = 37,200; leakage 60,000 * 21 * 0.001 = 1,260; ER 35,940
        self.assertAlmostEqual(r["eg_pj"], 60000)
        self.assertAlmostEqual(r["mint"], 35940)

    def test_integrated_reservoirs_sum_three_plants(self):
        # Two extra reservoirs. Combined area 6 km2, combined cap 12 MW, PD = 2.
        # PD at or below 4 still does not issue, even when the flag is set,
        # unless... the review allows para 9(d) to pass the applicability gate.
        # PE_HP still follows the 4 to 10 band on the combined density.
        # Combined PD = 12/3 = 4 exactly, so PE_HP is 0 and the flag keeps it applicable
        # only when PD is at or below 4 AND integrated. PD == 4 is blocked by the
        # inequality in the single-plant rule; with the flag, applicability stays
        # and PE_HP stays 0 because the band is (4, 10].
        blocked = calculate(base(
            reservoir=1, capacity=12, resarea=4, capbl=0, abl=0, teg=52000,
            efom=0.62, efbm=0.62,
        ))
        self.assertEqual(blocked["mint"], 0)
        # Combined: 8 MW + 4 MW over 1 km2 + 0.5 km2 => PD = 12/1.5 = 8.
        # TEG 40,000 + 12,000. PE_HP = 100 * 52,000 / 1000 = 5,200.
        r = calculate(base(
            reservoir=1, integrated=1,
            capacity=8, resarea=1, teg=40000,
            cap2=4, area2=0.5, teg2=12000,
            capbl=0, abl=0,
            efom=0.62, efbm=0.62, egfacility=50000,
        ))
        self.assertAlmostEqual(r["pe_hp"], 5200)


if __name__ == "__main__":
    unittest.main()
