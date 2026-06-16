# dbt

> The transformation tool that won the warehouse layer. Templated SQL +
> lineage + tests, executed in your warehouse, version-controlled in git.

## What dbt is

[dbt](https://docs.getdbt.com/) (data build tool) is "make for SQL".
You write a SQL model per table; dbt:

- Templates SQL with Jinja so you can compose dependencies (`{{ ref('x') }}`).
- Builds a DAG from those `ref()` calls.
- Runs the models in topological order, in your warehouse.
- Runs your tests on the resulting tables.
- Generates a docs site with lineage from sources to gold.

The dbt-core CLI is open-source. The hosted offerings (dbt Cloud,
Cosmos, Coalesce alternatives) add scheduling and a UI on top.

## A minimal biomedical project

```
biodata_dbt/
├── dbt_project.yml
├── profiles.yml
├── models/
│   ├── sources.yml
│   ├── silver/
│   │   ├── stg_patient.sql
│   │   ├── stg_condition.sql
│   │   └── ...
│   └── gold/
│       └── cohort_t2dm.sql
├── tests/
│   └── assert_no_phi_in_gold.sql
└── seeds/
    └── t2dm_concept_ids.csv
```

A silver model:

```sql
-- models/silver/stg_condition.sql
{{ config(materialized='incremental', unique_key='id') }}

SELECT
    resource:id::string                       AS id,
    resource:subject:reference::string        AS subject_ref,
    resource:code:coding[0]:code::string      AS code,
    resource:code:coding[0]:system::string    AS code_system,
    to_date(resource:onsetDateTime::string)   AS onset_date,
    resource:meta:lastUpdated::timestamp      AS fhir_last_updated
FROM {{ source('bronze', 'condition') }}
{% if is_incremental() %}
WHERE resource:meta:lastUpdated::timestamp >
      (SELECT MAX(fhir_last_updated) FROM {{ this }})
{% endif %}
```

A gold model:

```sql
-- models/gold/cohort_t2dm.sql
{{ config(materialized='table') }}

WITH dm_codes AS (
  SELECT code FROM {{ ref('t2dm_concept_ids') }}
),

incident_dm AS (
  SELECT subject_ref AS person_id,
         MIN(onset_date) AS index_date
  FROM {{ ref('stg_condition') }}
  WHERE code IN (SELECT code FROM dm_codes)
  GROUP BY subject_ref
)

SELECT * FROM incident_dm
WHERE index_date >= '2020-01-01' AND index_date < '2025-01-01'
```

A schema test:

```yaml
# models/silver/sources.yml
version: 2
sources:
  - name: bronze
    schema: bronze
    tables:
      - name: condition
        columns:
          - name: resource
            tests:
              - not_null

models:
  - name: stg_condition
    columns:
      - name: id
        tests:
          - unique
          - not_null
      - name: code_system
        tests:
          - accepted_values:
              values: ['http://snomed.info/sct',
                       'http://hl7.org/fhir/sid/icd-10-cm']
```

## Why dbt wins for warehouse work

- **Lineage for free.** `{{ ref() }}` produces a DAG; `dbt docs generate`
  produces a browsable lineage graph.
- **Tests as first-class artefacts.** Schema tests, custom SQL tests,
  Great-Expectations-like checks via `dbt-expectations`.
- **Macros.** Reusable SQL snippets ({{ ... }}). Powerful and dangerous
  — easy to write logic that's hard for a non-dbt-fluent reader to
  follow.
- **Materialization strategies.** `table`, `view`, `incremental`,
  `materialized_view`, `snapshot`. Snapshots implement SCD type 2 in a
  few lines.
- **dbt-* packages.** [dbt-utils](https://github.com/dbt-labs/dbt-utils),
  [dbt-expectations](https://github.com/calogica/dbt-expectations),
  [elementary](https://www.elementary-data.com/),
  [re_data](https://github.com/re-data/re-data) for monitoring,
  [dbt-checkpoint](https://github.com/dbt-checkpoint/dbt-checkpoint)
  for git hooks.

## When dbt is not the right tool

- Per-subject scientific compute (genomics, imaging) — Snakemake / Nextflow.
- Streaming — Materialize / Flink.
- Heavy Python feature engineering — Spark + dbt or just Spark.
- Pure ML model training — outside dbt's lane.

## Modern dbt patterns

- **Surrogate keys.** `{{ dbt_utils.generate_surrogate_key([...]) }}` —
  deterministic across runs.
- **Pivots.** `{{ dbt_utils.pivot(...) }}` for "one row per patient,
  one column per lab".
- **Cohort macros.** `{{ omop.descendants_of(201826) }}` — encapsulate
  the recursive CTE.
- **Selective rebuilds.** `dbt build --select state:modified+`
  rebuilds only changed models and their downstream.

## In CI

The minimum dbt CI:

```bash
dbt deps
dbt parse                        # static check of refs / sources
dbt build --target ci            # build all models on the CI warehouse
dbt source freshness             # fail if source data is stale
```

## Where to next

[Data contracts](data-contracts.md) — the producer-side contract that
makes the silver layer trustworthy.
