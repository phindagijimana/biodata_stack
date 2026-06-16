# Advanced data engineering

> Senior-level material. Each chapter is the depth a working engineer
> needs to be productive on the topic — not a textbook.

These chapters can be read in any order. If you're new to the senior-DE
syllabus, the order in the nav is a reasonable curriculum:

- [Data modeling](data-modeling.md) → [Lakehouse internals](lakehouse.md)
  → [SQL beyond SELECT](sql.md).
- [Distributed systems](distributed-systems.md) → [Spark](spark.md) →
  [Streaming](streaming.md).
- [dbt](dbt.md) → [Data contracts](data-contracts.md) →
  [Security & governance](security.md).
- [Infrastructure as code](iac.md) → [FinOps](finops.md) →
  [Performance deep-dive](performance.md) → [Concurrency](concurrency.md).
- [Data quality](data-quality.md) → [Catalogs & lineage](catalogs.md) →
  [Real-time analytics](real-time.md).
- [Ingestion patterns](ingestion.md) →
  [Event-driven architectures](event-driven.md) →
  [MLOps overlap](mlops.md).
- [Disaster recovery](disaster-recovery.md) →
  [Incident management](incident-management.md) →
  [Versioning everything](versioning.md).
- [Networking essentials](networking.md) → [Org-level DE](org.md) →
  [Interview prep](interviewing.md).

## What this section assumes

You've done the [foundations through portfolio chapters](../index.md).
You can read a manifest and tell what was idempotent vs. retried, and
you can read a DAG and pick the parallelism axis. You can write SQL
beyond `SELECT * FROM x WHERE y`, and you can build and run a container.
You've shipped a pipeline that someone else depended on.

If any of that is shaky, do the [foundations](../foundations.md) and the
[case study](../cohort-case-study.md) before diving in here.

## Calibration sources

These chapters are calibrated against:

- Martin Kleppmann, *Designing Data-Intensive Applications* (O'Reilly,
  2017).
- Joe Reis & Matt Housley, *Fundamentals of Data Engineering* (O'Reilly,
  2022).
- The Google SRE book and SRE workbook.
- Kimball, *The Data Warehouse Toolkit* (Wiley, 3rd ed., 2013).
- The dbt, Iceberg, Delta Lake, and Apache Flink documentation.
- The OHDSI book of OMOP and the Data Quality Dashboard.
- Plus citations within each chapter for the biomedical-specific
  material.
