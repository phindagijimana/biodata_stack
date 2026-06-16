# Concepts in depth

> The dozen ideas that show up in every later chapter, in one place.

## ETL vs. ELT

- **ETL** — Extract, Transform, Load. Transform happens in flight
  before landing in the warehouse. Classical pattern, less common now.
- **ELT** — Extract, Load, Transform. Land raw, transform in-warehouse
  with SQL or in-place compute. Modern pattern, dbt-shaped.

In biomedicine, the **bronze → silver → gold** layering of the
[cohort case study](cohort-case-study.md) is ELT: you land raw FHIR
NDJSON in bronze, then transform inside Snowflake / DuckDB / Spark.

ETL still wins when:

- You can't land identifiers in the analytic warehouse (de-identification
  must happen before landing).
- The source is too large to land in raw form economically.
- The downstream warehouse can't run the required transform efficiently
  (e.g., NLP on free-text, image preprocessing).

## Determinism

The same inputs + code → the same output. Sources of non-determinism in
biomedical pipelines:

- Implicit ordering after a group-by (parallelism reorders rows).
- `datetime.now()` baked into row content.
- Random initialisation in feature engineering.
- Non-stable surrogate-key generation (Snowflake `UUID_STRING()` is
  non-deterministic).
- Floating-point sums across parallel partitions.

The cures: sort before serialising; pin random seeds; use stable
surrogate keys (`md5_hash(natural_key + table_name)`); use Kahan
summation or use integer accumulators where you can.

## Schema, schema-on-read, schema-on-write

- **Schema-on-write** — declare the schema before writing; the writer
  enforces it. Postgres, Snowflake, Parquet + Iceberg / Delta.
- **Schema-on-read** — write whatever; consumers interpret. JSON in S3,
  text logs.

Bronze is typically schema-on-read (FHIR NDJSON has no enforced schema
beyond the spec). Silver onward is schema-on-write. The boundary at
silver is where you discover that your producer changed the schema —
this is what a [data contract](advanced/data-contracts.md) is for.

## Lineage

The graph that answers "which inputs produced this output?". A
manifest emitted per output gets you 80% of lineage for free. For full
lineage across many jobs, see [Catalogs & lineage](advanced/catalogs.md)
— OpenLineage / DataHub / Marquez / Atlan.

In biomedicine, lineage is also a compliance artefact: if a study
publishes a result, the lineage from publication-table back to source
FHIR resources must be reconstructable. That requires versioned
references at every layer (`bronze_export_date`, `vocabulary_version`,
`dbt_run_id`).

## Partitioning

How a table is split across files / blocks for efficient query.

- **Time partitioning.** `s3://bucket/silver/condition/year=2024/month=03/`.
  The default for most biomedical analytic tables.
- **Patient partitioning.** Bucket by `person_id % 1024`. Useful when
  most analyses scan all-time data for a cohort.
- **Resource-type partitioning.** Implicit in bronze (one file per
  FHIR resource type).
- **Vocabulary-version partitioning.** Pin the vocabulary version per
  partition; reanalyses against an old vocabulary stay reproducible.

Partition key choices have to match the dominant query pattern. A study
that always filters by `person_id` and never by date is mis-served by
time partitioning.

## Retries

Network blips, transient quota exhaustion, evicted spot instances.
Retries are routine — but **only safe under idempotency**.

Sane retry hygiene:

- Exponential backoff with jitter (avoid stampedes when many retries
  fire in sync).
- Cap at a small number (3–5). After that, page a human; don't retry
  forever.
- Surface the retry-count as a metric so you can spot creeping
  unreliability.
- Distinguish "transient" (network) from "permanent" (404, schema
  violation). Don't retry the latter.

A retry that creates duplicate rows is worse than no retry at all. The
[idempotency pillar](five-pillars.md) is what makes retries safe.

## Backfills

A backfill is "re-run for a historical window because we changed
something". They are the operational moment idempotency pays off most.

Patterns:

- **Full backfill.** Re-process every partition from the beginning.
  Possible only at small scale.
- **Targeted backfill.** Re-process specific partitions (e.g., "the last
  90 days, because the FHIR server retroactively updated a code system").
- **Shadow backfill.** Write outputs to a parallel path, compare, swap.
  The safest when you've changed transform logic on a critical table.

A pipeline with no plan for backfill ages badly: the day a coding bug is
discovered, the team faces the choice of "re-run everything" (downtime)
or "live with the bug" (correctness).

## Cost

A pipeline that runs at all is the bar; a pipeline that runs *cheaply*
is the senior bar. Three levers:

- **Compute.** Don't scan what you don't need (predicate pushdown,
  partitioning, columnar storage).
- **Storage.** Compression, lifecycle policies, archive tiers for
  bronze.
- **Network.** Same region as the source; same region as the consumer;
  avoid cross-region egress.

[FinOps](advanced/finops.md) chapter expands the senior view.

## Idempotent identifiers

When a pipeline lands a record that needs a stable ID across re-runs, the
right pattern is a *content-addressed* identifier:

```python
patient_id = sha256(f"{system}|{value}|{version}".encode()).hexdigest()[:16]
```

The same input always produces the same ID. Re-running the pipeline
doesn't produce a new patient row. This is also the right pattern for
deduplicating FHIR resources across multiple exports of the same data.

## Time as a first-class column

Every fact table has at least three time columns:

- **Event time** — when did it happen clinically (`condition_start_date`).
- **Recorded time** — when did the source system record it (`recorded_at`).
- **Loaded time** — when did your pipeline load it (`loaded_at`).

A row may have "event time = 2020-01-15, loaded time = 2026-06-16"
because it was just back-loaded from a historical export. Queries that
condition on event time get the clinical answer; queries that condition
on loaded time get the operational answer. Both are valid; mixing them
silently is the bug.

## Versioning everything

The principle: every artefact a downstream consumer sees has a version
they can reference.

- **Code:** git SHA in the manifest.
- **Container:** image tag + digest.
- **Vocabulary:** OHDSI Vocabulary release date.
- **Dataset:** bronze export date / dbt run id.
- **Cohort definition:** ATLAS concept-set hash.

The [Versioning everything](advanced/versioning.md) chapter expands the
pattern.

## Where to next

[Tooling landscape](tooling.md) — the concrete tools that implement
these concepts.
