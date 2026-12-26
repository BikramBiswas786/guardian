# VMR0017 v4.4 — grid-connected renewable electricity

Policy for Verra VMR0017 v1.0, used with CDM ACM0002 v22.0. This is not VMR0015 and it does not use the drinking-water equations.

The policy file is [VMR0017_v4.4_VCS-v5.0A.policy](VMR0017_v4.4_VCS-v5.0A.policy). It is for a project start date before 1 July 2027 (VCS v5.0A). The same equations apply after that date; the v5.0B templates are in [verra-templates](verra-templates).

Not a Verra-approved project. Not a real VCU issuance.

## Roles

Project Participant, VVB, and Standard Registry. The policy owner can do the registry actions as well.

1. The participant submits the VCS project description. Status starts as Listed.
2. The registry opens validation. Status becomes Waiting for Validation.
3. The assigned VVB completes the VCS validation report. Status becomes Validation report submitted.
4. The registry validates or rejects. A rejected project is visible to the participant.
5. The participant submits one monitoring report for one period. The period does not have to be a calendar year. If the end date is not after the start date, the report does not issue.
6. The participant assigns a VVB. The VVB only sees assigned projects and reports.
7. The VVB completes the VCS verification report.
8. The registry approves. The mint uses the read-only net reduction on the monitoring report, and only when that number is above 0.

Draft save is on the project form, the monitoring report, the validation report and the verification report. A rejected VVB is returned to the profile form.

## Calculation

`vmr0017_engine` is the calculation. The older four math blocks are inactive and are not on the mint path.

- Greenfield uses EG_facility,y. Capacity addition uses EG_PJ_Add,y. Retrofit, rehabilitation and replacement use ACM0002 Eq. 12 until DATE_BaselineRetrofit and nothing after that date.
- If any month in the twelve-month table is filled, the period total is the sum of those months.
- CH4 GWP is 28 (VCS Standard v5.0 section 3.14.4).
- VT0011 paragraph 86 sets the weights. They are read-only and they sum to 1. The LDC option is w_OM = 1.
- Grid charging (BESS and pumped storage) uses EF_OM. Project-consumption TDL defaults to 0.20. Charging above 2 percent of generation issues nothing that period. A negative result is carried.
- Fossil on-site charging is EF_OM times the fossil MWh. TOOL03 Option A (up to three fuels) and Option B (up to three fuels) are both added when co-firing is set. Biomass is not an eligible example.
- EF_Res is 100. A reservoir with power density at or below 4 W/m2 does not issue unless the integrated-project flag is set. Up to three reservoirs are summed in that case. A blank reservoir area does not issue.
- EF_embodied comes from the VMR0017 table. `other` is the only override.
- Dry/flash and binary geothermal terms are both summed. Working-fluid mass is multiplied by its own GWP.
- VMR0017 Table 1 is always on: hydro above 15 MW or outside an LDC does not issue; wind, solar and geothermal in a high-income country do not issue.

## Check the numbers

From this folder:

```bash
python3 -m unittest test_engine.py
```

The review's rehabilitation case is 7,188 t. The hydro weight case is 29,950 t. The geothermal case is 12,000 t. The BESS case is 540 t. Power density 3 W/m2 mints 0. The same list is in [SUBCALCULATIONS.md](SUBCALCULATIONS.md).

## Files

| File | What it is |
| --- | --- |
| [VMR0017_v4.4_VCS-v5.0A.policy](VMR0017_v4.4_VCS-v5.0A.policy) | The policy to import |
| [policy.yml](policy.yml) | Library manifest |
| [ANSWERS.md](ANSWERS.md) | The five questions in issue 7708 |
| [SUBCALCULATIONS.md](SUBCALCULATIONS.md) | Each review number, by hand and by the engine |
| [docs/GAP_CLOSURE.md](docs/GAP_CLOSURE.md) | The 26 review items |
| [docs/BEST_PRACTICES.md](docs/BEST_PRACTICES.md) | The library best practices, mapped |
| [verra-templates](verra-templates) | The twelve VCS v5.0A/B templates |
| [engine.py](engine.py), [test_engine.py](test_engine.py) | The offline check |

## What this file does not claim

- There is no screen recording of a minted token. The numbers above are the engine check, not a Guardian session.
- The calculation does not query other reports, so a second report for the same dates has to be refused by the registry.
- Equation 8 is three reservoirs, not an open-ended list.
- The inactive calculation blocks are still in the file. They are not on the mint path.
