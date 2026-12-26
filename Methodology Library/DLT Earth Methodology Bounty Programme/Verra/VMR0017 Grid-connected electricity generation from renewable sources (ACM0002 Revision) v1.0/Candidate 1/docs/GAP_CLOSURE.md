# Issue 7708 — what 4.4.0 changes

The reviewed file was Candidate 1 at commit `67740d24`. This folder replaces it. The equations are ACM0002 v22.0 and VMR0017. They are not the VMR0015 drinking-water equations.

`python3 -m unittest test_engine.py` checks the review's numbers. The same equations are in the `vmr0017_engine` block of `VMR0017_v4.4_VCS-v5.0A.policy`.

| # | Review item | In this file |
| --- | --- | --- |
| 1 | No VVB validation | Pipeline listing, VVB validation report (VCS v5.0A), then registry Validate / Reject. The registry grid for validation is status "Validation report submitted". |
| 2 | Template sections were separate documents | The project form is the VCS Project Description template v5.0A. The monitoring form is the VCS Monitoring Report template v5.0A. Validation and verification use those v5.0A templates. Forty-six old standalone section forms are not offered. |
| 3 | EG_PJ,y was a free input | Project type switches Eq. 12–13, greenfield EG_facility,y and capacity-addition EG_PJ_Add,y. Five historical years, with the sample standard deviation when at least two years are entered. DATE_BaselineRetrofit is required for retrofit, rehabilitation and replacement. |
| 4 | GWP of CH4 was 25 | Read-only 28 (VCS Standard v5.0 section 3.14.4). The review case is 12,000 t, not 11,250 t. |
| 5 | Weights were free inputs | w_OM and w_BM are computed from technology, crediting period and the LDC option (VT0011 paragraph 86 and paragraph 90) and written read-only. They sum to 1. Hydro first period is 29,950 t, not 31,450 t. |
| 6 | BESS used the wrong factor; no 2% rule; no PE_PSP | Charging uses EF_OM. TDL default 0.20. Charging above 2% of generation issues nothing and a negative result is carried. PE_PSP,y is in the sum. The review case is 540 t, not 390 t. |
| 7 | PD ≤ 4 still credited; no Eq. 8 | A reservoir with power density at or below 4 W/m2 does not issue unless the integrated flag is set. Blank area does not issue. EF_Res is 100. Up to three reservoirs are summed when the flag is set. |
| 8 | EF_Res and EF_embodied were optional | EF_Res is the read-only constant 100. EF_embodied is chosen from the technology. `other` is the only override. |
| 9 | No test data | `tests/expected-results.json` in the policy zip, `test_engine.py`, and [SUBCALCULATIONS.md](../SUBCALCULATIONS.md). A live minted-token recording is not in this folder. |
| 10 | Same period can be minted twice | The report has a start and an end (YYYYMMDD). An end that is not after the start does not issue. One approved report cannot be approved again. The engine does not read other reports, so a second document with the same dates is still a registry check. |
| 11 | Any VVB could verify any report | The participant assigns a VVB. The VVB report grid and the validation grid use assigned documents only. |
| 12 | Verification report did not gate the mint | The VVB verification report is the VCS template and is listed for the registry. The mint reads field27 of the monitoring report. field27 is read-only. |
| 13 | No path after rejection | Rejected projects and reports are status REJECTED and are on the participant grids. Reject sets that status. A rejected VVB is sent back to the profile form. |
| 14 | No draft | Draft save is on the project, the monitoring report, the validation report and the verification report. |
| 15 | Applicability was free text | Table 1 is enforced: hydro above 15 MW or outside an LDC does not issue; wind, solar and geothermal in a high-income country do not issue. |
| 16 | Additionality text contradicted VMR0017 | The project form records VT0008 Step 3 and Step 4. It does not offer a positive-list pathway or barrier analysis as the VMR0017 route. |
| 17 | Monitoring data were not in the report | Twelve monthly generation fields are on the monitoring report. If any month is filled, their sum replaces the single EG_facility field. Three TOOL03 fuels and three release events are summed. |
| 18 | Forms ignored the best practices | The four VCS templates are sub-schemas. Technology, project type and geothermal plant type are dropdowns. Yes/no flags are 0 or 1. Computed outputs are read-only. See [BEST_PRACTICES.md](BEST_PRACTICES.md). |
| 19 | Free text changed the result | Dropdowns replace the free strings that `EqualString` used to miss. A flag other than 0 or 1 is not a choice. |
| 20 | Readme did not match the policy | This Readme matches 4.4.0. |
| 21 | Manifest | `policy.yml` replaces `policy-manifest.yml`. Category `renewable-energy`. Tags are in the taxonomy. |
| 22 | One fuel, Option B only | Up to three fuels, Option A and Option B, added when co-firing is 1. Biomass is not an example. |
| 23 | Geothermal plant types were exclusive | Dry/flash and binary terms are both added. Working-fluid mass is multiplied by its own GWP. |
| 24 | Dead calculation blocks | The four old math blocks stay inactive and are not on a user step. The Standard Registry role is on the role selector and on the registry buttons. A rejected VVB returns to the profile form. |
| 25 | Dead links | The Readme links only files in this folder and the Verra and CDM methodology pages. |
| 26 | Development notes and other methodologies | The policy version is 4.4.0. The old "Dry Run" name and the other-methodology parameter text are not in the calculation fields. |

## Questions in the review

The answers are in [ANSWERS.md](../ANSWERS.md).
