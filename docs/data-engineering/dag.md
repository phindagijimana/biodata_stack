# The DAG mental model

A **DAG — Directed Acyclic Graph** — is the fundamental abstraction of
every modern workflow tool. Internalising it is the single highest-
leverage move you can make.

## 2.1 Definitions

- **Graph** — a set of nodes connected by edges.
- **Directed** — each edge has an arrow (`A → B` is *not* the same as
  `B → A`).
- **Acyclic** — no path that starts at a node returns to it. Cycles
  would mean a task depends on itself, directly or transitively.

## 2.2 A cohort pipeline as a DAG

```text
                                          ┌─► extract person  ───┐
FHIR Bulk export ──► land bronze NDJSON ──┤                      ├─► join + write cohort.parquet
                                          ├─► extract condition ─┤
                                          ├─► extract drug ──────┤
                                          └─► extract observation┘
                                                                  │
                                                                  └─► emit manifest + DQ report
```

Each box is a task; each arrow declares "this task needs the previous
task's output". The graph tells a scheduler four things for free:

- **Order** — the join cannot start until all four extracts finish.
- **Parallelism** — the four extracts are independent of each other and
  can run concurrently. Likewise, ten different cohorts based off the
  same bronze export are entirely independent — they're separate DAG
  instances.
- **What's safe to skip** — if `cohort.parquet` exists and is newer than
  its inputs (and the code SHA hasn't changed), do nothing.
- **Blast radius** — re-running the extract for `drug_exposure`
  invalidates only that one extract and the downstream join; the other
  three extracts are unaffected.

## 2.3 Why DAGs win

Before DAG-thinking, people wrote sequential bash or Python scripts
("step 1 then step 2 then step 3"). Sequential scripts conflate *what
depends on what* with *when to run it*. DAGs separate these concerns:
you declare the dependencies, the scheduler figures out the schedule.

Once a scheduler owns the schedule it can:

- Re-run only failed branches.
- Parallelise independent branches.
- Visualise the workflow (handy for explaining to a compliance review).
- Optimise placement (run vocabulary lookups on cheap CPUs, run NLP on
  GPUs, run nothing twice).

Every workflow framework you'll encounter — **Snakemake, Nextflow,
Airflow, Dagster, Prefect, Argo, Kubeflow, Luigi, WDL/Cromwell, Make,
Bazel, dbt** — is a DAG engine under the hood.
**Master the abstraction once and the tools become syntax differences.**

## 2.4 DAG flavours you'll meet

| Flavour | Granularity | Where you'll meet it |
|---------|-------------|----------------------|
| Per-file Snakemake / Make | File targets | Bench / single-pipeline work |
| Per-sample Nextflow / WDL | Container task per sample | Genomics, neuro-imaging cohorts |
| Per-table dbt | SQL model per table | Analytic warehouse transformations |
| Per-asset Dagster | Asset (= file or table) | Modern lakehouse stacks |
| Per-step Airflow | Operator per task | Operational scheduling |
| Per-job Argo / Kubeflow | Kubernetes Job per step | Cloud-native ML / data |

The same conceptual DAG can be expressed in any of them. The choice is
operational: ergonomics for the writer, telemetry for the operator, cost
on the cluster.

## 2.5 The "draw the DAG" exercise

!!! tip "Exercise"
    Draw the DAG of your own pipeline by hand on paper, including any
    subtle dependencies (e.g., a vocabulary version pinned by an external
    metadata file, a manual review step that approves a cohort before the
    join). Save it as `docs/dag.png` — every future explanation will
    start from this drawing, every compliance review will accept it as
    documentation, and every new teammate will read it on day one.

The hand-drawn DAG is the single highest-ROI artefact in a research data
engineering project. A diagram on the wiki is worth ten lines of prose.

## Where to next

[The five pillars](five-pillars.md) — the structural properties that
distinguish a working script from production infrastructure.
