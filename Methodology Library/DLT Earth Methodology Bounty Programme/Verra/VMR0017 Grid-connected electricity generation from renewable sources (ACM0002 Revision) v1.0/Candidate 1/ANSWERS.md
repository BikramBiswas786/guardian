# Answers to the five questions in issue 7708

These answers are the choices this resubmission implements. They are not a claim that Verra has confirmed them.

## 1. Which VCS template variant?

v5.0A is the variant this policy file runs: projects with a start date before 1 July 2027. v5.0B is the same VMR0017 equations with the v5.0B templates, for a start date on or after that day. The twelve templates are the ones already shared. This file embeds the v5.0A Project Description, Monitoring Report, Validation Report and Verification Report. It does not embed the joint templates, because the review asked for validation and then verification as separate steps.

## 2. Is the policy hydropower-only?

No. The forms accept hydro, wind, solar, geothermal, wave, tidal, ocean, and a technology that is not in the embodied-factor table. The review's Table 1 gate is on by default: hydro only up to 15 MW and only in an LDC; wind, solar and geothermal not in a high-income country. Wave, tidal and ocean are not given that sentence in the review, so the gate does not add a rule for them.

Retrofit, rehabilitation, replacement, capacity addition and pumped storage are in the calculation. They are not blocked and they are not treated as greenfield.

## 3. Is each monitoring report one calendar year?

The report has a start date and an end date, and a report year used for DATE_BaselineRetrofit. The minted quantity is the quantity for that period, not a second copy of a year that was already issued. A block that compares the dates with every earlier report is not in this file.

## 4. Leakage for retrofit, rehabilitation and replacement

No. EG_facility,y times EF_embodied is not applied to every project type. Eq. 19 uses EG_facility,y for greenfield. Eq. 20 uses EG_PJ_Add,y for capacity addition. For retrofit, rehabilitation and replacement the leakage term uses the credited EG_PJ,y from Eq. 12 or Eq. 13. That is the quantity in the review's own rehabilitation case: 12,000 MWh times 21 g/kWh, which is 252 t. VMR0017 says the embodied term applies "as applicable". This file does not cite a sentence that says "use EG_PJ" beyond that case.

## 5. What happens when an optional input is blank?

A blank is not treated as a successful zero where a missing value would mint too much.

- Reservoir flag on and area missing or not larger than the baseline area: the period does not issue.
- Retrofit, rehabilitation or replacement with no DATE_BaselineRetrofit: the period does not issue.
- A component that the project does not have (no BESS, no pumped storage, no co-firing) is entered as 0, and that 0 means the component is absent.
- Fewer than two historical years: the engine uses the entered mean and the entered sigma. It does not invent a standard deviation from a blank.
