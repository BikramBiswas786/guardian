# VMR0015 Safe Drinking Water dMRV (v4.2.6 / v4.2.7)

## Overview

This Guardian policy digitizes [Verra VMR0015 v1.0](https://verra.org/methodologies/vmr0015-revisiontoams-iii-av-low-greenhouse-gas-emitting-safe-drinking-water-production-systems-v1-0/), used with CDM AMS-III.AV v09.0, VT0010, TOOL03 and TOOL30. It records safe drinking water projects that reduce emissions from boiling or otherwise treating water. A Project Proponent submits the project and its monitoring data, an independent Validation and Verification Body (VVB) validates and verifies the project, and the Standard Registry issues verified carbon units (VCUs) for the verified emission reductions.

The policy uses Verra VCS v5.0 templates as its forms. This folder contains the only version pair in the submission. A test run of this policy is not a Verra-approved project and does not issue a real VCU.

For a complete end-to-end walkthrough of schemas, equations, and role actions with annotated Dry Run screenshots, see the [VMR0015 Guardian User Flow Guide (PDF)](docs/VMR0015_Guardian_User_Flow_Guide.pdf).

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
- [File Inventory](#file-inventory)
- [Testnet Publication Evidence](#testnet-publication-evidence)
- [References](#references)

## Roles

| Role | Responsibilities |
|---|---|
| **Standard Registry** (Admin in the policy) | Publishes the policy, approves participant accounts, lists project descriptions for validation, reviews VVB reports, registers projects, and issues tokens. |
| **Project Proponent** | Submits the project description and monitoring report, assigns the VVB, revises rejected documents, requests VCUs, and receives the issued tokens. |
| **VVB** | Validates listed project descriptions, verifies monitoring reports, and submits the corresponding VCS validation and verification reports. |

## Workflow Diagram

![VMR0015 workflow diagram](docs/images/VMR0015-workflow.png)

*Editable source: [VMR0015-workflow.drawio](docs/images/VMR0015-workflow.drawio). The PNG also contains the editable diagram data.*

## Workflow

1. The Project Proponent and the VVB register their accounts. The Standard Registry approves or rejects each account.
2. The Project Proponent chooses the policy by project start date and submits the project description. The policy checks the project ID, start date and required sections, then runs the ex-ante calculation. Status becomes `Waiting for Approval`.
3. The registry lists the project description. Status becomes `Listed`. The VVB does not see it before this step.
4. The VVB reviews the project and submits a validation report. The registry approves or rejects the validation report, then registers the project only when a registry-approved validation report has the opinion `Validated`.
5. The Project Proponent submits a monitoring report for the registered project. Overlapping monitoring periods are refused. The ex-post calculation writes the quantification sections.
6. The VVB reviews the monitoring report and submits a verification report. The registry checks the monitoring period again and approves or rejects the monitoring and verification reports.
7. The Project Proponent requests VCUs from a registry-approved verification report.
8. The registry issues from the verified amount, floored to a whole tonne, and never above the calculated amount. Each monitoring report is credited once.

A draft can be saved on the project description, the monitoring report and the validation report. A draft does not list the project or lock the emission reductions. The VCU request and the verification report do not use draft save, because that event would mark the verification as requested or lock the result.

A rejected project description, monitoring report, validation report or verification report is revised from the grid. The Revise action opens the rejected document with its values kept. Resubmission is not blocked by the project-ID check treating that same document as a duplicate. The validation report and the verification report each carry a VVB ID. That ID must match the approved VVB account. The same check runs when a rejected report is revised.

## Important Schemas

The Verra template is the form. VMR0015 fields are added only where the number has to be stored:

- Project description and monitoring report quantification: methodology records, appendix parameters, applicability, and the calculated baseline, project and leakage results.
- Validation report cover: VVB id.
- Verification report appendix: verification id, project, monitoring report, and the verified and calculated tonnes.

Record lists that are repeated rows (functionality checks, water quantity, devices, fuels, grid loads, sampling, baseline survey households and survey device-use rows) are Guardian table fields, so they can be uploaded as CSV.

A template section must be completed, or marked not applicable with a justification. Submission of the project description, monitoring report, validation report and verification report is refused when a required section is empty and has no not-applicable justification.

| Schema | Contents |
|---|---|
| PP Profile | Project Proponent account submitted for registry approval. |
| VVB Profile | VVB account and the VVB identifier used to check validation and verification reports. |
| VCS Project Description Template, v5.0A / v5.0B | Project details, safeguards, methodology application, ex-ante quantification, monitoring plan and baseline survey. |
| VCS Monitoring Report Template, v5.0A / v5.0B | Monitoring period, monitored water, devices, fuels, sampling records and ex-post results. |
| VMR0015 Emission Reductions (ERR) | Calculated baseline, project emissions, leakage and emission reductions. |
| VCS Validation Report Template, v5.0A / v5.0B | VVB validation findings and opinion. |
| VCS Verification Report Template, v5.0A / v5.0B | VVB verification conclusion and verified reductions. |
| VMR0015 VCU Issuance Request | Verified reductions for which the Project Proponent requests issuance. |

### Schema workbooks

| Policy | Workbook | Schema sheets | Enum sheets | Total sheets |
|---|---|---:|---:|---:|
| VCS v5.0A (4.2.6) | [VMR0015_v4.2.6_VCS-v5.0A_schemas.xlsx](docs/schemas/VMR0015_v4.2.6_VCS-v5.0A_schemas.xlsx) | 743 | 74 | 817 |
| VCS v5.0B (4.2.7) | [VMR0015_v4.2.7_VCS-v5.0B_schemas.xlsx](docs/schemas/VMR0015_v4.2.7_VCS-v5.0B_schemas.xlsx) | 668 | 73 | 741 |

Each workbook is generated from the schema definitions in its policy file and covers every policy schema, including nested sections and repeated schema instances. There is one sheet per schema, with the schema identifier recorded below its fields. Enum sheets list the allowed values; identical lists share a sheet, which identifies every field that uses the list. Guardian's built-in system schemas are outside this inventory.

## Token

Each policy defines a fungible Hedera token named **VCU VMR0015**, with symbol **VCU** and zero decimals. One token represents one tonne of CO2e. The registry mints `floor(min(ERverified, ERcalculated))` after the verification conclusion is `Verified`, both amounts are positive, and the monitoring report has not already been credited. The issued amount and its credentials are available in the Trust chain view.

## How to Import and Run

1. Select the policy according to the project start date. Do not mix the two files.

   | Project start date | Policy file |
   |---|---|
   | Before 1 July 2027 | [policy/VMR0015_v4.2.6_VCS-v5.0A.policy](policy/VMR0015_v4.2.6_VCS-v5.0A.policy) |
   | On or after 1 July 2027 | [policy/VMR0015_v4.2.7_VCS-v5.0B.policy](policy/VMR0015_v4.2.7_VCS-v5.0B.policy) |

2. Sign in to Guardian 3.8.1 or later as the Standard Registry and open **Policies**.
3. Import the selected `.policy` file.
4. Start the policy in **Dry run** to test the workflow with virtual users, switching between the Administrator, Project Proponent and VVB roles. Alternatively, open the published testnet policy listed below.
5. Register a Project Proponent account and a VVB account, approve both as the Standard Registry, and follow the role-by-role steps.
6. For an independent deployment, publish the imported policy as the Standard Registry after completing the dry run.

## Step-by-Step by Role

The screenshots below are Dry Run captures of the current VMR0015 policy (v4.2.6 / v4.2.7) on Guardian 3.8.1. For the complete 31-step Ex-Ante and Ex-Post visual guide, see the [VMR0015 Guardian User Flow Guide (PDF)](docs/VMR0015_Guardian_User_Flow_Guide.pdf).

### Project Proponent

1. Choose **Project Proponent**, submit the account form, and wait for registry approval.
2. Open **Project descriptions** and create a project description. In each section, set the section status to Completed or to Not applicable with a justification. Enter the water-project data, baseline fuels and survey records in the quantification section.
3. Assign the VVB. If the project description is rejected, select **Revise**, correct it, and resubmit.

![VMR0015 project description](docs/guide-images/13-pp-pd-submitted.jpg)

4. After registration, open **Monitoring reports** and submit a monitoring report for the project, including monitored water, device functionality and sampling records.
5. Open **Emission reductions (ERR)** to review the calculated result.

![VMR0015 calculated emission reductions](docs/guide-images/23-pp-expost-calc.jpg)

6. After the registry approves verification, submit the VCU request from **Verification reports**. Open **Trust chain** to review issued credits.

See the [form-filling guide](docs/FORM_FILLING_GUIDE.md) for detailed input instructions.

### VVB

1. Choose **VVB**, submit the account form with the VVB identifier, and wait for registry approval.
2. Open **Project descriptions**, review the listed project, and submit the validation report. Approve or reject the project.
3. Open **Monitoring reports**, review the monitored data and calculated reductions, and submit the verification report. Approve or reject the monitoring report.

![VMR0015 VVB verification](docs/guide-images/26-vvb-add-verification.jpg)

4. If the registry rejects a validation or verification report, use **Revise** and submit the corrected report.

### Standard Registry

1. Approve the Project Proponent and VVB accounts.
2. In **Project descriptions**, select **List**. After reviewing the validation report under **Validation reports**, select **Approve** to register the project.
3. Review **Monitoring reports** and **Verification reports**. If a verification report is rejected, use **Re-open for verification** on the emission-reduction record to allow a new verification.
4. In **Issue VCUs**, select **Issue VCUs**.

![VMR0015 issuance of VCUs](docs/guide-images/30-sr-vcu-issued.jpg)

5. Open **VPs** or **Trust chain** to inspect the credentials supporting the issued tokens.

![VMR0015 trust chain](docs/guide-images/32-sr-trustchain.jpg)

## Calculation

The methodology equations are declared formula functions in the two math blocks (`fnBE`, `fnPE`, `fnER`, `fnQPW21`, `fnQPW22`, `fnFuel`, `fnPELoad`, and the sampling and fNRB functions). The block calls those functions for the equation results. `creditedBE`, `projectPE` and `emissionReduction` are declared formulas and are written to `creditedBaseline`, `projectEmissions` and `emissionReduction`. The JavaScript prepares the rows and runs the checks. It does not return a document, so a returned object cannot replace those outputs. A declared formula output is kept when it is finite and matches the row total; any mismatch throws an error rather than overwriting the formula. On submit, the policy writes `templateVersion` and `ghgType` on the project description and the monitoring report, so the calculation switch can select the ex-ante or ex-post block. Those two fields stay on the document root. A non-fossil fuel with no section 9.2 fNRB determination is counted at fNRB = 0 and flagged. The Appendix 2 fNRB cross-check compares the appendix value with the fNRB actually applied to the fuel rows. The project start date is read from the template path `projectDetails.startDates`. Vintage rows are written as `YYYY-MM-DD` wherever the schema requires a date. For a proportion (`m`, `X_boil`, `BL_fuel`), the sample size used by the monitoring calculation comes from the sampled records. `X_boil` and `BL_fuel` survey rows are counted on the matching registered project-description section. A missing sampling record for `m`, `X_boil` or `BL_fuel` stops that section, so the section earns no reductions. The calculation writes the baseline, project and leakage results, and the section 4.5.2 summary, back onto the form. On v5.0B the 4.5.2 vintage rows and totals are written from the calculation, with each value in the type that schema declares: `snNetReductions`, `snNetRemovals`, `snTotalNetReductions`, `snTotalNetRemovals`, `spTotalReductions` and `spTotalRemovals` are strings, and the other summary amounts are numbers. The monitoring-report summary rows are written with country, methodology and ISO dates. On v5.0A the summary and vintage amounts are numbers. On v5.0B `snTotalReductions`, `snTotalRemovals`, `vtReductions`, `vtRemovals`, `spReductionsMinusBuffer` and `spRemovalsMinusBuffer` are strings. The ex-ante versus ex-post table writes `exAnte`, `achieved` and `percentage` as numbers on both files. A monitoring period that crosses a calendar year splits the period ex-ante figure across the vintage rows by day count. The project-description `beResult`, `peResult` and leakage result are annual values: the crediting-period totals on the emission-reduction document are divided by `crediting_years`. Calculation preview reads a TOOL30 NRB or RB value only when the fNRB determination selects option 2.

### Calculation test cases

The charcoal methodology-check case is: Q = 1,000,000 L, m = 0.95, X_boil = 0.88, eta_wb = 0.15, Adj_LE = 0.95, one charcoal row with no matching fNRB determination, and project emissions 5.666666667. Year-1 reductions are 79.184752769. The full-year ex-post case, period 2027-07-01 to 2028-06-30, m = 1 and eligible water 999,900 L, is `ER_final_total` 83.641685221. Both are in [docs/SUBCALCULATIONS.md](docs/SUBCALCULATIONS.md). Both recorder files include the accounts, the year-1 charcoal project description calculation, and rejection, and replay to integrity total 100. End-to-end dry-run issuance on both files issues 83 VCUs (`floor(83.641685221)`, status `Issued`).

A public-registry real-data test run on VCS 5771 (*Thirst for Life: A Clean Water Initiative*, South Africa; test run on public registry data, not an issuance claim) is documented in [docs/SUBCALCULATIONS.md](docs/SUBCALCULATIONS.md), with Guardian dry-run captures in [docs/ui/](docs/FORM_FILLING_GUIDE.md#ui-evidence-in-this-package) (`BE_y = ER_final_total = 710.949788145`, VCU status `Issued`, minted token amount `710`).

## File Inventory

| File | Use |
|---|---|
| [`policy/VMR0015_v4.2.6_VCS-v5.0A.policy`](<policy/VMR0015_v4.2.6_VCS-v5.0A.policy>) | Project start date before 1 July 2027. VCS v5.0A templates. |
| [`policy/VMR0015_v4.2.7_VCS-v5.0B.policy`](<policy/VMR0015_v4.2.7_VCS-v5.0B.policy>) | Project start date on or after 1 July 2027. VCS v5.0B templates. |
| [`policy.yml`](<policy.yml>) | Manifest for this version. |
| [`AUDIT.md`](<AUDIT.md>) | Full 18-item issue #7707 compliance matrix, side-by-side methodology equation check, negative gate proofs, and live testnet verification. |
| [`ANSWERS.md`](<ANSWERS.md>) | The four questions on issue 7707. |
| [`docs/FORM_FILLING_GUIDE.md`](<docs/FORM_FILLING_GUIDE.md>) | Roles, workflow and how to fill the forms. |
| [docs/ui/](docs/FORM_FILLING_GUIDE.md#ui-evidence-in-this-package) | Illustrative dry-run screenshots and the [issuance walkthrough video](docs/ui/issuance-walkthrough.mp4), indexed in the form-filling guide. |
| [docs/images/](docs/images/) | Workflow diagram as a PNG image and an editable draw.io file. |
| [docs/VMR0015_Guardian_User_Flow_Guide.pdf](docs/VMR0015_Guardian_User_Flow_Guide.pdf) | Complete 26-page Guardian User Flow Guide covering schemas, calculation logic, and annotated Ex-Ante / Ex-Post Dry Run steps. |
| [docs/guide-images/](docs/guide-images/) | Annotated Guardian 3.8.1 Dry Run screenshots used in the User Flow Guide and README. |
| [docs/schemas/](docs/schemas/) | Complete schema workbooks for the v5.0A and v5.0B policies. |
| [`evidence/VMR0015_v4.2_VCS-v5.0A.record`](<evidence/VMR0015_v4.2_VCS-v5.0A.record>) | Recorder file for the v5.0A charcoal walkthrough: accounts, one submitted project description (year-1 `emissionReduction` 79.184752769), and rejection. Replays to integrity total 100. |
| [`evidence/VMR0015_v4.2_VCS-v5.0B.record`](<evidence/VMR0015_v4.2_VCS-v5.0B.record>) | Recorder file for the v5.0B charcoal walkthrough: accounts, one submitted project description (year-1 `emissionReduction` 79.184752769), and rejection. Replays to integrity total 100. |
| [`verra-templates/`](<verra-templates/>) | The twelve VCS v5.0A and v5.0B template files these policies were built from. |
| [`docs/BEST_PRACTICES.md`](<docs/BEST_PRACTICES.md>) | The thirteen methodology-digitization rules, and where each one is in these files. |
| [`docs/SUBCALCULATIONS.md`](<docs/SUBCALCULATIONS.md>) | Each sub-calculation against an independent hand value, plus the VCS 3599 workbook check. |
| [methodology/](methodology/README.md) | Official VMR0015 v1.0 methodology and the documents it cites, with source links and versions. |
| [datasets/](datasets/README.md) | Excel calculation datasets with formulas, inputs and comparisons against Guardian results, including VCS 5771. |

Template effective dates: The template files are shipped exactly as published by Verra and are not edited. Six of them state that v5.0A applies to a project start date before 1 January 2027, because they were issued before Verra moved the VCS Version 5 effective date to 1 July 2027 (Verra, "New Effective Date for VCS Version 5", 27 October 2026, https://verra.org/new-effective-date-for-vcs-version-5/). The policies apply the current rule: v5.0A for a project start date before 1 July 2027 and v5.0B for a start date on or after 1 July 2027, enforced at runtime by the project start-date guard.

## Testnet Publication Evidence

Published on Hedera Testnet with Guardian 3.8.1.

| Variant | Version | Policy ID | Topic ID | Instance Topic ID | Message ID | Token ID (fungible) | Mirror-Node Supply | PP `0.0.12099949` Balance |
|---|---|---|---|---|---|---|---:|---:|
| **VCS v5.0A** (`< 2027-07-01`) | `4.2.6` | `6b393c1bdff06b6c181cc99d` | [`0.0.12138829`](https://hashscan.io/testnet/topic/0.0.12138829) | [`0.0.12139000`](https://hashscan.io/testnet/topic/0.0.12139000) | `1798914319.374758443` | [`0.0.12138999`](https://hashscan.io/testnet/token/0.0.12138999) | `793` | `793` |
| **VCS v5.0B** (`>= 2027-07-01`) | `4.2.7` | `6b393d26dff06b6c181cdeb8` | [`0.0.12138872`](https://hashscan.io/testnet/topic/0.0.12138872) | [`0.0.12139028`](https://hashscan.io/testnet/topic/0.0.12139028) | `1798914532.815736104` | [`0.0.12139027`](https://hashscan.io/testnet/token/0.0.12139027) | `793` | `793` |

Both tokens hold `83` ex-post Charcoal VCUs (`ER_final_total = 83.641685221`) plus `710` VCS 5771 real-data VCUs (`BE = ER_final_total = 710.949788145`), totaling `793` fungible VCUs held by Project Proponent `0.0.12099949`. See [AUDIT.md](AUDIT.md) for the complete 18/18 issue #7707 compliance matrix.

## References

- [Verra VMR0015 v1.0](https://verra.org/methodologies/vmr0015-revisiontoams-iii-av-low-greenhouse-gas-emitting-safe-drinking-water-production-systems-v1-0/)
- [CDM AMS-III.AV v09.0](https://cdm.unfccc.int/methodologies/DB/1RI5RYY0YOWJ1XN528363GFF7Q9LV3)
- [Methodology and cited documents in this package](methodology/README.md)
- [Verra: New Effective Date for VCS Version 5](https://verra.org/new-effective-date-for-vcs-version-5/)
- [Verra VCS Program Version 5 resources](https://verra.org/programs/verified-carbon-standard/vcs-program-version-5-resources/)
