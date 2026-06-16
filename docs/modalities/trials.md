# Clinical trials — CDISC

> Regulated clinical research has its own data standards, validators, and
> submission targets. If your project touches FDA, EMA, or PMDA submission
> data, you must speak CDISC.

## What CDISC is

The [Clinical Data Interchange Standards Consortium](https://www.cdisc.org/)
maintains a stack of standards for clinical-trial data, end-to-end from
case-report form (CRF) to submission. The stack:

```mermaid
flowchart LR
    A[Protocol] --> B[CDASH<br/>CRF data]
    B --> C[SDTM<br/>tabulation]
    C --> D[ADaM<br/>analysis]
    D --> E[Tables, Listings,<br/>Figures]
    D --> F[FDA / EMA<br/>submission]
```

- **CDASH** — Clinical Data Acquisition Standards Harmonization. Standards
  for how CRFs collect data.
- **SDTM** — Study Data Tabulation Model. Standard relational
  representation of the trial database. The "raw" data the agency sees.
- **ADaM** — Analysis Data Model. Analysis-ready datasets derived from
  SDTM, with one row per analysis subject per timepoint.
- **Define-XML** — machine-readable metadata for SDTM / ADaM that
  accompanies a submission.
- **CDISC SHARE** — a controlled-terminology repository.

## Where this fits in the trial lifecycle

```mermaid
flowchart LR
    A[Site / EDC<br/>captures CRF data] --> B[Sponsor cleans<br/>and locks]
    B --> C[Convert to SDTM]
    C --> D[Derive ADaM]
    D --> E[Statistical analysis<br/>per SAP]
    E --> F[CSR + TLFs]
    F --> G[FDA submission<br/>eCTD with SDTM + ADaM]
```

The EDC (Electronic Data Capture) system — Medidata Rave, Veeva CDB,
OpenClinica, REDCap — is the upstream production system. SDTM and ADaM
are the analytic representations a CRO / biostatistics team produces.

## Format

Historically: SAS XPT files (`.xpt`, SAS Transport Format v5/v8). The
agencies still expect XPT for submission. Modern analytic work uses
Parquet or CSV internally and converts to XPT only at submission time.

Each domain (subject, demographics, adverse events, lab, etc.) is one
table with a fixed two-letter code. Common SDTM domains:

| Code | Domain | Meaning |
|------|--------|---------|
| DM | Demographics | One row per subject |
| AE | Adverse Events | One row per AE |
| LB | Laboratory | One row per lab measurement |
| VS | Vital Signs | One row per vital sign |
| CM | Concomitant Meds | One row per med |
| EX | Exposure | Dosing records |
| DS | Disposition | One row per disposition event |

Each domain has required columns (USUBJID — unique subject ID, study
specific — is the central identifier). The CDISC controlled-terminology
documents define allowed values.

## Volume and access pattern

Trials are tiny by data-engineering standards. A Phase III oncology trial
might have 500 subjects, ~50 visits each, ~1000 lab measurements per
subject — total ~250k LB rows. A late-stage submission is at most a few
GB. The "scale" challenge in trials data is correctness and provenance,
not throughput.

The compute pattern is batch — produce SDTM, produce ADaM, run the SAP-
specified analyses, freeze. Real-time trial analytics (e.g., for safety
review) exist but use derived views over the same SDTM.

## Identifiers and joins

- `STUDYID` — the trial.
- `USUBJID` — `<STUDYID>-<SITEID>-<SUBJID>`. Globally unique within a
  programme.
- `--SEQ` — sequence number within a domain (e.g., `LBSEQ`, `AESEQ`).
- `--TESTCD`, `--TEST` — what was measured (controlled vocabulary).

USUBJID is the foreign key that joins every SDTM table.

## Common traps

- **CDASH ≠ SDTM.** CDASH defines collection; SDTM defines tabulation.
  A direct copy from EDC to SDTM is almost always wrong; there's a
  domain-by-domain mapping step.
- **Unit normalisation.** SDTM `LBORRES` (original result) and
  `LBORRESU` (original unit) live next to `LBSTRESC` / `LBSTRESN` /
  `LBSTRESU` (standard result + unit). Studies often only validate the
  original columns; the standardised ones can be silently wrong.
- **Date imputation.** SDTM requires ISO 8601 dates with explicit
  partial-precision conventions. An adverse-event start date of
  "January 2024" should be `2024-01--` (yes, with the dashes). Many
  tools normalise these incorrectly.
- **PK datasets.** Pharmacokinetic data uses PC (PK Concentrations) and
  PP (PK Parameters) with their own conventions; specialised teams
  handle them.
- **Coding dictionaries.** Adverse events are coded against MedDRA;
  concomitant meds against WHODrug. Both are licensed (not open) and
  version-stamped per trial; cross-version comparison requires
  re-coding.

## Submission

FDA's [eCTD](https://www.fda.gov/drugs/electronic-regulatory-submission-and-review/electronic-common-technical-document-ectd)
is the structured submission format. The Module 5 study reports include
SDTM and ADaM datasets (XPT), Define-XML, the Statistical Analysis Plan
(SAP), Clinical Study Report (CSR), and the Tables, Listings & Figures
(TLFs). The Reviewer's Guide (cSDRG / ADRG) is a human-readable
companion.

PMDA (Japan) and EMA (EU) accept similar packages with regional tweaks.
The CDISC website is the source of truth for the current version of each
standard.

## Where to next

You're done with the modalities. Next, [Standards](../standards/index.md)
for the exchange formats that tie them all together, or
[Data engineering / Foundations](../data-engineering/foundations.md) for
the engineering layer.
