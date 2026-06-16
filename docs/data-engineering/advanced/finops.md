# FinOps

> Treating cloud spend as a first-class engineering concern. In a
> biomedical platform, the cost line is often shared across grants, IRB
> projects, and DUAs — visibility is also a compliance concern.

## What FinOps is

[FinOps](https://www.finops.org/) is the practice of bringing financial
accountability to variable cloud cost. The three phases:

- **Inform** — know what you're spending and on what.
- **Optimise** — reduce the spend without sacrificing the workload.
- **Operate** — make cost a recurring engineering KPI.

## Cost drivers in biomedical platforms

Where the money actually goes:

- **Storage.** Bronze grows forever; lifecycle to Glacier / Coldline
  is the single biggest lever. Hot-tier object storage at $0.023/GB/mo
  × 100 TB × 12 months = $27k/year you may not need.
- **Egress.** Cross-region or cross-cloud transfer. The "small"
  $0.09/GB cost adds up; 10 TB transferred = $900.
- **Warehouse compute.** Snowflake credits, BigQuery slots, Databricks
  DBUs. Often the biggest line for analytic platforms.
- **GPUs.** ML training, foundation-model inference, pathology
  preprocessing. $0.50–$3/h per A100; uncontrolled it dominates.
- **Logs and metrics.** A naïve CloudWatch ingest of every Airflow
  task log can run into thousands per month.

## Inform — tagging and showback

Every resource gets tags:

- `project` — what grant / study.
- `env` — dev / staging / prod.
- `owner` — team email.
- `data_class` — public / internal / phi.
- `cost_center` — finance code.

Then the cloud bill is sliceable by project, by team, by data class.
Without consistent tagging, FinOps starts with "we don't know where
the money goes" and stays there.

## Optimise — the boring wins

Where most of the savings come from:

- **Lifecycle policies** on object storage. Move bronze older than
  90 days to colder tiers; delete bronze older than 7 years per DUA.
- **Right-size compute.** The default-large warehouse / instance is
  not the right size. Profile, scale down.
- **Spot / preemptible instances.** Most batch biomedical workloads
  tolerate eviction (re-run a Snakemake rule). 60-90% cheaper.
- **Reserved capacity / Committed-use discounts.** For predictable
  baseline.
- **Compression and columnar formats.** A 1 TB CSV is a 100 GB Parquet.
  Storage saved 10×; queries faster too.
- **Cache the right thing.** A 10 ms latency from the warehouse cache
  is cheaper than a 10 s scan.

## Optimise — the harder wins

- **Co-locate compute and data.** Cross-region egress is silent and
  large.
- **De-duplicate.** Multiple teams may be loading the same source
  separately. One ingestion, one bronze, N consumers.
- **Cap runaway jobs.** Warehouse query timeouts; cluster auto-stop
  policies; per-user spend caps.
- **Sample for development.** Dev / staging often don't need full
  production-volume data.

## Operate — making it a habit

- **Weekly cost review.** 30 minutes per team per week. Spike triage.
- **Monthly grant-aligned showback.** Each grant / DUA sees its line.
- **Cost SLOs.** "Our cohort gold pipeline runs under $X / month."
  Treat as a release criterion.
- **Anomaly alerts.** A daily spend that's 3× the median is a paging
  event.

## Biomedical-specific traps

- **PHI in logs.** A log line containing PHI subjects the log retention
  to PHI rules. Make log lines structured and PHI-free; the metadata
  alone gives you ops visibility.
- **Long retention by regulation.** HIPAA's 6-year audit retention is
  often where most of the "what is this $" goes. Audit logs in cold
  storage with strict access is the right shape.
- **Cross-grant chargeback complexity.** A shared platform with N
  grants needs tag-based attribution from day 1. Retroactive attribution
  is painful.

## Cost-aware design

Three habits that compound:

- **Predicate-pushdown-first queries.** A `WHERE event_date >=
  '2024-01-01'` against a date-partitioned Iceberg table reads 1% of
  what a `SELECT *` reads.
- **Don't ship raw bronze.** Compress, partition, choose the right
  format *at ingest*. Cheaper for the next 7 years.
- **Sample-or-bound.** Never run a research query unbounded against
  prod. Always cap with a row limit or a date filter.

## Where to next

[Performance deep-dive](performance.md) — the engineering side of
"cheaper because faster".
