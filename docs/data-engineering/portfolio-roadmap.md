# Portfolio roadmap

> A six-milestone path from "I can write a script" to "I look senior on
> paper". Each milestone is a discrete deliverable; each adds the next
> property that distinguishes production work from a take-home exercise.

## Milestone 1 — A working pipeline

**Goal.** One `make pipeline` command turns a fixture dataset into the
gold output.

Deliverables:

- A clean repo with `pyproject.toml`, a `README.md`, a `Makefile`.
- A `fixtures/` directory with checked-in synthetic data (Synthea is
  fine).
- A `pipeline/` directory (or `src/<your_pkg>/`) with the code.
- A 5-line README explaining the goal.

Anti-pattern: a notebook with hand-typed paths. Notebooks are great for
exploration; they are not pipelines.

## Milestone 2 — Five-pillar pipeline

**Goal.** Same pipeline, now scoring 4+ on every one of the
[five pillars](five-pillars.md) for an imagined reviewer.

Deliverables on top of Milestone 1:

- A DAG (Snakemake, Nextflow, Dagster, Airflow, dbt — pick one).
- Idempotency: re-running is a no-op when nothing changed; a
  `_manifest.json` per output.
- Isolation: the pipeline runs in a container; the env is pinned in a
  lock file.
- Observability: structured logs per step; row counts at boundaries.
- Configuration: `config.toml`; secrets *not* in the repo.

## Milestone 3 — Tests + CI

**Goal.** Every commit triggers tests on the fixture; broken commits
don't merge.

Deliverables:

- `pytest -q` runs unit + integration tests against the fixture in
  under 30 s.
- A `.github/workflows/ci.yml` that runs the test suite, lints, and
  builds the pipeline end-to-end on the fixture.
- A handful of [Great Expectations](https://greatexpectations.io/)
  checkpoints (or dbt tests) on the outputs.
- A `CONTRIBUTING.md` describing the dev loop.

## Milestone 4 — Data quality + contracts

**Goal.** A schema and semantic contract on every layer boundary, with
machine-checked enforcement.

Deliverables:

- A [data contract](advanced/data-contracts.md) file (YAML or JSON
  Schema) for every gold table.
- PHI-allow-list test on every layer boundary that crosses a regulated
  zone.
- An attrition report emitted at every WHERE clause.
- An OHDSI DataQualityDashboard run (if the gold layer is OMOP).

## Milestone 5 — Reliability + ops

**Goal.** This pipeline could run nightly without you.

Deliverables:

- A runbook per known failure mode.
- A staleness SLO and a Grafana / Datadog dashboard for it.
- An alert that fires on staleness breach (Slack is enough at
  portfolio scale).
- Documented retry and backfill procedures.
- A disaster-recovery one-pager (where bronze lives, how silver/gold
  is regenerated, RPO / RTO targets).

## Milestone 6 — Senior story

**Goal.** Document the design decisions, the trade-offs, and what you'd
do differently. This is the artefact a hiring manager actually reads.

Deliverables:

- A 1500-word write-up answering:
  - Why this orchestrator, not another?
  - Why this storage, not another?
  - Why this partition key?
  - Where is PHI handled and audited?
  - What's the cost model at 10× current scale?
  - What would change if you re-architected today?
- A diagram of the system (the hand-drawn DAG, scanned, is fine).
- A short demo screencast (5 min): trigger a re-run, show the manifest
  diff, show the dashboard.

## Why these six, in this order

Each milestone adds *one* new property and *zero* new complexity. A
milestone-2 portfolio piece is recognisable as production; a milestone-4
portfolio piece is recognisable as compliance-aware; a milestone-6
portfolio piece tells a hiring manager you can think about systems.

A team that ships M1 through M6 on one project, in order, has done
something close to the work of a senior research data engineer.

## What this is not

This is not a path to "look impressive at a coding interview". It's a
path to "look senior at a portfolio review and a system-design
interview". For pure-coding-interview prep, see
[Interview prep](advanced/interviewing.md).

## Where to next

[Exercises](exercises.md) — small, concrete tasks against your own repo
to fill in any of these milestones.
