# SQL — primer

## Why SQL, when pandas exists

Most biomedical analytic stores you'll meet are relational —
OMOP-CDM in Postgres or DuckDB; MIMIC-IV in BigQuery; clinical-trial
SDTM in Snowflake. The query is the contract. Reading the query is the
fastest way to know what someone actually computed.

Pandas can do everything SQL can, but:

- You can't share a pandas notebook with a clinical data warehouse team.
- A SQL engine plans the query against statistics it has about the data;
  a pandas script doesn't.
- A SQL string is portable across engines; a pandas pipeline is not.

## Read this first

If you've never written SQL, work through
[*Modern SQL*](https://modern-sql.com/) (Markus Winand, free online).
For OMOP-specifically, the
[OHDSI book of OMOP](https://ohdsi.github.io/CommonDataModel/) ships with
worked queries.

## SQL features that matter for biomedical work

### Joins

```sql
SELECT p.person_id, c.condition_concept_id, c.condition_start_date
FROM person p
JOIN condition_occurrence c USING (person_id)
WHERE c.condition_concept_id IN (201826, 201254)  -- T2DM, T1DM (OMOP)
```

Inner join, left join, anti-join (`WHERE NOT EXISTS`) — the three you'll
write 90% of the time. The OMOP-CDM common queries cookbook is
`SELECT ... FROM person JOIN condition_occurrence USING (person_id)`
half the time.

### Window functions

The single most underused feature for cohort building.

```sql
-- First diabetes diagnosis per person
SELECT person_id, condition_start_date AS index_date
FROM (
  SELECT person_id, condition_start_date,
         ROW_NUMBER() OVER (PARTITION BY person_id ORDER BY condition_start_date) AS rn
  FROM condition_occurrence
  WHERE condition_concept_id IN (201826, 201254)
)
WHERE rn = 1
```

Internalise `ROW_NUMBER()`, `RANK()`, `LAG()`, `LEAD()`, and the
`OVER (PARTITION BY ... ORDER BY ...)` syntax. They will replace 50% of
the Python loops you would otherwise write.

### CTEs

```sql
WITH cases AS (
  SELECT person_id, MIN(condition_start_date) AS index_date
  FROM condition_occurrence
  WHERE condition_concept_id IN (201826, 201254)
  GROUP BY person_id
)
SELECT p.person_id, p.year_of_birth, c.index_date
FROM person p JOIN cases c USING (person_id)
```

CTEs (`WITH x AS (...)`) make queries readable. They are the SQL
equivalent of named intermediate variables.

### Window functions for survival prep

```sql
SELECT person_id, observation_start, observation_end,
       LEAD(observation_start) OVER (PARTITION BY person_id
                                     ORDER BY observation_start) - observation_end
       AS days_until_next_obs
FROM observation_period
```

This is how you compute "days between visits" or "gaps in coverage"
without a Python loop.

## Engines you'll meet

- **PostgreSQL** — open-source workhorse; the OHDSI reference engine for
  OMOP.
- **DuckDB** — embedded analytic engine. *Excellent* for cohort building
  on a laptop; reads Parquet directly with no ETL.
- **BigQuery / Snowflake / Redshift** — cloud warehouses. Same SQL with
  vendor-specific extensions. MIMIC-IV is published on BigQuery.
- **Trino / Athena** — query engines over object stores (S3, GCS). The
  lakehouse pattern.

The chapter on [SQL beyond SELECT](../../data-engineering/advanced/sql.md)
goes into the engine-specific bits: query plans, partitioning, the
lateral-join trick, recursive CTEs, MERGE.

## What you should be able to do after this primer

- Join two tables on a foreign key.
- Use a CTE to give an intermediate result a name.
- Use a window function to pick the first event per person.
- Read someone else's `WITH ... SELECT` query and explain it back.

## Where to next

[Statistics](statistics.md) — the next reading-code skill.
