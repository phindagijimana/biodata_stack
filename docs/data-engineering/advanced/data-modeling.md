# Data modeling

> How to shape tables so the queries you want are fast and the
> invariants you need are enforceable.

## Three core schemas

- **OLTP / normalised (3NF).** What an EHR application uses. Optimised
  for writes and small targeted reads.
- **Dimensional / Kimball star.** What an analytic warehouse uses.
  Optimised for aggregate scans across a fact joined to its dimensions.
- **One Big Table (OBT) / wide.** A denormalised table per use case.
  Optimised for ML feature pipelines and dashboards.

OMOP-CDM is a *clinical-event* schema — closer to 3NF than to Kimball.
It's optimised for cohort queries, not analytic aggregations. Most
production OMOP stacks build a Kimball or OBT layer on top of OMOP for
dashboards.

## Facts vs. dimensions

- **Fact tables** record events: one row per condition occurrence, drug
  exposure, measurement, encounter.
- **Dimension tables** describe entities: persons, providers, locations,
  concepts.

Biomedical fact tables have an additional concept-id-as-dimension
relationship: every `*_concept_id` column is a foreign key into the
`concept` dimension. OMOP's `concept` table is the universal small
dimension.

## Slowly Changing Dimensions (SCD)

A patient's name, gender, or ZIP code can change. How you model that
change matters.

- **Type 1 — overwrite.** Lose history; queries always see current.
  Wrong for most biomedical work.
- **Type 2 — versioned rows.** New row with `valid_from` /
  `valid_to`; the natural key is unchanged but the surrogate key
  changes. Queries get point-in-time history.
- **Type 4 — current + history table.** A current dimension table
  alongside an append-only history table.

OMOP doesn't model SCD on `person` natively. If your study cares about
"what was their ZIP at time of encounter" you need SCD on top, often as
a `person_history` derived table.

## Bitemporal modelling

Two times per fact row:

- **Effective time** — when did it happen clinically.
- **Recorded time** — when did the source system record it.

A row is *bitemporal* if both are first-class columns. Late-arriving
data, retroactive corrections, and "what did we know when" reports all
need bitemporality.

[FHIR's `meta.lastUpdated`](https://hl7.org/fhir/R4/resource.html#Meta)
gives you recorded time. The clinical event time lives in
`effectiveDateTime` / `onsetDateTime` / `performedDateTime`.

## Surrogate keys

A short-lived identifier you assign in the warehouse, independent of
source-system identifiers. Patterns:

- **Hash-based.** `md5(source_system || source_id)`. Deterministic
  across re-runs.
- **Sequence.** Postgres `SERIAL`, Snowflake `IDENTITY`. Non-deterministic
  across re-runs; can cause idempotency problems.
- **UUID v7.** Time-ordered UUIDs. Useful when you want some lexical
  ordering.

OMOP uses sequence-style `person_id`s by default. For idempotent ETL,
the hash pattern is the safer default in 2026.

## Worked example — bitemporal OMOP person

```sql
CREATE TABLE person_history (
    person_id         BIGINT NOT NULL,
    birth_datetime    TIMESTAMP,
    gender_concept_id INT,
    race_concept_id   INT,
    ethnicity_concept_id INT,
    location_id       BIGINT,
    valid_from        TIMESTAMP NOT NULL,
    valid_to          TIMESTAMP NOT NULL,  -- '9999-12-31' if current
    fhir_last_updated TIMESTAMP NOT NULL,
    PRIMARY KEY (person_id, valid_from)
);

CREATE INDEX person_history_pit ON person_history (person_id, valid_from, valid_to);
```

Query "what was the patient's location at the time of encounter X":

```sql
SELECT ph.location_id
FROM visit_occurrence v
JOIN person_history ph
  ON ph.person_id = v.person_id
 AND v.visit_start_date BETWEEN ph.valid_from AND ph.valid_to
WHERE v.visit_occurrence_id = 12345;
```

## Where to next

[Lakehouse internals](lakehouse.md) — the storage layer this modelling
lives on.
