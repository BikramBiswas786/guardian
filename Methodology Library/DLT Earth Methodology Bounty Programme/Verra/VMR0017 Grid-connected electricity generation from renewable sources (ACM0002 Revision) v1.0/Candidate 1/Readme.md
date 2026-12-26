# VMR0017 v4.0 — grid-connected renewable electricity

Policy for Verra VMR0017 v1.0, used with CDM ACM0002 v22.0. This is not VMR0015 and it does not use the drinking-water equations.

The running policy file is `VMR0017_v4.0_VCS-v5.0A.policy`. It targets the VCS v5.0A templates (project start before 1 July 2027). The same equations apply to v5.0B. Both template sets are the twelve files already shared for issue 7707; this policy embeds the v5.0A Project Description, Monitoring Report, Validation Report and Verification Report.

## What changed after the review on issue 7708

The calculation in `vmr0017_engine` was wrong for the cases in that review. It is now the ACM0002 / VMR0017 calculation:

- Credited electricity is not the metered facility total. Greenfield uses EG_facility,y. Capacity addition uses EG_PJ_Add,y. Retrofit, rehabilitation and replacement use ACM0002 Eq. 12 until DATE_BaselineRetrofit and Eq. 13 after it.
- CH4 GWP is 28 (VCS Standard v5.0 section 3.14.4). It is not 25.
- VT0011 paragraph 86 sets the weights. They are read-only and they sum to 1. The LDC option is w_OM = 1.
- Grid charging (BESS and pumped storage) uses EF_OM, not the combined margin, and the project-consumption TDL defaults to 0.20.
- Charging above 2 percent of generation issues nothing that period. A negative result is carried, not floored at zero.
- EF_Res is 100. A reservoir with power density at or below 4 W/m2 does not issue unless ACM0002 paragraph 9(d) is documented. A blank reservoir area does not issue.
- EF_embodied comes from the VMR0017 table. `other` is the only override.
- Dry/flash and binary geothermal terms are summed. Working-fluid mass is multiplied by its own GWP.

The independent check is `engine.py`. `test_engine.py` encodes the review's numbers. It is an offline check. It is not a Guardian integrity-test score and it is not a recording of the Guardian UI.

## Roles

Project Participant, VVB, Standard Registry (the owner steps).

1. The Project Participant submits the project. Status is Waiting for Validation.
2. The VVB completes the VCS v5.0A Validation Report and sets the status to Validation report submitted. The registry grid does not offer Validate before that status.
3. The Standard Registry validates or rejects. Reject asks for a reason.
4. The Project Participant submits one monitoring report for one period.
5. The Project Participant assigns a VVB. The VVB report grid is limited to assigned documents.
6. The VVB completes the VCS v5.0A Verification Report.
7. The registry approves, and the mint uses field27.

Draft save is wired on the project form, the monitoring-report form, the validation report and the verification report.

## Review items this file does not claim to have closed

- Monthly tables and CSV upload for every monitored parameter are not in the engine. The historical series is five annual values, which is what Eq. 14 needs, not a monthly generation table.
- TOOL03 is still one fuel and Option B.
- There is no cross-document block that rejects a second report with the same period dates. The report has a start and an end. The registry still has to refuse a duplicate.
- The four inactive calculation blocks are still in the file. They are not on the mint path.
- There is no new screen recording. MGS is not on Guardian 3.8.1.

## Files

- `VMR0017_v4.0_VCS-v5.0A.policy`
- `policy.yml`
- `ANSWERS.md` — the five questions in issue 7708
- `SUBCALCULATIONS.md` — the review's numbers, hand side and engine side
- `engine.py` and `test_engine.py`

Not a Verra-approved project. Not a real VCU issuance.
