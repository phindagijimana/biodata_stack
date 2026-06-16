# Lakehouse internals

> The architecture that won in 2023-2025. An open table format
> (Iceberg / Delta / Hudi) over Parquet over object storage, queryable
> by Spark / Trino / Snowflake / Databricks / DuckDB.

## The problem the lakehouse solves

Pre-lakehouse you had two stacks:

- **Data warehouse** — strict schema, ACID, fast SQL. Vendor-locked,
  expensive, opaque storage.
- **Data lake** — open formats on cheap object storage. No ACID, no
  schema enforcement, no time-travel, no upserts.

The lakehouse is a thin metadata layer on top of Parquet-on-object-storage
that gives you the warehouse's ACID, schema, time travel, and upserts —
while keeping the lake's openness and cost profile.

## The big three

| Format | Origin | Engines |
|--------|--------|---------|
| **Apache Iceberg** | Netflix, 2017 | Spark, Trino, Snowflake, Flink, Athena, DuckDB |
| **Delta Lake** | Databricks, 2019 | Spark, Databricks, Trino, DuckDB, ClickHouse |
| **Apache Hudi** | Uber, 2017 | Spark, Trino, Flink, Hive |

Iceberg and Delta dominate in 2026. Hudi is strong in streaming-heavy
upsert use cases.

All three give you:

- **ACID transactions** at the table level.
- **Schema evolution** (add column, rename, drop) without rewrites.
- **Time travel** (read a table as it was at a previous snapshot).
- **Partition evolution** (change the partition spec without rewriting).
- **Hidden partitioning** (Iceberg) — partition by `event_date` derived
  from `event_time`, without users having to specify it in queries.

## How they work, in 90 seconds

```
table/
├── metadata/
│   ├── v1.metadata.json          # current pointer
│   ├── snap-<id>-1.avro          # snapshot manifest list
│   └── <manifest>.avro           # manifest of data files
└── data/
    ├── year=2024/month=01/part-001.parquet
    └── year=2024/month=02/part-002.parquet
```

The metadata layer is itself files in object storage. A reader resolves
the table by reading the metadata pointer, then the manifest list, then
the manifests, then only the data files that match the query's
partition predicates. Writes append new data files and a new metadata
snapshot in a single atomic-rename operation.

This gives you snapshot isolation: concurrent readers see a consistent
view; concurrent writers don't corrupt each other.

## Why it matters for biomedical data

Biomedical workloads with > 100 GB analytic tables benefit enormously:

- **Schema evolution under DUA changes.** A study DUA may require
  adding a `consent_version` column without rewriting years of data.
- **Time travel for audit.** "Show me the cohort gold table as it was
  on the day of the publication submission" is now `SELECT * ... AS OF
  '2024-06-15'`.
- **Upserts for FHIR refresh.** Late-arriving FHIR resources or
  retroactive corrections can be `MERGE`-ed in instead of rebuilt.
- **Open format.** A biobank can publish data once and consumers can
  read with whichever engine they have access to. Important for federated
  consortia where every site brings a different stack.

## Operational concerns

- **Small-file problem.** Streaming or per-subject writes create many
  small Parquet files. Periodic compaction (Iceberg `rewriteDataFiles`,
  Delta `OPTIMIZE`) is required.
- **Metadata growth.** Snapshot history grows unbounded; expire old
  snapshots (Iceberg `expireSnapshots`, Delta `VACUUM`).
- **Catalog.** A *catalog* points engines at tables. Hive Metastore,
  AWS Glue, Snowflake's own, [Polaris](https://polaris.apache.org/),
  [Unity Catalog](https://www.databricks.com/product/unity-catalog),
  Iceberg REST.
- **PHI.** A lakehouse table containing PHI inherits the same
  obligations as any PHI table. Time-travel snapshots also contain PHI;
  retention and deletion policies have to cover snapshots, not just
  current state.

## Time travel and the right to be forgotten

Time-travel features collide with regulatory delete obligations (HIPAA
research-data-destruction provisions, GDPR Article 17). You cannot keep
historical snapshots of a patient who has withdrawn consent and is
entitled to deletion. Iceberg's `removeOrphanFiles` plus snapshot
expiration is how you implement "hard delete after withdrawal".

## Where to next

[SQL beyond SELECT](sql.md) — the query language that runs on top.
