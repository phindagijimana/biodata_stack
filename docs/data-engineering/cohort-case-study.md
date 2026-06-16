# EHR cohort case study

> A worked end-to-end example. The same pipeline shape covers ~70% of
> real biomedical research data engineering.

## The brief

Stakeholder request, in real-clinician sentences:

> *"I want all adults at our health system newly diagnosed with type 2
> diabetes in the past 5 years, with at least 12 months of records
> before diagnosis. For each, I need their baseline HbA1c, baseline
> BMI, baseline kidney function (eGFR), all metformin and sulfonylurea
> prescriptions in the 24 months after diagnosis, and any hospitalisation
> in that window. Output should be one row per patient."*

That's a typical observational-research data pull. We engineer it.

## Architectural shape (medallion)

```mermaid
flowchart LR
    A[FHIR Bulk Export<br/>from EHR] --> B[bronze/<br/>NDJSON, immutable]
    B --> C[silver/<br/>typed Parquet<br/>per resource]
    C --> D[gold/OMOP<br/>person, condition_occurrence,<br/>drug_exposure, measurement]
    D --> E[gold/cohort/<br/>dm_t2_cohort.parquet<br/>one row per patient]
    E --> F[Statistician's<br/>analysis]
```

The medallion architecture (Bronze → Silver → Gold) gives you four
properties for free:

- **Bronze is replayable.** Any silver / gold table can be regenerated
  from bronze by re-running the pipeline.
- **Silver is queryable.** Anyone with access can write SQL against
  FHIR-shaped tables without dealing with raw NDJSON.
- **Gold is study-specific.** One bronze + silver can produce many gold
  tables, one per study.
- **Each layer has its own retention, access tier, and audit policy.**
  Bronze typically lives in PHI-zone object storage; gold may be
  de-identified depending on the study and the DUA.

## Layer 1: Bronze (raw landing)

Ingest:

```bash
biodata-cli fhir-export \
    --base-url https://fhir.example.health \
    --group all-patients \
    --out s3://biodata/bronze/$(date +%F)/
```

Produces:

```
s3://biodata/bronze/2026-06-16/
├── Patient.ndjson.gz
├── Encounter.ndjson.gz
├── Condition.ndjson.gz
├── Observation.ndjson.gz
├── MedicationRequest.ndjson.gz
├── MedicationStatement.ndjson.gz
└── _manifest.json
```

Properties:

- Object store, write-once. No mutation after landing.
- Partitioned by export date.
- A `_manifest.json` records bytes, row counts per resource type, and the
  Bulk Data `$export` request and response headers.
- Encryption at rest with a customer-managed key (KMS).
- The bucket has a deny-all default; only the ingest service account can
  write; only the silver-layer job and authorised PHI users can read.

## Layer 2: Silver (typed Parquet)

```sql
-- silver_condition.sql, owned by dbt
{{ config(materialized='incremental', unique_key='id') }}

SELECT
    resource:id::string                            AS id,
    resource:subject:reference::string             AS subject_ref,
    resource:code:coding[0]:system::string         AS code_system,
    resource:code:coding[0]:code::string           AS code,
    resource:code:coding[0]:display::string        AS code_display,
    to_date(resource:onsetDateTime::string)        AS onset_date,
    resource:meta:lastUpdated::timestamp           AS fhir_last_updated,
    '{{ var("export_date") }}'::date               AS bronze_export_date
FROM raw.bronze_condition
WHERE resource:resourceType::string = 'Condition'
{% if is_incremental() %}
  AND resource:meta:lastUpdated > (SELECT MAX(fhir_last_updated) FROM {{ this }})
{% endif %}
```

Notes:

- One silver table per FHIR resource type.
- Strongly-typed, Parquet-backed, columnar — cheap to query.
- Carries the bronze provenance (`bronze_export_date`,
  `fhir_last_updated`).
- Incremental on `fhir_last_updated` so re-runs only process new data.

## Layer 3: Gold — OMOP-CDM

Run [OHDSI FHIR-to-OMOP ETL](https://github.com/OHDSI/ETL-FHIR) (or your
in-house equivalent) to produce the standard OMOP tables. Now downstream
queries are vocabulary-aware and joinable to OHDSI tools (ATLAS,
HADES, DataQualityDashboard).

## Layer 4: Gold — study cohort

```sql
WITH
incident_t2dm AS (
  -- First T2DM diagnosis date per person
  SELECT person_id, MIN(condition_start_date) AS index_date
  FROM condition_occurrence
  WHERE condition_concept_id IN (
    SELECT descendant_concept_id FROM concept_ancestor
    WHERE ancestor_concept_id = 201826  -- Type 2 diabetes mellitus
  )
  GROUP BY person_id
),

with_washout AS (
  SELECT i.person_id, i.index_date
  FROM incident_t2dm i
  JOIN observation_period op USING (person_id)
  WHERE i.index_date >= op.observation_period_start_date + INTERVAL '365' DAY
    AND i.index_date >= '2020-01-01'
    AND i.index_date <  '2025-01-01'
),

with_adult AS (
  SELECT w.* , p.year_of_birth
  FROM with_washout w JOIN person p USING (person_id)
  WHERE EXTRACT(YEAR FROM w.index_date) - p.year_of_birth >= 18
),

baseline_hba1c AS (
  SELECT person_id,
         LAST_VALUE(value_as_number) OVER (
           PARTITION BY person_id
           ORDER BY measurement_date
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
         ) AS baseline_hba1c
  FROM measurement
  WHERE measurement_concept_id = 3004410  -- HbA1c
    AND measurement_date BETWEEN ... AND ...
),

baseline_bmi AS (...),
baseline_egfr AS (...),
metformin_24m AS (...),
sulf_24m AS (...),
hosp_24m AS (...)

SELECT *
FROM with_adult
LEFT JOIN baseline_hba1c USING (person_id)
LEFT JOIN baseline_bmi USING (person_id)
LEFT JOIN baseline_egfr USING (person_id)
LEFT JOIN metformin_24m USING (person_id)
LEFT JOIN sulf_24m USING (person_id)
LEFT JOIN hosp_24m USING (person_id);
```

The cohort file is one row per patient with the requested columns.

## Where the five pillars show up

| Pillar | In this pipeline |
|--------|------------------|
| **Orchestration** | dbt for the silver-and-up SQL DAG; Airflow / Dagster for the upstream FHIR export and the manifest emission. |
| **Idempotency** | Bronze is write-once; silver is incremental on `fhir_last_updated`; gold materializes deterministically. |
| **Isolation** | One service account per layer; output paths scoped per layer; bronze deny-by-default. |
| **Observability** | Per-step row counts; cohort attrition table emitted at every WHERE clause; OHDSI Data Quality Dashboard run on the gold OMOP. |
| **Configuration** | One dbt profile per environment; secrets in AWS Secrets Manager; vocabulary version + dataset version pinned in `dbt_project.yml`. |
| **Audit** | Bronze read events logged via S3 access logs to CloudTrail; cohort gold access logged via Snowflake `ACCOUNT_USAGE.ACCESS_HISTORY`; query → user → patient set audit trail constructible end-to-end. |
| **PHI-aware** | A data-contract test runs at every layer asserting that no `Patient.name`, `Patient.identifier`, address, phone, or email field reaches silver; failure fails the build. |

## Cohort attrition

A non-negotiable artefact of any cohort pipeline. Emitted as a small
CSV alongside the cohort:

```
step                                                   n
=========================================================
After incident T2DM filter                          12,470
After ≥ 365 days washout                            10,206
After adult (≥ 18 at index)                         10,140
After 2020-01-01 ≤ index < 2025-01-01                8,711
After baseline HbA1c available                       6,902
Final cohort                                         6,902
```

A real statistician reading this will spot bias before they touch the
analysis. A missing attrition table is a research-integrity smell.

## Where this would go next

- For an interventional question (does metformin protect against X?):
  target-trial emulation, propensity scoring, sensitivity analyses.
- For an ML question (predict 5-year MACE risk in this cohort): split
  *before* feature engineering; site-aware split; calibration plot. See
  [AI / Tabular EHR models](../ai/tabular-ehr.md) and
  [AI / Evaluation pitfalls](../ai/evaluation.md).
- For a registry / shareable deliverable: de-identification under HIPAA
  Safe Harbor or Expert Determination before release; DUA in place
  before release. See [Privacy / Safe Harbor vs Expert Determination](../privacy/safe-harbor-expert-determination.md).

## Where to next

[Concepts in depth](concepts.md) — the next level of detail on each
engineering concept this case study touched.
