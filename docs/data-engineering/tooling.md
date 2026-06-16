# Tooling landscape

> The tools you'll meet, grouped by what they do. Opinionated, dated to
> 2026; the landscape shifts every two years.

## Orchestrators

| Tool | Strengths | Where it fits |
|------|-----------|---------------|
| **Snakemake** | File-target driven, Python rules, HPC-native | Research pipelines, genomics, neuroimaging |
| **Nextflow** | Containers per task, cloud-native, nf-core curated | Genomics at population scale; pharma R&D |
| **WDL + Cromwell** | Strict spec, broad-validated | Broad-driven genomics; Terra |
| **dbt** | SQL-native, in-warehouse, lineage built-in | Analytic warehouse transforms (silver → gold) |
| **Airflow** | Mature operator ecosystem, broad enterprise support | Operational scheduling, ETL orchestration |
| **Dagster** | Asset-centric, strong typing, modern dev UX | Modern lakehouse stacks; data-product orgs |
| **Prefect** | Pythonic, lightweight, hybrid hosted | Smaller teams; data ops |
| **Argo Workflows** | Kubernetes-native, container-first | Cloud-native ML / data on k8s |
| **Kubeflow Pipelines** | k8s-native, ML-oriented | ML pipelines on k8s |
| **Luigi** | Simple Python, mature | Legacy stacks |
| **Make** | The original DAG engine | Single-author research repos |

Pick *one* per surface (research compute vs. analytic warehouse vs.
operational). Mixing two orchestrators on the same surface is the
canonical "we have a tooling problem" smell.

## Compute substrates

| Substrate | Where biomedical data lives on it |
|-----------|-----------------------------------|
| **Slurm / SGE / LSF** | Academic HPC clusters |
| **Kubernetes** | Cloud-native infrastructure; many enterprise on-prem |
| **AWS Batch / GCP Batch / Azure Batch** | Cloud batch jobs |
| **Spark on YARN / Spark on k8s** | Population-scale analytics |
| **Databricks / EMR / Dataproc** | Managed Spark on cloud |
| **Snowflake / BigQuery / Redshift** | Serverless cloud warehouses |
| **Terra / DNAnexus / Seven Bridges** | Managed genomics platforms |

Most senior biomedical data engineers learn at least two of these (one
HPC, one cloud).

## Storage

| Storage tier | Used for |
|--------------|----------|
| **Object store (S3, GCS, Azure Blob)** | Bronze / silver lakes; imaging archive |
| **OLAP warehouse (Snowflake, BigQuery, Redshift, Databricks SQL)** | Gold / analytic |
| **OLTP (Postgres, MySQL)** | Application-side EHR; OMOP small/medium |
| **DuckDB** | Local / single-node analytic queries |
| **Iceberg / Delta / Hudi** | Open table formats over object store (the lakehouse) |
| **Parquet** | Columnar file format under all of the above |
| **HDF5 / Zarr** | Tensor / image / sparse omics |
| **Block / NFS** | HPC scratch and project space |

The lakehouse pattern — open table format (Iceberg or Delta) over Parquet
over object store, queried by Spark / Trino / Snowflake / Databricks /
DuckDB — has become the modern default for analytic biomedical data
> 100 GB. [Lakehouse internals](advanced/lakehouse.md) goes deeper.

## Transformation

| Tool | Use |
|------|-----|
| **dbt** | SQL transforms in-warehouse |
| **SQLMesh** | dbt alternative with virtual env semantics |
| **Spark (PySpark / Scala)** | Distributed transforms |
| **DuckDB** | Single-node OLAP over Parquet |
| **Polars** | Single-node Rust DataFrame, faster than pandas at scale |
| **pandas** | Single-node DataFrame, ergonomic but slow at scale |

## Streaming

| Tool | Use |
|------|-----|
| **Kafka** | The event-streaming substrate |
| **Kinesis / PubSub / EventHubs** | Cloud-native equivalents |
| **Flink** | Stateful stream processing |
| **Spark Structured Streaming** | Micro-batch on Spark |
| **Materialize** | Streaming SQL (incremental views) |
| **Mirth Connect** | The hospital-native HL7v2 router |

In a hospital, the HL7v2 interface engine *is* the streaming layer.
Modern systems are increasingly putting Kafka behind it.

## Observability

| Tool | Use |
|------|-----|
| **OpenTelemetry** | Cross-vendor instrumentation standard |
| **Prometheus + Grafana** | Metrics + dashboards |
| **Loki / Elasticsearch / OpenSearch** | Log aggregation |
| **Jaeger / Tempo** | Tracing |
| **PagerDuty / Opsgenie** | Alerting |
| **OHDSI DataQualityDashboard** | OMOP-CDM data quality |
| **Great Expectations / Soda Core** | Generic data quality |

[Reliability & operations](reliability.md) expands the operational side.

## Catalogs & lineage

| Tool | Use |
|------|-----|
| **OpenLineage** | The lineage spec |
| **Marquez** | Open-source OpenLineage collector |
| **DataHub** | Open-source catalog |
| **Atlan / Collibra / Alation** | Commercial catalogs |
| **OHDSI ATLAS** | OMOP cohort / concept-set catalog |

## Containers and packaging

| Tool | Use |
|------|-----|
| **Docker / Podman** | Container build + run |
| **Apptainer (Singularity)** | HPC-friendly containers without root |
| **conda / mamba / pixi** | Cross-language env management |
| **uv / pip-tools / poetry** | Python env / lock management |
| **BioContainers** | Auto-built containers for bio tools |
| **Quay.io / DockerHub / GHCR** | Container registries |

See [Computing / Containers](../computing/containers.md).

## Privacy / security tools

| Tool | Use |
|------|-----|
| **Microsoft Presidio** | Open-source PII / PHI detection in text |
| **Philter** | De-identification of clinical text |
| **ARX** | k-anonymity, l-diversity, t-closeness for tabular |
| **Privy / pgcrypto** | Application-layer encryption |
| **Vault / KMS** | Secrets and key management |
| **AnVIL / Terra / Seqr** | Managed-TRE-with-data platforms |

See [Privacy / index](../privacy/index.md).

## How to choose

For a new project, the senior heuristic is:

- **Storage tier first** — pick warehouse, lakehouse, or HPC filesystem
  based on the dominant query pattern and the regulated zone the data
  must live in.
- **Then transform** — dbt if storage is a warehouse, Spark or Polars if
  it's a lakehouse, Snakemake / Nextflow if it's HPC files.
- **Then orchestrator** — pick what runs the transforms.
- **Observability before launch** — never ship without logs, metrics,
  and at least one alert on freshness.

The wrong order of decisions (orchestrator first) is how teams end up
porting between three orchestrators in three years.

## Where to next

[Reliability & operations](reliability.md) — how to keep the chosen
stack running.
