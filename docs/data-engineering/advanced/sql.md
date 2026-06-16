# SQL beyond SELECT

> The SQL features that distinguish a senior practitioner from someone
> who can JOIN two tables.

## Window functions, revisited

The `OVER ()` clause was covered in the [SQL primer](../../fundamentals/foundations/sql.md);
the senior moves:

```sql
-- Rolling 365-day count of encounters per person
SELECT person_id, visit_start_date,
       COUNT(*) OVER (
         PARTITION BY person_id
         ORDER BY visit_start_date
         RANGE BETWEEN INTERVAL '365' DAY PRECEDING AND CURRENT ROW
       ) AS visits_past_year
FROM visit_occurrence;
```

Range frames (`RANGE BETWEEN INTERVAL '...'`) work on the *value* of the
order-by column, not the row position. The right shape for time-windowed
features.

```sql
-- Gap between consecutive observations
SELECT person_id, observation_date,
       observation_date - LAG(observation_date) OVER (
         PARTITION BY person_id ORDER BY observation_date
       ) AS days_since_prior
FROM observation;
```

`LAG()` / `LEAD()` are the cleanest way to express "compared to the
prior / next row".

## Recursive CTEs

When you need to walk a hierarchy:

```sql
-- All descendants of "Diabetes mellitus" in SNOMED
WITH RECURSIVE descendants AS (
  SELECT 73211009 AS concept_id, 0 AS depth        -- root
  UNION ALL
  SELECT cr.concept_id_2, d.depth + 1
  FROM descendants d
  JOIN concept_relationship cr
    ON cr.concept_id_1 = d.concept_id
   AND cr.relationship_id = 'Is a'
   AND cr.invalid_reason IS NULL
)
SELECT * FROM descendants;
```

In OMOP you usually have `concept_ancestor` precomputed, but for ad-hoc
hierarchy walks (org chart, anatomy hierarchy, ICD chapter rollup) the
recursive CTE is the right tool. Postgres, Snowflake, BigQuery,
DuckDB, ClickHouse all support `WITH RECURSIVE`.

## MERGE / UPSERT

```sql
MERGE INTO person p
USING staging_person s ON p.person_source_value = s.source_id
WHEN MATCHED AND p.birth_datetime <> s.birth_datetime THEN
  UPDATE SET birth_datetime = s.birth_datetime,
             fhir_last_updated = s.fhir_last_updated
WHEN NOT MATCHED THEN
  INSERT (person_id, person_source_value, birth_datetime, fhir_last_updated)
  VALUES (s.person_id, s.source_id, s.birth_datetime, s.fhir_last_updated);
```

`MERGE` is the right primitive for SCD-type-2 maintenance, FHIR
refresh, and Bulk-Data upsert. Use it; resist the urge to compose
INSERT + DELETE + UPDATE separately.

## LATERAL joins

```sql
-- For each person, their most recent HbA1c
SELECT p.person_id, lab.measurement_date, lab.value_as_number
FROM person p
CROSS JOIN LATERAL (
  SELECT measurement_date, value_as_number
  FROM measurement m
  WHERE m.person_id = p.person_id
    AND m.measurement_concept_id = 3004410
  ORDER BY measurement_date DESC
  LIMIT 1
) lab;
```

LATERAL is "for each row in the outer table, run this subquery". Cleaner
than `ROW_NUMBER() OVER ... = 1` for top-N-per-group patterns, and the
optimizer plans it well.

## Query plans

`EXPLAIN ANALYZE` (Postgres), `EXPLAIN` (Snowflake / BigQuery's plan
view), Spark's `df.explain()`. The plan tells you:

- Is the filter pushed down to the file scan, or applied after?
- Is the join a hash join, sort-merge, or broadcast?
- Are statistics up-to-date (`ANALYZE`, `OPTIMIZE STATISTICS`)?

For biomedical analytic tables, the bug is almost always "no partition
pruning happened because the filter was on a derived column". Reading
the plan is 5 minutes; rewriting the query to fix it is 1 minute; not
reading the plan can cost a 4-hour scan.

## Materialised views

Pre-computed query results that refresh on a schedule or on-demand.
Snowflake `DYNAMIC TABLE`, BigQuery materialized view, Postgres
`CREATE MATERIALIZED VIEW`, Iceberg with `dbt-materialized-view`. Useful
for "common cohort baseline" derived from `concept_ancestor` walks that
are expensive every run.

## Window-function-as-feature-engine

Most ML feature engineering for tabular EHR is "window function over a
time-bounded patient history". You can compute lab trends, drug counts,
encounter rates, and risk scores entirely in SQL with window functions.
For lots of features at scale, see [Featureform](https://featureform.com/),
[Feast](https://feast.dev/), or write your own with dbt.

## Where to next

[Distributed systems](distributed-systems.md) — the engines behind
modern SQL at scale.
