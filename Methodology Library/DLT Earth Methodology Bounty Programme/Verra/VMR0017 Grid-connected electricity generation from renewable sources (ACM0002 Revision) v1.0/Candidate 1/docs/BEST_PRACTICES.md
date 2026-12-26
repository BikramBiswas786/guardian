# Methodology Library best practices — VMR0017 4.4.0

| Practice | Where it is |
| --- | --- |
| Use the programme templates | VCS Project Description, Monitoring Report, Validation Report and Verification Report v5.0A are the four forms. The twelve v5.0A/B template files Jailine shared are in `verra-templates/`. v5.0B is the same equations for a start date on or after 1 July 2027; this policy file runs v5.0A. |
| One document the reviewer opens | Methodology inputs sit on the project form and the monitoring form, not on a separate documents tab. |
| Advisory text and descriptions | Template sections keep their advisory text. Calculation fields name the equation they feed. |
| Dropdowns, not free text, where the equation branches | Technology, project type, income class and geothermal plant type are enumerations. Hydropower, reservoir and co-firing are 0 or 1. |
| Read-only methodology constants | GWP of CH4 is 28. EF_Res is 100. w_OM and w_BM are computed. EF_embodied comes from the technology table. The minted quantity is read-only. |
| Every quantification path that the review tested | Greenfield, retrofit, rehabilitation, replacement, capacity addition, reservoir hydro, geothermal, BESS, pumped storage, TOOL03 Option A and Option B. |
| Sub-calculations checked | [SUBCALCULATIONS.md](../SUBCALCULATIONS.md) and `python3 -m unittest test_engine.py`. |
| Workflow of an approved methodology | Project participant, VVB, registry. Listing, validation report, registration, monitoring, verification report, approval, mint. |
| Draft | Draft save on the project, the monitoring report and both VVB reports. |
| Assignment | The participant assigns the VVB. VVB grids are limited to assigned documents. |
| Do not mint a bad result | Table 1, power density, missing reservoir area, missing baseline date, a period that ends too early, and the 2 percent charging rule all issue 0. A negative result is carried. |
| Manifest | `policy.yml` only. |
| No secrets in the folder | No seed, wallet or key. |
