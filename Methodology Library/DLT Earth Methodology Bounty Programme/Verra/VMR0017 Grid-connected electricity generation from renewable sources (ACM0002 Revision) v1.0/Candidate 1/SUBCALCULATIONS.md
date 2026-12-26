# Sub-calculations checked against issue 7708

`python3 -m unittest test_engine.py` runs these. The engine column is `engine.py`, which is the same set of equations written into `vmr0017_engine`. The latex in the policy was not executed inside Guardian.

| Case | Hand value | Engine |
| --- | --- | --- |
| Rehabilitation, EG_facility 60,000, EG_historical 45,000, sigma 3,000, EF 0.62, before the baseline date | EG_PJ 12,000; BE 7,440; leakage 252; ER 7,188 | 7188 |
| Same project on or after DATE_BaselineRetrofit | EG_PJ 0 | 0 |
| Hydro, first crediting period, EF_OM 0.8, EF_BM 0.5, 50,000 MWh, no reservoir | w 0.40/0.60; ER 29,950. The 0.50/0.50 figure 31,450 is the old policy | 29950 |
| Wind or solar, first period | w 0.50/0.50 | 0.50/0.50 |
| Other technologies, second period | w 0.25/0.75 | 0.25/0.75 |
| LDC option | w 1/0 | 1/0 |
| Dry/flash, w_CO2 0.01, w_CH4 0.0005, steam 500,000 t | PE_GP 12,000 with GWP 28. GWP 25 would be 11,250 | 12000 |
| Same steam plus 2 t working fluid at GWP 1,300 | 14,600. The terms are summed | 14600 |
| BESS 500 MWh, TDL 0.20, EF_OM 0.9 | PE_BESS 540. The old combined-margin result was 390 | 540 |
| 12 MW, 4 km2, reservoir | PD 3. No issuance | mint 0 |
| Reservoir area blank | No issuance | mint 0 |
| PD 8, TEG 52,000 | PE_HP 5,200 at EF_Res 100. EF_Res 90 would be 4,680 | 5200 |
| Solar, 50,000 MWh | leakage 2,150 at 43 g/kWh | 2150 |
| Hydro 20 MW with the Table 1 gate | no issuance | mint 0 |
| High-income wind with the Table 1 gate | no issuance | mint 0 |
| Twelve months of 5,000 MWh, factors 0.62 | the table replaces the single field; EG_PJ 60,000; ER 35,940 | 35940 |
| Integrated, 8 MW over 1 km2 plus 4 MW over 0.5 km2, TEG 52,000 | combined PD 8; PE_HP 5,200 | 5200 |

Two annual values, 42,000 and 48,000 MWh, have mean 45,000 and sample standard deviation sqrt(18,000,000). That is ACM0002 Eq. 14 when the series is what is entered.
