# VMR0017 Grid-Connected Renewable Electricity Generation (ACM0002 Revision, incl. Hydropower) v1.0

## Overview

This Guardian policy digitizes [Verra VMR0017 v1.0](https://verra.org/methodologies/vmr0017-grid-connected-electricity-generation-from-renewable-sources-acm0002-revision-v1-0/) (*Grid-connected electricity generation from renewable sources (ACM0002 Revision)*), used with CDM ACM0002 v22.0 and aligned with VCS Standard v5.0, VT0011, VT0008 and CDM TOOL03. It records projects that generate electricity from renewable sources and supply it to a grid. A Project Participant documents the plant and its metered generation, an independent Validation and Verification Body (VVB) validates the project and verifies the emission reductions, and the Standard Registry issues verified carbon units (VCUs).

For a complete end-to-end walkthrough of schemas, LaTeX calculation logic, and role actions with annotated Dry Run screenshots, see the [VMR0017 Guardian User Flow Guide (PDF)](docs/VMR0017_Guardian_User_Flow_Guide.pdf).

## Contents

- [Overview](#overview)
- [Roles](#roles)
- [Workflow Diagram](#workflow-diagram)
- [Workflow](#workflow)
- [Important Schemas](#important-schemas)
- [Token](#token)
- [How to Import and Run](#how-to-import-and-run)
- [Step-by-Step by Role](#step-by-step-by-role)
- [Calculation](#calculation)
- [Verification on Local Guardian 3.8.1](#verification-on-local-guardian-381)
- [File Inventory](#file-inventory)
- [Testnet Publication Evidence](#testnet-publication-evidence)
- [References](#references)

## Roles

| Role | Responsibilities |
|---|---|
| **Standard Registry** | Publishes the policy, approves or revokes profiles, opens project validation, validates projects after Positive validation reports, and approves monitoring reports for minting after Positive verification reports. |
| **Project Participant (PP)** | Registers a profile, records geographic locations and monitoring periods, submits project descriptions and monitoring reports, assigns the VVB, revises rejected documents, and receives minted VCUs. |
| **VVB** | Reviews only the projects and reports assigned to it, submits validation reports, confirms emission reductions, verifies monitoring reports, and submits verification reports. |

## Workflow Diagram

![VMR0017 workflow diagram](docs/images/VMR0017-workflow.png)

*Editable source: [VMR0017-workflow.drawio](docs/images/VMR0017-workflow.drawio). The PNG also contains the editable diagram data.*

## Workflow

1. The Project Participant and the VVB register their profiles. The Standard Registry approves or rejects each profile.
2. The Project Participant submits a project description to the policy that corresponds to the project start date. The document validator rejects a start date outside that policy's range before the project is saved.
3. The Standard Registry opens project validation.
4. The Project Participant assigns the project to a VVB.
5. The assigned VVB submits a linked VCS Validation Report. The VVB can submit validation, and the Standard Registry can select **Validate**, only when the linked report has the conclusion `Positive` and the battery energy storage condition is satisfied. The registry retains the option to reject.
6. The Project Participant submits a monitoring report with the required CSV tables. The policy normalizes the inputs, calculates emission reductions, and checks the project selection codes.
7. The Project Participant assigns the monitoring report to a VVB. The VVB confirms the calculated emission reductions, verifies or rejects the report, and submits a VCS Verification Report.
8. The Standard Registry approves the monitoring report. The policy mints VCUs only when the verification and period checks pass and the confirmed emission reductions are above zero.

- **VVB isolation:** `assign_vvb_project` and `assign_vvb` bind assignments to the selected VVB DID; VVB grids filter with `onlyAssignDocuments: true`. Unassigned VVBs see empty queues.
- **Verification & duplicate-period gating:** `keep_vvb_assignment` (on submission) and `require_verification_report` (at Standard Registry approval) enforce cross-document monitoring-period non-overlap against previously approved reports (`type = "report", option.status = "Approved"` and `type = "approved_report_sr"`). Overlapping submissions are marked `REJECTED` with `ER_y = 0` and `mintGate = 0`, and SR approval is blocked until a linked Positive `VCS Verification Report` matching `ER_y` exists.
- **Drafts and resubmission:** Save Draft (`DraftEvent`) is enabled on PD, MR, Validation Report, and Verification Report forms. Rejected projects and reports support edit-and-resubmit, with Standard Registry rejections visible in the PP grid and requiring a rejection reason dialog.

## Important Schemas

The Project Description, Monitoring Report, Validation Report and Verification Report use the VCS templates of the selected variant. Their sections are collapsible sub-schemas within those four forms.

| Schema | Contents |
|---|---|
| PP Profile | Project Participant organization profile. |
| VVB Profile | Validation and verification body profile used for assignments. |
| Geographic Location | Location of the renewable electricity project. |
| Monitoring Period | Period covered by monitoring. |
| VCS Project Description Template, v5.0A / v5.0B | Project design, methodology application, ex-ante estimates and monitoring plan. |
| VCS Monitoring Report Template, v5.0A / v5.0B | Metered electricity, fuel consumption, storage events and calculated emission reductions. |
| VCS Validation Report Template, v5.0A / v5.0B | VVB validation conclusion linked to the project. |
| VCS Verification Report Template, v5.0A / v5.0B | VVB verification conclusion linked to the monitoring report. |
| Policy Registry Index | Registry index maintained by the Standard Registry. |

### Schema details and templates

- **Project Description:** `VCS Project Description Template, v5.0A` (`#b1b88b0d-2e07-49b8-9396-2cf831eaca2b`) — collapsible VCS sections with methodology fields, dropdown enums, and advisory text.
- **Monitoring Report:** `VCS Monitoring Report Template, v5.0A` (`#f9b76ab9-6472-4f1c-8463-589e9f1f9533`) — collapsible VCS sections, CSV tables (`field140` monthly meter readings, `field196` fuel consumption, `field197` BESS release events), read-only `EF_Res = 100`, derived `EF_embodied`, derived VT0011 `w_OM` / `w_BM`.
- **Validation Report:** `VCS Validation Report Template, v5.0A` (`#2701351b-cb11-4d9d-b596-b7756388bccc`).
- **Verification Report:** `VCS Verification Report Template, v5.0A` (`#7623bcb9-cdfb-4275-8aae-74efc6930fe6`).
- **Templates folder:** `verra-templates/` packages all 12 Verra VCS v5.0 templates (4 v5.0A for projects starting before 1 July 2027, 4 v5.0B for projects starting on or after 1 July 2027, and the 4 joint templates as reference files only).
- **Template effective dates:** The template files are shipped exactly as published by Verra and are not edited. Six of them state that v5.0A applies to a project start date before 1 January 2027, because they were issued before Verra moved the VCS Version 5 effective date to 1 July 2027 (Verra, "New Effective Date for VCS Version 5", 27 October 2026, https://verra.org/new-effective-date-for-vcs-version-5/). The policies apply the current rule: v5.0A for a project start date before 1 July 2027 and v5.0B for a start date on or after 1 July 2027, enforced at runtime by the project start-date guard.

### Schema workbooks

| Policy | Workbook | Schema sheets | Enum sheets | Total sheets |
|---|---|---:|---:|---:|
| VCS v5.0A (4.12.12) | [VMR0017_v4.12.12_VCS-v5.0A_schemas.xlsx](docs/schemas/VMR0017_v4.12.12_VCS-v5.0A_schemas.xlsx) | 727 | 47 | 774 |
| VCS v5.0B (4.12.13) | [VMR0017_v4.12.13_VCS-v5.0B_schemas.xlsx](docs/schemas/VMR0017_v4.12.13_VCS-v5.0B_schemas.xlsx) | 649 | 46 | 695 |

Each workbook is generated from the schema definitions in its policy file and covers every policy schema, including nested sections and repeated schema instances. There is one sheet per schema, with the schema identifier recorded below its fields. Enum sheets list the allowed values; identical lists share a sheet, which identifies every field that uses the list. Guardian's built-in system schemas are outside this inventory.

## Token

Each policy defines a fungible Hedera token named **VCU VMR0017**, with symbol **VCU** and zero decimals. One token represents one tonne of CO2e. After Standard Registry approval, the policy mints the floored value of `field96` to the Project Participant when `field96` is above zero. That value carries the calculated emission reductions only after the VVB confirmation matches them.

## How to Import and Run

1. Select the policy according to the project start date.

   | Project start date | Policy file |
   |---|---|
   | Before 1 July 2027 | [VMR0017_v4.12.12_VCS-v5.0A.policy](VMR0017_v4.12.12_VCS-v5.0A.policy) |
   | On or after 1 July 2027 | [VMR0017_v4.12.13_VCS-v5.0B.policy](VMR0017_v4.12.13_VCS-v5.0B.policy) |

2. Sign in to Guardian 3.8.1 as the Standard Registry and open **Policies**.
3. Import the selected `.policy` file.
4. Start the policy in **Dry run** to test the workflow with virtual users, switching between the Administrator, Project Participant and VVB roles. Alternatively, open the published testnet policy listed below.
5. Register a Project Participant profile and a VVB profile, approve both as the Standard Registry, and follow the role-by-role steps. Use the [test data](docs/TEST-DATA.md) for example inputs.
6. For an independent deployment, publish the imported policy as the Standard Registry after completing the dry run.

Both policy files enforce the same date rule on initial submission and on revision of a rejected project description. Their policy tags are `VMR0017-v4.12.12-v5.0A` and `VMR0017-v4.12.13-v5.0B`.

## Step-by-Step by Role

The screenshots below are Dry Run captures of the current VMR0017 policy (v4.12.12 / v4.12.13) on Guardian 3.8.1. For the complete 26-step Registration, Validation, Monitoring, Verification, and Issuance visual guide, see the [VMR0017 Guardian User Flow Guide (PDF)](docs/VMR0017_Guardian_User_Flow_Guide.pdf).

### Project Participant

1. Choose **Project Participant**, submit the profile, and wait for registry approval.
2. Add the geographic location and monitoring period, then open **Projects** and create the project description.

![VMR0017 VCS project description sections](docs/guide-images/12-pp-pd-form.jpg)

3. Once the Standard Registry has opened validation, assign a VVB to the project.
4. Create a monitoring report for the validated project. Enter the project type, technology and income class, add monthly meter readings, fuel consumption and any battery storage events, and submit it.
5. Assign the monitoring report to a VVB. If a project or report is rejected, revise it from the rejected-document tab and resubmit.

![VMR0017 monitoring reports](docs/guide-images/25-sr-monitoring-reports.jpg)

6. After issuance, open **Tokens** to view the received VCUs.

### VVB

1. Choose **VVB**, submit the profile, and wait for registry approval.
2. Open the assigned project, create a VCS Validation Report linked to the project, and select **Submit validation report**.
3. Open the assigned monitoring report, confirm the calculated emission reductions, and select **Verify** or **Reject**.
4. Submit the VCS Verification Report for the verified monitoring report.

![VMR0017 VVB verification and validation](docs/guide-images/23-vvb-approve-report.jpg)

### Standard Registry

1. Approve Project Participant and VVB profiles.
2. In **Projects**, select **Open validation**. After the VVB submits a Positive validation report, select **Validate**, or reject the project with a reason.
3. In **Monitoring reports**, select **Approve** after the Positive verification report is linked, or reject the report with a reason.
4. Open **VPs** to review the issued verifiable presentations.

![VMR0017 minted VCUs](docs/guide-images/26-sr-vps.jpg)

5. Open **Trustchain** to inspect the credentials supporting an issuance.

![VMR0017 trust chain](docs/guide-images/27-sr-trustchain.jpg)

## Calculation

All emission quantification runs inside `vmr0017_engine` (**`mathBlock`: 0 characters / 0 lines of JavaScript, 97 declared LaTeX formulas, 142 linked variables, 14 outputs**, zero duplicated JS equations, zero silent fallbacks). Four lightweight `customLogicBlock` helpers handle non-mathematical data plumbing and workflow gating with strict `Number.isFinite` guards (`normalize_mr_inputs`, `keep_vvb_assignment`, `require_verification_report`, `link_verification_report`). See [docs/SUBCALCULATIONS.md](docs/SUBCALCULATIONS.md) for the complete breakdown.

### Capacity-Addition Rule

Both policy files determine `EG_PJ,y` for capacity additions exactly as ACM0002 v22.0 section 5.5.1 prescribes (VMR0017 v1.0 section 8.1 leaves the ACM0002 baseline unchanged):

- **Solar PV, wind, wave or tidal:** `EG_PJ,y = EG_PJ_Add,y`, where the electricity supplied by the added units is directly metered (para 60, Eq. (13)). If the added units are not separately metered, the report does not issue.
- **Hydro or geothermal:** the historical approach of section 5.5.1.4, `EG_PJ,y = max(0, EG_facility,y - (EG_historical + sigma_historical))` (para 61, Eqs. (14) and (16)).

Details are in `docs/SUBCALCULATIONS.md`; test cases 8A-8C are in `docs/TEST-DATA.md`.

## Verification on Local Guardian 3.8.1

The packaged `4.12.12` and `4.12.13` policies match the published policies in calculation, workflow logic and form conditions. Dry-run validation of both files returned `isValid: true` with 0 block errors.

| Check | Result on both current variants |
| --- | --- |
| Rehabilitation hydro (`EG_facility=60,000`, `EG_hist=45,000`, `sigma=3,000`, `EF_CM=0.62`) | `EG_PJ=12,000`, `BE=7,440`, `PE=0`, `LE=252`, `ER=7,188 tCO2e`, minted `7188` |
| VCS 1774 (Bokhol 20.03 MW Solar PV, Senegal, LDC) | `EG_PJ=40,808`, `BE=27,741.2784`, `PE=0`, `LE=1,754.744`, `ER=25,986.5344 tCO2e`, minted `25986` |
| Solar PV capacity addition, dry-run | Unmetered: `applicable=0`, `ER=0`; metered 10,000 MWh: `applicable=1`, `ER=6,368` |
| Hydro capacity addition, dry-run | Historical approach: `applicable=1`, `ER=7,188` |
| Overlapping monitoring period | `ER=0`, `applicable=0`, `mintGate=0` |

## File Inventory

| File | Use |
|---|---|
| [VMR0017_v4.12.12_VCS-v5.0A.policy](VMR0017_v4.12.12_VCS-v5.0A.policy) | VCS v5.0A policy for projects starting before 1 July 2027. |
| [VMR0017_v4.12.13_VCS-v5.0B.policy](VMR0017_v4.12.13_VCS-v5.0B.policy) | VCS v5.0B policy for projects starting on or after 1 July 2027. |
| [policy.yml](policy.yml) | Package manifest. |
| [AUDIT.md](AUDIT.md) | Compliance matrix. |
| [docs/SUBCALCULATIONS.md](docs/SUBCALCULATIONS.md) | Sub-calculations and architecture reference. |
| [docs/TEST-DATA.md](docs/TEST-DATA.md) | Test matrix, real registry comparison and walkthrough index. |
| [docs/BEST_PRACTICES.md](docs/BEST_PRACTICES.md) | Best-practices conformance. |
| [docs/images/](docs/images/) | Workflow diagram as a PNG image and an editable draw.io file. |
| [docs/VMR0017_Guardian_User_Flow_Guide.pdf](docs/VMR0017_Guardian_User_Flow_Guide.pdf) | Complete 23-page Guardian User Flow Guide covering schemas, pure-LaTeX calculation logic, and annotated Dry Run steps. |
| [docs/guide-images/](docs/guide-images/) | Annotated Guardian 3.8.1 Dry Run screenshots used in the User Flow Guide and README. |
| [docs/schemas/](docs/schemas/) | Complete schema workbooks for the v5.0A and v5.0B policies. |
| [docs/ui/](docs/TEST-DATA.md#4-ui-walkthrough-screenshots--video) | Illustrative dry-run screenshots. |
| [verra-templates/](verra-templates/) | Twelve official Verra VCS v5.0 templates: four v5.0A, four v5.0B and four joint templates retained as reference files. |
| [records/vmr0017-v4.12.0-integrity.record](records/vmr0017-v4.12.0-integrity.record) | Historical integrity record for v5.0A, replay result 100%. |
| [records/vmr0017-v4.12.1-v5.0B-integrity.record](records/vmr0017-v4.12.1-v5.0B-integrity.record) | Historical integrity record for v5.0B, replay result 100%. |

### Verra templates

| File in `verra-templates/` | Template | Used by |
| --- | --- | --- |
| `VCS PROJECT DESCRIPTION TEMPLATE, V5.0A v3 (2).template` | VCS Project Description Template, v5.0A | Project Description of the v5.0A policy |
| `VCS MONITORING REPORT TEMPLATE, V5.0A v3 (2).template` | VCS Monitoring Report Template, v5.0A | Monitoring Report of the v5.0A policy |
| `VCS_VALIDATION_REPORT_TEMPLATE_V5.0A v1 (2).template` | VCS Validation Report Template, v5.0A | VVB Validation Report of the v5.0A policy |
| `VCS VERIFICATION REPORT TEMPLATE, V5.0A v3 (2).template` | VCS Verification Report Template, v5.0A | VVB Verification Report of the v5.0A policy |
| `VCS PROJECT DESCRIPTION TEMPLATE, V5.0B Advisory Text (7) (3).template` | VCS Project Description Template, v5.0B | Project Description of the v5.0B policy |
| `VCS MONITORING REPORT TEMPLATE, V5.0B Advisory Text (1) (3).template` | VCS Monitoring Report Template, v5.0B | Monitoring Report of the v5.0B policy |
| `VCS VALIDATION REPORT TEMPLATE, V5.0B Advisory Text (2) (3).template` | VCS Validation Report Template, v5.0B | VVB Validation Report of the v5.0B policy |
| `VCS VERIFICATION REPORT TEMPLATE, V5.0B Advisory Text (1) (3).template` | VCS Verification Report Template, v5.0B | VVB Verification Report of the v5.0B policy |
| `VCS JOINT PROJECT DESCRIPTION AND MONITORING REPORT TEMPLATE, V5.0A (2) (2).template` | VCS Joint Project Description and Monitoring Report Template, v5.0A | Reference only |
| `VCS JOINT PROJECT DESCRIPTION AND MONITORING REPORT TEMPLATE, V5.0B hub v20 (3).template` | VCS Joint Project Description and Monitoring Report Template, v5.0B | Reference only |
| `VCS_JOINT_VALIDATION_AND_VERIFICATION_REPORT_TEMPLATE_V5.0A v1 (2).template` | VCS Joint Validation and Verification Report Template, v5.0A | Reference only |
| `VCS JOINT VALIDATION AND VERIFICATION REPORT TEMPLATE, V5.0B (3).template` | VCS Joint Validation and Verification Report Template, v5.0B | Reference only |

### Methodology source PDFs and Excel calculation datasets

| File | Use |
|---|---|
| [`methodology/README.md`](<methodology/README.md>) | Source list with official URLs and versions for every PDF in this folder |
| [`methodology/ACM0002-v22.0.pdf`](<methodology/ACM0002-v22.0.pdf>) | CDM ACM0002 v22.0 (VMR0017 must be used with ACM0002 v22.0) |
| [`methodology/Verra-VT0009-v1.0.pdf`](<methodology/Verra-VT0009-v1.0.pdf>) | Verra VCS Tool VT0009 v1.0 (Combined Baseline and Additionality Assessment) |
| [`methodology/VMR0017-v1.0.pdf`](<methodology/VMR0017-v1.0.pdf>) | Official Verra VCS Methodology VMR0017 v1.0 (23 April 2026) |
| [`methodology/CDM-TOOL07-v7.0.pdf`](<methodology/CDM-TOOL07-v7.0.pdf>) | UNFCCC CDM TOOL07 v7.0 (Emission factor for an electricity system) |
| [`methodology/CDM-TOOL03-v3.0.pdf`](<methodology/CDM-TOOL03-v3.0.pdf>) | UNFCCC CDM TOOL03 v3.0 (Project or leakage CO2 emissions from fossil fuel combustion) |
| [`methodology/CDM-TOOL05-v3.0.pdf`](<methodology/CDM-TOOL05-v3.0.pdf>) | UNFCCC CDM TOOL05 v3.0 (Baseline, project and/or leakage emissions from electricity consumption) |
| [`methodology/CDM-TOOL01-v7.0.0.pdf`](<methodology/CDM-TOOL01-v7.0.0.pdf>) | UNFCCC CDM TOOL01 v7.0.0 (Demonstration and assessment of additionality) |
| [`methodology/CDM-TOOL32-v4.0.pdf`](<methodology/CDM-TOOL32-v4.0.pdf>) | UNFCCC CDM TOOL32 v4.0 (Positive lists of technologies) |
| [`methodology/Verra-VT0008-v1.0.pdf`](<methodology/Verra-VT0008-v1.0.pdf>) | Verra VCS Tool VT0008 v1.0 (Additionality Assessment) |
| [`methodology/Verra-VT0010-v1.1.pdf`](<methodology/Verra-VT0010-v1.1.pdf>) | Verra VCS Tool VT0010 v1.1 (Emissions from Electricity Consumption and Generation) |
| [`methodology/Verra-VT0011-v1.0.pdf`](<methodology/Verra-VT0011-v1.0.pdf>) | Verra VCS Tool VT0011 v1.0 (Electricity System Emission Factors) |
| [`methodology/VMR0017-Rehab-Case-Dataset.xlsx`](<methodology/VMR0017-Rehab-Case-Dataset.xlsx>) | Excel workbook with live formulas for the Rehabilitation Hydropower case (`EG_PJ=12,000`, `BE=7,440`, `PE=0`, `LE=252`, `ER=7,188`) |
| [`methodology/VMR0017-VCS1774-Dataset.xlsx`](<methodology/VMR0017-VCS1774-Dataset.xlsx>) | Excel workbook with live formulas for the VCS 1774 Bokhol Solar PV public-registry test run (`EG_PJ=40,808`, `BE=27,741.2784`, `LE=1,754.744`, `ER=25,986.5344`, `25,986` VCUs) |

## Testnet Publication Evidence

### Current Hedera Testnet Publications

Both current policy files are published on Hedera testnet from local Guardian 3.8.1.

| Variant | Policy file | Policy ID | Policy topic | Instance topic | VCU token | Publish message |
| --- | --- | --- | --- | --- | --- | --- |
| VCS v5.0A | `VMR0017_v4.12.12_VCS-v5.0A.policy` | `6b393340dff06b6c181c863d` | [`0.0.12138474`](https://hashscan.io/testnet/topic/0.0.12138474) | [`0.0.12138542`](https://hashscan.io/testnet/topic/0.0.12138542) | [`0.0.12138541`](https://hashscan.io/testnet/token/0.0.12138541) | `1798911310.747325104` |
| VCS v5.0B | `VMR0017_v4.12.13_VCS-v5.0B.policy` | `6b3933e0dff06b6c181c9ac1` | [`0.0.12138482`](https://hashscan.io/testnet/topic/0.0.12138482) | [`0.0.12138591`](https://hashscan.io/testnet/topic/0.0.12138591) | [`0.0.12138590`](https://hashscan.io/testnet/token/0.0.12138590) | `1798911529.870608104` |

| Variant | Minted cases | Total supply (mirror node) | PP `0.0.12099949` | SR `0.0.12046651` |
| --- | --- | ---: | ---: | ---: |
| VCS v5.0A `4.12.12` | Rehabilitation hydro **7,188** + VCS 1774 **25,986** | [**33,174**](https://testnet.mirrornode.hedera.com/api/v1/tokens/0.0.12138541) | [**33,174**](https://testnet.mirrornode.hedera.com/api/v1/accounts/0.0.12099949/tokens?token.id=0.0.12138541) | 0 |
| VCS v5.0B `4.12.13` | Rehabilitation hydro **7,188** + VCS 1774 **25,986** + two carry-forward runs of **25,985** each | [**85,144**](https://testnet.mirrornode.hedera.com/api/v1/tokens/0.0.12138590) | [**85,144**](https://testnet.mirrornode.hedera.com/api/v1/accounts/0.0.12099949/tokens?token.id=0.0.12138590) | 0 |

On-chain mint results for both current policies:

- Rehabilitation hydro (EG_PJ 12,000 MWh): BE = 7,440, PE = 0, LE = 252, ER = **7,188** tCO2e; minted **7,188** VCUs on v5.0A and on v5.0B.
- VCS 1774 Bokhol Solar PV (EG_PJ 40,808 MWh, EF_CM 0.6798): BE = 27,741.2784, PE = 0, LE = 1,754.744, ER = **25,986.5344** tCO2e; minted **25,986** VCUs on v5.0A and on v5.0B. v5.0A uses the original 2024 monitoring period, which precedes 1 July 2027. v5.0B replays the same generation and emission-factor inputs in a post-cutover monitoring period. These are test executions using public registry data, not issuance claims.
- The v5.0B supply of **85,144** VCUs is Rehabilitation hydro 7,188 + VCS 1774 25,986 + two additional runs of 25,985 VCUs each. The two additional runs tested the negative-emission carry-forward rule: a prior negative balance of 1 tCO2e was deducted before minting, reducing ER from 25,986.5344 to 25,985.5344 tCO2e and the floored mint from 25,986 to 25,985 VCUs.

| Check on published policies | VCS v5.0A `4.12.12` | VCS v5.0B `4.12.13` |
| --- | --- | --- |
| Date guard | Start date `2028-01-15` refused: HTTP 422, `Field "projectStartDate": Value "2028-01-15" is not less than "2027-07-01"` | Start date `2026-01-15` refused: HTTP 422, `Field "startDate": Value "2026-01-15" is not greater than or equal to "2027-07-01"` |
| Positive Validation Report | VVB submission and registry Validate without a Positive Validation Report did not validate the project; after the Positive report, the project became `Validated` | Same result |
| Positive Verification Report | Registry Approve before the Positive Verification Report left the report `Verified` and token supply unchanged at 7,188; after the report, 25,986 VCUs were minted | Registry Approve before the Positive Verification Report left the report `Verified` and token supply unchanged at 25,985; after the report, 7,188 VCUs were minted |
| Overlapping monitoring period | `ER = 0`, `applicable = 0`, `mintGate = 0` | `ER = 0`, `applicable = 0`, `mintGate = 0` |

### Roles exercised on testnet

- **Standard Registry:** `0.0.12046651` — publishes policies, approves profiles, validates projects after Positive Validation Reports, and approves monitoring reports after Positive Verification Reports.
- **Project Participant:** `0.0.12099949` — submits Project Descriptions and Monitoring Reports, assigns the VVB, and receives the minted VCUs.
- **VVB:** submits Validation Reports, confirms emission reductions, and submits Verification Reports.

## References

- [Verra VMR0017 v1.0](https://verra.org/methodologies/vmr0017-grid-connected-electricity-generation-from-renewable-sources-acm0002-revision-v1-0/)
- [CDM ACM0002 v22.0](https://cdm.unfccc.int/methodologies/DB/XB1TX7TAZ6SLWM9B7BC67THHVD16JV)
- [Methodology and cited documents in this package](methodology/README.md)
- [Verra: New Effective Date for VCS Version 5](https://verra.org/new-effective-date-for-vcs-version-5/)
- [Verra VCS Program Version 5 resources](https://verra.org/programs/verified-carbon-standard/vcs-program-version-5-resources/)
