# How to fill VMR0015 version 4.2

Use v5.0A if the project start date is before 1 July 2027. Use v5.0B if it is on or after 1 July 2027. Do not mix the two files.

## Roles and what each one fills

| Role | Forms |
|---|---|
| Project Proponent | Account, project description, monitoring report, VCU request |
| VVB | Account, validation report, verification report |
| Admin | Listing, registration, issue. No project form. |

## Project description

1. Create the project proponent account and wait until it is approved.
2. Open Project Description. The form is the VCS template for this file (v5.0A or v5.0B).
3. On each template section, set Section status to Completed or Not applicable. Not applicable needs a justification. Completed needs the section filled. Submission is refused when a required section is empty and has no not-applicable justification. Section 3.5.1 needs the three regulatory-surplus answers.
4. In the quantification section, fill the VMR0015 methodology records: project sections, baseline fuels, fNRB determinations, baseline survey households, survey device-use rows, and the appendix parameters. Fuels, loads and survey rows are tables. A CSV can be uploaded.
5. For option 2.1, one row may stand for many units. Put that count in `functionalUnits`. Do not type one row per household when `t` comes from a 90/10 sample.
6. For one purpose-built wheeling plant that serves several loads, put each load on its own row and put the same PBWA id and the same generation on those rows. The calculation applies equation (9) once.
7. Save a draft if the form is not finished. Submit when it is. The policy rejects a crediting end date before the start date, a failed applicability condition, a duplicate id, and a value outside its range.
8. Status becomes Waiting for Approval. The registry must list it before a VVB can open it.

## Monitoring report

1. Open Monitoring Report and point it at the registered project.
2. Enter the monitored tables: functionality checks, water quantity, water quality, devices, sampling records, fuels and grid loads. Baseline-survey household rows stay on the registered project description. The monitoring report does not have a baseline-survey table.
3. On each monitoring section, the sampling table can hold a record for `m`, `X_boil` and `BL_fuel`. The sample size for `X_boil` and `BL_fuel` is the number of baseline-survey household rows on the matching registered project-description section. A typed sample size that disagrees with those rows is not used. A section is not credited when the registered project description has no survey rows and the monitoring section has no sampling record for that parameter. A valid sampling record together with the registered project-description survey rows can credit the section.
4. Submit. The calculation fills baseline, project and leakage results and the monitoring summary. Do not type those results by hand.

## Validation and verification

1. The VVB opens a Listed project description, writes the validation report, and approves or rejects. The validation report cover and the verification report appendix each ask for the VVB ID. Enter the same ID as the approved VVB account. The report is refused when that ID is missing or does not match.
2. A rejected project description, monitoring report, validation report or verification report is revised from that row with the Revise action. The previous answers stay. It is sent again. The form is not created from scratch. The same project ID is accepted on that revision. A revised validation or verification report is checked against the approved VVB account again.
3. After verification, the project proponent requests issuance. The registry issues the lower of the verified amount and the calculated amount, floored to a whole tonne.

## UI evidence in this package

The screenshots in [docs/ui](ui/) are illustrative dry-run captures of the forms, calculation results and issuance workflow. They do not display the version identifiers of the published fungible policies 4.2.6 and 4.2.7. Published identifiers and balances are listed under [Testnet publication evidence](#testnet-publication-evidence).

The recorder files `evidence/VMR0015_v4.2_VCS-v5.0A.record` and `evidence/VMR0015_v4.2_VCS-v5.0B.record` contain the accounts, the charcoal project description with its year-1 calculation, and the rejection of that project. Each replays to integrity total 100.

| File | Content |
|---|---|
| [08-select-role.png](ui/08-select-role.png) | Choosing a role (v5.0A) |
| [23b-regulatory-three-fields.png](ui/23b-regulatory-three-fields.png) | The three regulatory-surplus questions in v5.0A section 3.5.1 |
| [45-b-pd-template.png](ui/45-b-pd-template.png) | Project description template (v5.0B) |
| [73-a-calculation.png](ui/73-a-calculation.png) | Ex-post calculation, 83.641685221 tCO2e (v5.0A) |
| [75-a-verification.png](ui/75-a-verification.png) | VVB verification report (v5.0A) |
| [83-b-calculation.png](ui/83-b-calculation.png) | Ex-post calculation, 83.641685221 tCO2e (v5.0B) |
| [85-b-verification.png](ui/85-b-verification.png) | VVB verification report (v5.0B) |
| [86-b-vcu-issued.png](ui/86-b-vcu-issued.png) | Issued VCUs for the charcoal case (v5.0B) |
| [87-b-token-grid-83.png](ui/87-b-token-grid-83.png) | Trust chain for 83 VCUs (v5.0B) |
| [90-a-vcs5771-pd.png](ui/90-a-vcs5771-pd.png) | VCS 5771 project description (v5.0A) |
| [91-a-vcs5771-err.png](ui/91-a-vcs5771-err.png) | VCS 5771 calculated emission reductions (v5.0A) |
| [92-a-vcs5771-vcu-issued.png](ui/92-a-vcs5771-vcu-issued.png) | Issued VCUs for the charcoal case and VCS 5771 (v5.0A) |
| [93-a-vcs5771-token-grid.png](ui/93-a-vcs5771-token-grid.png) | Trust chain for 710 VCS 5771 VCUs (v5.0A) |
| [issuance-walkthrough.mp4](ui/issuance-walkthrough.mp4) | Video sequence of dry-run issuance for v5.0A and v5.0B |

v5.0A, choosing a role:

![v5.0A role choice](ui/08-select-role.png)

v5.0A, the three regulatory-surplus questions in section 3.5.1:

![v5.0A regulatory surplus](ui/23b-regulatory-three-fields.png)

v5.0B, the project description template:

![v5.0B project description](ui/45-b-pd-template.png)

## Dry-run issuance evidence

Immediately after verification submission, the ERR grid endpoint returned HTTP 503 for a few seconds on both policies; a follow-up read returned status `Verification submitted`, and `Issue VCUs` then minted token amount `83` with status `Issued`. That transient 503 was a read error during state propagation, not a mint failure.

The v5.0B trust chain for 83 VCUs:

![v5.0B trust chain token amount 83](ui/87-b-token-grid-83.png)

## Testnet publication evidence

Both policy variants were imported fresh into Guardian 3.8.1 and published to the Hedera testnet with real testnet role accounts.

### Published policies and tokens

| Variant | Version | Status | Policy ID | Policy Topic (HashScan) | Message ID | Token ID (HashScan) | Token Type | Mirror-Node Supply | PP Account Balance |
|---|---|---|---|---|---|---|---|---|---|
| VCS v5.0A | `4.2.6` | `PUBLISH` | `6b393c1bdff06b6c181cc99d` | [`0.0.12138829`](https://hashscan.io/testnet/topic/0.0.12138829) | `1798914319.374758443` | [`0.0.12138999`](https://hashscan.io/testnet/token/0.0.12138999) | `FUNGIBLE_COMMON` (`VCU VMR0015`) | `793` | `793` |
| VCS v5.0B | `4.2.7` | `PUBLISH` | `6b393d26dff06b6c181cdeb8` | [`0.0.12138872`](https://hashscan.io/testnet/topic/0.0.12138872) | `1798914532.815736104` | [`0.0.12139027`](https://hashscan.io/testnet/token/0.0.12139027) | `FUNGIBLE_COMMON` (`VCU VMR0015`) | `793` | `793` |

### Roles exercised on testnet

- **Standard Registry (`Administrator`):** `0.0.12046651` — imported and published both policies, assigned users, approved accounts, listed and registered project descriptions, approved validation, monitoring, and verification reports, and executed VCU issuance.
- **Project Proponent:** `0.0.12099949` — associated both HTS tokens, selected role, registered account, submitted project descriptions, monitoring reports, and VCU requests, and received `83` minted fungible VCUs per variant.
- **VVB:** `0.0.12099950` — selected role, registered account, approved project descriptions and monitoring reports, and submitted validation and verification reports.

### Published workflow figures

- Ex-ante charcoal: creditedBaseline = 84.8514194352, projectEmissions = 5.6666666667, emissionReduction = 79.184752769 tCO2e.
- Ex-post charcoal: BE_total = 89.308351888, PE_total = 5.666666667, ER_final_total = 83.641685221 tCO2e, minted 83.
- VCS 5771 ex-post: BE = ER_final_total = 710.949788145 tCO2e, minted 710.
- Mirror node: token 0.0.12138999 (v5.0A 4.2.6) and token 0.0.12139027 (v5.0B 4.2.7) each have supply 793, and Project Proponent 0.0.12099949 holds 793 on each.

The published identifiers and balances for the current pair are the table above. The screenshots and video under `docs/ui/` are illustrative dry-run captures.

### Verra templates and Guardian methodology best practices

- All 12 Verra VCS v5.0A and v5.0B template files are included in `verra-templates/` (4 active forms per variant plus 4 joint templates retained as reference files).
- Calculations use readable declared formulas with no JavaScript fallback, template advisory text is preserved, repeating records use tables with CSV upload, and multi-section forms use collapsible sections.
