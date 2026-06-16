# Concurrency

> Multiple things happening at once — multiple jobs, multiple users,
> multiple writers. Concurrency is what makes a system useful and what
> makes its bugs subtle.

## Concurrency vs. parallelism

- **Concurrency.** Multiple tasks make progress over the same time
  window. Not necessarily on the same hardware.
- **Parallelism.** Multiple tasks execute *simultaneously* on multiple
  hardware units.

A single-CPU server with 100 goroutines is concurrent but not parallel.
A 64-core Spark executor running 64 tasks is both.

## The Python GIL

CPython's Global Interpreter Lock serialises bytecode execution: only
one thread runs Python at a time. That's why most "parallel Python" is
either:

- **Multi-process** — `multiprocessing`, Dask local executors, Spark.
- **Native-extension off-GIL** — NumPy, Polars, PyTorch release the
  GIL for heavy native work; threads do help here.
- **AsyncIO** — concurrency for I/O-bound work, not CPU-bound.

PEP 703 (no-GIL Python) lands in 3.13+ as opt-in. For 2026 work,
multiprocess + Polars / Spark is the default for data-engineering Python.

## Race conditions in data pipelines

Common shapes:

- **Two writers to the same path.** Without atomic rename, the file is
  half-written.
- **Two pipelines querying-then-writing the same table.** A "select
  max, then insert" sequence is racy between query and insert.
- **Manifest-then-output writes** in the wrong order. Consumer reads
  the manifest before the output exists.

Cures:

- **Optimistic concurrency.** Write to a versioned location; commit by
  atomic rename. Iceberg, Delta, Hudi do this natively.
- **Pessimistic locking.** Acquire a lock before writing. Slower; correct
  for OLTP, often overkill for analytic.
- **Append-only.** Never update in place; write new rows with valid_to
  / tombstone fields. SCD type 2.

## Transactions and isolation levels

Read your database's isolation levels:

- **Read uncommitted.** Sees in-progress writes. Almost never what you
  want.
- **Read committed.** Sees only committed writes. The default in
  Postgres and most analytic warehouses.
- **Repeatable read / snapshot isolation.** A single query / transaction
  sees a consistent snapshot. The right level for analytic queries that
  read many tables.
- **Serializable.** Behaves as if transactions ran one at a time. The
  strictest; slowest.

For biomedical analytic workloads, snapshot isolation is the right
default. For OLTP-style operational writes (patient registration), you
want serializable.

## Idempotency and concurrent retries

A retry that re-runs the same task simultaneously with the original is
the worst kind of duplicate. Cures:

- **Idempotency keys** in any HTTP / RPC. The server dedups by key.
- **Single-writer per output path.** No two jobs target the same
  Parquet path at the same time.
- **Distributed locks** at the orchestrator level. Most orchestrators
  expose this as a "max active runs per DAG" config.

## Concurrency in shared compute

A warehouse with 50 analysts running ad-hoc queries:

- **Workload isolation.** Per-team warehouses / clusters. Snowflake's
  multi-cluster warehouse, Databricks SQL warehouse, BigQuery slot
  reservations.
- **Query queuing.** Bound the concurrent query count; new queries wait.
- **Resource governors.** Per-user memory and CPU caps.
- **Slow-query killers.** Cancel queries exceeding a wall-clock or
  byte-scanned cap.

For research warehouses, a "research analyst" warehouse separate from
the "pipeline service" warehouse is the safest pattern. A runaway
analyst query never blocks the nightly cohort build.

## Concurrency in audit logging

Multiple writers to a single audit log create ordering ambiguity. The
fix:

- Each writer emits monotonic timestamps with a writer-id.
- The audit collector sorts by `(timestamp, writer_id, monotonic_seq)`.
- For tamper-evidence, hash-chain entries within a writer; the
  consumer can detect gaps and tampering.

In biomedical settings, you do not want "we lost an audit entry due to
a race". Plan for ordering at the audit-log boundary.

## Where to next

[Data quality](data-quality.md) — the practice that catches the
half-written, race-condition, schema-drift bugs.
