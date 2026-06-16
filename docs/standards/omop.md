# OMOP-CDM & OHDSI

> The dominant relational common-data-model for observational health
> research. If you ever want to ship a study that runs on someone else's
> data without seeing it, OMOP is how.

## What OMOP-CDM is

[OMOP-CDM](https://ohdsi.github.io/CommonDataModel/) — Observational
Medical Outcomes Partnership Common Data Model — is a *storage* standard:
a fixed relational schema with a fixed vocabulary mapping. It's
maintained by the [OHDSI](https://www.ohdsi.org/) community.

- Current version: **CDM v5.4** (2024). v6 has been in design.
- ~40 tables, partitioned into clinical, vocabulary, derived, and
  results.
- All clinical concepts (conditions, drugs, procedures, observations,
  measurements) are mapped to OHDSI **Standardized Vocabulary** concept
  IDs.
- Public reference implementation: PostgreSQL. Production deployments
  also run on Snowflake, Redshift, BigQuery, DuckDB, SQL Server, Spark.

## The clinical-event tables

```mermaid
flowchart TB
    PERSON --> VO[visit_occurrence]
    PERSON --> CO[condition_occurrence]
    PERSON --> DE[drug_exposure]
    PERSON --> PO[procedure_occurrence]
    PERSON --> ME[measurement]
    PERSON --> OB[observation]
    PERSON --> DT[death]
    VO --> CO
    VO --> DE
    VO --> PO
    VO --> ME
    VO --> OB
```

- **`person`** — one row per individual.
- **`visit_occurrence`** — one row per encounter.
- **`condition_occurrence`** — one row per recorded condition.
- **`drug_exposure`** — one row per medication exposure (prescription,
  dispense, or administration).
- **`procedure_occurrence`** — one row per procedure.
- **`measurement`** — one row per numeric measurement (labs, vitals).
- **`observation`** — one row per non-numeric observation (social
  history, family history, surveys).
- **`death`** — at most one row per person.

Plus *eras* (`condition_era`, `drug_era`) for derived "consecutive
period" abstractions, *observation_period* for "when do we have data
for this person", and ten more.

## The vocabulary tables

Every code from every source vocabulary gets a `concept_id`. The
`concept_relationship` table holds maps between vocabularies; the
`concept_ancestor` table holds the SNOMED-CT hierarchy and analogous
hierarchies in other vocabularies.

```sql
-- All descendants of "diabetes mellitus" in the OHDSI vocabulary
SELECT descendant_concept_id
FROM concept_ancestor
WHERE ancestor_concept_id = 201820  -- diabetes mellitus (SNOMED)
```

This is the OMOP version of a value set. The
[ATLAS](https://atlas.ohdsi.org/) web app lets you author and version
"concept sets" interactively.

## Why OHDSI / OMOP exists

The killer property: **a study script that runs on one OMOP database
runs on every OMOP database**. The OHDSI community uses this for
federated network studies — a single SQL or R script ships to N sites,
each site runs it locally on its OMOP instance, and only aggregate
results come back.

This is the model behind:

- [Charybdis](https://www.ohdsi.org/charybdis/) — characterisation
  across the network.
- [LEGEND](https://ohdsi.github.io/Legend/) — large-evidence drug
  effects.
- [N3C](https://covid.cd2h.org/N3C/) — National COVID Cohort
  Collaborative.
- [DARWIN EU](https://www.darwin-eu.org/) — EU regulatory network for
  the EMA.

For a data engineer: pick OMOP if you want your work to be re-runnable
on other people's data without exporting yours.

## Worked SQL — an incident-diabetes cohort

```sql
WITH incident_dm AS (
  SELECT person_id, MIN(condition_start_date) AS index_date
  FROM condition_occurrence
  WHERE condition_concept_id IN (
    SELECT descendant_concept_id
    FROM concept_ancestor
    WHERE ancestor_concept_id = 201820  -- diabetes mellitus
  )
  GROUP BY person_id
),
washout AS (
  -- At least 365 days of observation before index, no prior diabetes
  SELECT i.person_id, i.index_date
  FROM incident_dm i
  JOIN observation_period op USING (person_id)
  WHERE i.index_date >= op.observation_period_start_date + INTERVAL '365' DAY
    AND i.index_date <= op.observation_period_end_date
)
SELECT person_id, index_date FROM washout;
```

This is the worked example expanded in the
[EHR cohort case study](../data-engineering/cohort-case-study.md).

## ETL: getting data into OMOP

The OHDSI community ships:

- **THEMIS** — conventions for how to model edge cases.
- **Usagi** — a vocabulary-mapping tool for source-code → concept_id.
- **WhiteRabbit + Rabbit-In-A-Hat** — source-database profiling and ETL
  design.
- **Achilles** — automated characterisation and data-quality dashboard.
- **DQD** (Data Quality Dashboard) — a battery of ~3,000 checks.

A typical OMOP ETL is months of work for an enterprise EHR; a few hours
for a Synthea or a small CSV extract.

## Common traps

- **`concept_id = 0`.** The OMOP convention for "no mapping found".
  Many downstream queries silently ignore zero IDs; cohort counts can
  silently drop.
- **`condition_source_value` retention.** Source codes are the audit
  trail. If your ETL drops them, you can't debug a mapping question
  later.
- **`visit_occurrence` collapsing.** Whether an emergency-then-admit
  becomes one visit row or two is an ETL choice; conventions differ.
  Document yours.
- **Inpatient drug `drug_exposure` vs. claims.** The same medication
  may appear as inpatient admin, outpatient prescription, and pharmacy
  fill, with overlapping dates. Don't sum.
- **Vocabulary version mismatch.** A study script written against
  vocabulary v5.0 may reference concept IDs that were renamed in v5.1.

## Where to next

[DICOM](dicom.md) — the imaging counterpart. Or jump to
[Data engineering / EHR cohort case study](../data-engineering/cohort-case-study.md)
for an end-to-end worked example against OMOP.
