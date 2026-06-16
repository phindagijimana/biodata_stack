# Performance & scale

> A pipeline whose dominant cost is "does it finish today" needs
> different thinking from one whose dominant cost is "is it correct".

## The three parallelism flavours

| Flavour | What you parallelise across | Where you'll meet it |
|---------|----------------------------|----------------------|
| **Embarrassingly parallel** | Independent units (subjects, samples, slides) | BIDS-App-per-subject; per-VCF analyses; per-WSI ML preprocessing |
| **Data-parallel** | Partitions of one logical table | Spark, Dask, Polars streaming |
| **Pipeline-parallel** | Stages of a DAG | Any orchestrator with concurrent task slots |

A research pipeline is almost always embarrassingly parallel at the
per-subject level. A warehouse SQL job is almost always data-parallel
at the per-partition level. Both can be pipeline-parallel across the
DAG.

When stuck, ask: "what is the unit I can scale across without
introducing cross-talk?" That's your parallelism axis.

## Profiling, not guessing

Common newcomer-DE failure: spend a week parallelising the wrong step.
Always profile first.

| Tool | Use |
|------|-----|
| `cProfile` + `snakeviz` / `pyspy` | Python single-process |
| `time` + `htop` / `nvtop` | Wall-clock + CPU + GPU at a glance |
| Spark UI | Spark job stages, skew, GC |
| `EXPLAIN ANALYZE` | Postgres / Snowflake / BigQuery query plan |
| Snowflake Query Profile | Per-step bytes scanned, spilled |
| `dbt --profile` + `dbt-loom` | dbt model timing |

A 30-minute profiling session before a 30-hour refactor is the cheapest
trade you can make.

## Caching

The right cache invalidation is "compute the answer fresh when the inputs
change; otherwise return the cached answer". The right cache key is
(inputs, code-version).

Implementations:

- **Output materialisation** — write Parquet to a known path. Re-runs
  skip when the manifest matches.
- **Memoisation** — `joblib.Memory`, `diskcache`, dbt incremental.
- **Warehouse result cache** — Snowflake and BigQuery cache identical
  queries automatically.
- **HTTP caching** — for external APIs (FHIR, UMLS, ClinVar), an HTTP
  cache (httpx + hishel) is the cheapest win in research pipelines.

In biomedicine, watch for caches that retain PHI. A "queries cache" in
the warehouse may hold rows from a controlled-access study; access to
the cache itself is a regulated event.

## Backfills

A backfill is a controlled re-computation of historical data. Common
triggers in biomedicine:

- A vocabulary release reclassified some concepts.
- A bug in the FHIR-to-OMOP ETL turned out to drop a category of
  events.
- A new column is requested for a previously-built cohort.

Hygiene:

- Backfill against a parallel output path, then atomic-swap.
- Bound the window (date range, person ID range).
- Throttle so you don't starve the live pipeline.
- Validate row-counts and key metrics against the previous version
  before swap.

A pipeline whose owner is afraid of backfills will accumulate "won't
fix" bugs over years.

## Columnar storage and predicate pushdown

The single biggest win for biomedical analytic tables. Parquet stores
column-by-column; queries that touch a few columns out of fifty pay only
for what they touch. Add Iceberg / Delta on top and you get partition
pruning + statistics-driven file skipping.

A SQL query like:

```sql
SELECT person_id, COUNT(*) FROM observation
WHERE observation_concept_id IN (3004410, 3004249)
  AND observation_date >= '2022-01-01'
GROUP BY person_id
```

against well-partitioned Iceberg-on-Parquet may scan kilobytes; against
the same data as JSON-lines, it would scan terabytes.

## Skew

The performance bug specific to data-parallelism. A patient with
100,000 lab values lives on one partition; the other 999 partitions are
done in 30 seconds; the one heavy partition runs for 10 minutes.

Detection: look at per-partition timings in the Spark UI.

Mitigation:

- **Salt the join key** for join-skew (`person_id || (md5_hash(...) %
  N)`).
- **Repartition by a higher-cardinality key.**
- **Split the heavy partition** explicitly.

## GPU and SIMD

For imaging, omics, and waveform processing, GPU matters. For tabular
data, mostly not — until you get to embedding-generation or LLM
inference on millions of notes, where GPUs become the cheapest
compute per token.

[Computing / GPUs](../computing/gpus.md) covers the substrate.

## Where to next

[Testing pipelines](testing.md) — the practice that keeps performance
work from regressing correctness.
