# The five pillars

A pipeline is **production-grade** when it stands on these five pillars.
Drop any one and the pipeline becomes someone's nightmare.

```mermaid
flowchart TB
    subgraph PROD[Production pipeline]
    O[Orchestration] --- I[Idempotency]
    I --- IS[Isolation]
    IS --- OB[Observability]
    OB --- C[Configuration]
    end
```

In biomedicine, two of these (idempotency and observability) carry extra
weight because of audit and reproducibility requirements.

## 3.1 Orchestration

*Who decides what runs next?*

A bash script with `step1 && step2 && step3` is orchestration done
implicitly. It works until a step takes 4 hours and you want to resume
from the middle. A DAG engine (Snakemake, Nextflow, Dagster, Airflow,
Argo, dbt, ...) is orchestration done explicitly: declare the
dependencies, let the engine pick the order, parallelism, retries, and
backfills.

The choice is operational. For a single-author research pipeline,
Snakemake or Nextflow is the right starting point — they're file-target-
driven and play well with HPC schedulers. For an analytic warehouse
running across many tables, dbt is the right starting point — it's SQL-
native. For an operational stack with many heterogeneous tasks, Dagster
or Airflow is the right starting point.

## 3.2 Idempotency

*Running the pipeline twice with the same inputs gives the same outputs
and no side effects.*

Idempotency is the single property that makes a pipeline operationally
sane.

| You can | Because of idempotency |
|---------|------------------------|
| Resume a failed run from the middle | Yes |
| Re-run during debugging without side effects | Yes |
| Schedule it on a cron without checking it first | Yes |
| Be confident a re-run won't re-bill a patient | Yes |
| Defend "the figure in the paper came from this code on this data" | Yes |

In practice, idempotency means:

- **Deterministic outputs.** The same inputs + code SHA + config →
  byte-identical or hash-equal output. Avoid `random.seed(time.time())`,
  avoid `datetime.now()` in row content, avoid implicit ordering in
  group-by aggregations.
- **Checked outputs.** Compare an output's hash against a manifest before
  redoing work. If the inputs and code match the manifest's, skip.
- **Atomic writes.** Write to `out.parquet.tmp`, rename to
  `out.parquet`. Partial writes never become visible to consumers.

The [Getting started / first pipeline](../getting-started/first-pipeline.md)
example demonstrated this pattern with the manifest. The
[concepts in depth](concepts.md) chapter extends it to deterministic
joins and partitioning.

## 3.3 Isolation

*A pipeline run cannot accidentally read or write something it doesn't
own.*

Isolation has three layers:

- **Process** — the pipeline runs as a service account with the minimum
  IAM / file-system permissions it needs.
- **Environment** — exact versions of every tool are pinned (containers,
  conda lock files, `uv lock`, requirements with hashes).
- **Data** — pipeline writes go to a single, scoped output path; the
  pipeline never silently mutates an input.

In biomedicine, isolation is also the boundary that keeps PHI in the
zones it's authorised for. A pipeline that reads from an
"identified-PHI" zone and writes to a "de-identified research" zone
must enforce de-identification on every column it copies — and it must
fail loudly, not silently, if it sees a new column it doesn't know how
to handle. See [Data contracts](advanced/data-contracts.md).

## 3.4 Observability

*When the pipeline misbehaves, you can find out what happened without
re-running it.*

Three signals:

- **Logs** — structured per-step. Include task name, input identifiers
  (subject IDs, run IDs), counts, durations, and a correlation ID that
  ties every log line in one run together.
- **Metrics** — rolled-up counts and rates. Rows in, rows out, rows
  rejected, run duration, retry count.
- **Traces** — span-per-task, parented by the run ID. The "X-Ray" view
  of a multi-step run.

Plus the biomedical-specific signal:

- **Audit events** — *who* accessed *what* PHI *when*, *for what
  purpose*, *what was returned*. Audit logs are different from
  operational logs — they must be tamper-evident, retention is
  regulated, and access to them is itself audited. See
  [Privacy / Audit logging](../privacy/audit-logging.md).

A useful rule: every step emits a log line on enter, on exit, and on
each error. Every step records row-counts at boundaries. Then 90% of
"what went wrong" questions are answered from logs without re-running.

## 3.5 Configuration

*What's different between dev / staging / prod is data, not code.*

Anti-pattern: secrets in environment variables in `.bashrc`; a `if env
== "prod"` branch in the pipeline; "the prod version is on a different
branch".

Pattern:

- One codebase, one container image, one version artefact.
- Configuration in a single file per environment (`config.dev.toml`,
  `config.prod.toml`) or a single env var (`BIODATA_ENV=prod`).
- Secrets in a secrets manager (Vault, AWS Secrets Manager, GCP Secret
  Manager), never in the repo.
- A way to diff configs across environments at a glance.

In biomedicine, configuration also includes:

- The **vocabulary version** the pipeline is pinned to.
- The **dataset version** (especially for OMOP-CDM ETL) the pipeline
  consumes from.
- The **terminology cross-map** version (UMLS release, RxNorm release).

All of these belong in the manifest emitted by the pipeline so
downstream consumers can answer "which version was this?" months later.

## 3.6 Self-test

For each pillar, give your current pipeline a score 0–5. If any is at 0
or 1, that's where the next milestone of work goes — not "make it
faster", not "add a new feature".

## Where to next

[EHR cohort case study](cohort-case-study.md) — apply the five pillars
to a real pipeline.
