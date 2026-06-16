# EHR & claims

> The structured clinical layer. The largest modality by row count, the
> noisiest per row, and the one every other modality has to be linked
> to before it becomes a clinical study.

## Producers

- **EHR systems.** Epic, Oracle Health (formerly Cerner), Meditech,
  Allscripts, athenahealth, eClinicalWorks, OpenEMR. Each has its own
  data model; each emits HL7v2 or FHIR for interchange.
- **Practice management / scheduling.** Often a separate vendor.
- **Lab Information Systems (LIS).** Distinct from the EHR; feed lab
  results back via HL7 ORU messages.
- **Radiology Information Systems (RIS).** Drive imaging orders and
  reports.
- **Pharmacy systems.** Inpatient pharmacy + retail pharmacy + e-prescribing
  networks (Surescripts).
- **Health Information Exchanges (HIEs).** Regional or state-level
  patient-record aggregators.
- **Payors.** Claims, eligibility, formularies.

The same patient touches multiple of these in one visit. Joining them is
half the work of clinical data engineering.

## Formats

| Format | What it is | Used for |
|--------|------------|----------|
| **HL7v2 pipe-delimited** | Legacy clinical messaging | Real-time feeds within a hospital |
| **CCDA / CCD XML** | Clinical document | Cross-system summaries |
| **FHIR R4 JSON** | Modern resource-based exchange | APIs, modern integrations, USCDI |
| **X12 837/835** | Claims and remittance | Payer-side data |
| **NCPDP** | Pharmacy claims | Retail pharmacy data |
| **OMOP-CDM** | Standardised analytic relational schema | Research warehouses |
| **i2b2** | Star-schema analytic warehouse | Research warehouses |
| **PCORnet CDM** | Standardised analytic schema | PCORnet research network |

OMOP and i2b2 are *storage* CDMs designed for research analytics; FHIR
and HL7v2 are *exchange* formats. Don't try to do cohort analytics in
FHIR JSON directly. Land it, normalise it, then query.

See [Standards / index](../standards/index.md) for the per-format
deep-dives.

## Volume and access pattern

A typical academic medical centre running a research warehouse:

- 1–10 M unique patients.
- 100 M – 10 B individual `Observation`s.
- 100 GB – 1 TB structured data; multi-TB of clinical notes.
- 1–10 TB of imaging meta-data (the imaging itself sits in PACS).

This is comfortably within a single Postgres + pgvector / DuckDB +
S3-on-Iceberg setup; you don't need Spark unless you're at the
N3C / NHS / population-registry scale.

## Identifiers and joins

We covered the core in [Identifiers & linkage](../fundamentals/identifiers.md).
Re-emphasising in EHR context:

- `person_id` (OMOP) ↔ `Patient.id` (FHIR) ↔ MRN (EHR-native) — three
  layers of ID.
- `visit_occurrence_id` is one *encounter*. A single hospital admission
  may span multiple visit_occurrence rows depending on ETL conventions.
- `provider_id` is often "the user who entered the record", not "the
  responsible clinician".
- A patient's death event lives in `death` in OMOP. Death dates from the
  EHR are unreliable; states' vital records or SSDI feeds are better
  but slower.

## Common traps

- **Problem-list vs. encounter-coded conditions.** Problem lists are
  clinician-curated active conditions. Encounter-coded conditions appear
  on bills. They overlap; they don't agree; phenotype definitions need
  to specify which.
- **The "first observation" trap.** A condition's first appearance in
  the EHR is the first *recording*, not the first *occurrence*. A
  patient who transferred in with a 10-year-old diabetes history has a
  first observation at the day of transfer.
- **The "last observation" trap.** Loss to follow-up looks identical to
  "patient hasn't changed". A 2-year gap in records is more often "left
  the health system" than "no events in 2 years".
- **Code system drift.** Same patient, same diagnosis, but the ICD-10-CM
  code changed in the 2024 annual update. Looks like clinical change in
  a longitudinal model; isn't.
- **Free text.** ~50% of the clinical signal lives in notes. Pure
  structured-data phenotypes miss things only mentioned narratively.
- **Mixed EHR vendors after a merger.** Health systems acquire each
  other; their data systems do not merge cleanly. Five years post-merger
  there may still be two `Patient` resources for the same person in two
  sub-systems.

## Claims data

US claims data covers care that touches the payor, which is most of US
care. Claims advantages:

- Longitudinal across providers (anywhere a patient bills the payor).
- Complete for billable services.
- Standard codes (CPT / HCPCS / ICD-10-CM).

Claims disadvantages:

- Limited clinical detail. No lab values, no vitals, no notes.
- Coding optimised for reimbursement, not clinical truth (upcoding,
  rule-out diagnoses).
- Lagged. Adjudication takes weeks; finalisation takes months.

Most strong observational research uses *both* EHR and claims linked at
the patient level; Optum, IBM MarketScan, Merative, Truveta are
commercial vendors of linked-EHR-plus-claims at scale.

## Where to next

[Wearables](wearables.md), [Pathology](pathology.md), or
[Clinical trials](trials.md) — depending on the other modality your
project touches. For the engineering layer that ingests all of this,
start at [Data engineering / Foundations](../data-engineering/foundations.md).
