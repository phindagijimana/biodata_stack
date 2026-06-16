# Performance deep-dive

> Beyond the basics — the senior moves that turn "it works" into "it
> scales".

## Where time goes — the canonical breakdown

For most analytic biomedical queries, time is spent in:

1. **Planning** — parsing, optimising. Snowflake / BigQuery: tens of
   ms. Spark: hundreds of ms.
2. **Scan** — reading data files. Dominated by storage I/O and
   decompression.
3. **Shuffle** — exchanging data between executors. Network-bound.
4. **Compute** — actual logic. CPU-bound.
5. **Materialisation** — writing results. I/O-bound.

You don't optimise without knowing which one is the bottleneck. Always
profile.

## Predicate pushdown

The single biggest win for warehouse / lakehouse work. A query like:

```sql
SELECT person_id, COUNT(*)
FROM measurement
WHERE measurement_concept_id = 3004410
  AND measurement_date >= '2024-01-01'
GROUP BY person_id
```

against an Iceberg table partitioned on `(measurement_date_month)`
with per-file statistics on `measurement_concept_id`:

- Partition pruning skips ~98% of files based on the date filter.
- File-level min/max stats skip another ~80% of remaining files based
  on the concept_id filter.
- Row groups within remaining Parquet files are scanned.

Net scan: a few MB instead of TBs.

Lessons:

- Partition on a column the query filters on. Date is the universal
  default for fact tables.
- Cluster within partitions (Iceberg's `bucket` or `sort`) on the next
  most-selective predicate.
- Don't wrap filter columns in functions; `WHERE
  YEAR(measurement_date) = 2024` defeats partition pruning.

## Join strategies

Three flavours:

- **Broadcast join.** Small side replicated to every executor. No
  shuffle on the big side. The default for tables under ~10 MB; force
  with `BROADCAST(t)` hints when you know.
- **Sort-merge join.** Both sides sorted on the key; merge linearly.
  Robust to skew.
- **Hash join.** Build a hash table on the smaller side; probe with the
  larger. Memory-bound.

For "fact join with small dimension" — the OMOP pattern of joining
`condition_occurrence` to `concept` — broadcasting the dimension is the
single biggest performance win.

## Skew

A heavy-tail key (a patient with 100k observations) creates a
straggler partition. Detection: in Spark UI, look at the per-task
duration histogram of the relevant stage; if the max is 10× the median,
you have skew.

Mitigation:

- **Salt the join key** on the skewed side: replace `K` with `K ||
  (md5_hash(...) % N)`; replicate the dimension side N times.
- **Repartition on a higher-cardinality column** before the join.
- **Adaptive Query Execution** (Spark 3+) detects skew at runtime and
  splits skewed partitions automatically. Turn it on.

## Columnar storage details

Parquet's row groups + column chunks are where the performance lives:

- Row groups should be ~128 MB to ~1 GB. Too small → metadata overhead;
  too large → less parallelism.
- Column statistics (min, max, null count) enable file skipping.
- Dictionary encoding for low-cardinality string columns
  (`code_system`, `gender`, `unit`).
- `delta_binary_packed` encoding for monotonic integers (`person_id`,
  timestamps).

Most engines tune these automatically; check that you haven't
overridden them.

## CPU-bound work

When the bottleneck is compute, not I/O:

- **Vectorisation.** Pandas → Polars → DuckDB → Spark Tungsten —
  increasingly vectorised execution.
- **Numba / Cython** for hot Python loops over numeric arrays.
- **JIT in DuckDB / Spark Photon / Velox** — modern engines compile
  query operators to native code.
- **Reduce row volume before the heavy step.** Filter, dedupe,
  aggregate as early as possible.

## I/O-bound work

- **Sequential reads** are 10–100× faster than random reads on object
  storage. Avoid per-row fetches.
- **Concurrent reads** are how you saturate object-store bandwidth.
  Most engines do this automatically; profile to confirm.
- **Local SSD scratch** for repeated reads of the same data
  (HPC: `$LOCAL_SCRATCH`; cloud: instance store).

## When to add a cache

Heuristic: if the same intermediate is computed > 3× per day, materialise
it. Materialised views in Snowflake / BigQuery, dbt `materialized:
incremental`, Iceberg dynamic tables, dedicated cache tables.

The cost: storage + stale-data risk. Stale-data risk is reduced by
making the staleness explicit (last-refreshed timestamp) and consumers
aware.

## Where to next

[Concurrency](concurrency.md) — managing multi-job and multi-tenant
contention.
