# CI/CD

> Continuous integration for code is well-trodden. Continuous integration
> for data pipelines has its own pitfalls because the *artefact under
> test* is partly the code and partly the data.

## What CI means for data pipelines

In a regular service-CI, CI runs the test suite against the code. Pass →
merge.

In data-CI, CI also has to verify that the pipeline produces correct
*data* from a representative input. The fixture pattern from
[Testing pipelines](testing.md) is the answer: a small, checked-in
dataset gets run end-to-end on every PR.

A minimum biomedical-DE CI pipeline:

```yaml
# .github/workflows/data-pipeline.yml
name: data-pipeline

on:
  pull_request:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.11", cache: pip }
      - run: pip install -e ".[docs,dev]"
      - run: ruff check src tests
      - run: mypy src
      - run: pytest -q
      - run: python examples/02_synthea_to_omop.py
            --input fixtures/synthea-tiny --output /tmp/out
      - run: great_expectations checkpoint run end_to_end
      - run: mkdocs build --strict
```

Total: a few minutes. Caught: most regressions that would otherwise hit
prod.

## CD — deploying a data pipeline

"Deploy" means three different things for a data pipeline:

1. **Deploy code.** Build a new container image; tag with the git SHA;
   push to the registry.
2. **Deploy schedule.** Update the orchestrator (Airflow / Dagster /
   Argo) DAG definition to use the new image tag.
3. **Run the pipeline.** The orchestrator picks up the new schedule on
   its next tick.

A naïve CI/CD that deploys all three at once on every merge can break
production at 03:00. Better:

- **Code → container → registry on every merge.**
- **Schedule update via a separate PR, or via a tag / release.**
- **Promotion to prod after running on staging successfully for a
  defined number of cycles.**

## Environments

Three environments cover almost everything:

- **dev** — your laptop. Reads / writes synthetic data only.
- **staging** — a small slice of real (de-identified) data, same shape
  as prod. Pipelines run here for a week before promotion.
- **prod** — full data, the real outputs consumers depend on.

The deny-by-default IAM that keeps a dev runner out of prod data is one
of the highest-value boundaries in biomedical engineering. See
[Privacy / Audit logging](../privacy/audit-logging.md) for what to
record at that boundary.

## Migrations and schema changes

When the schema of a silver or gold table changes, you have to think
about:

- **Backward compatibility.** Are downstream consumers reading from
  this table going to break?
- **Backfills.** Does the new schema mean re-deriving the table from
  bronze?
- **Coordination.** Who depends on this table? Have you told them?

A data contract (see [Data contracts](advanced/data-contracts.md))
makes the second and third concrete and machine-checkable.

## Blue-green for analytic tables

A safe-by-construction deploy pattern for an analytic table:

```mermaid
flowchart LR
    A[Build new version<br/>cohort_v2.parquet] --> B{Validate}
    B -->|pass| C[Swap symlink<br/>or view definition]
    B -->|fail| D[Alert; keep cohort_v1]
```

You write the new version to a parallel path, run your validation suite,
and only then swap the consumer-facing pointer. Consumers experience an
atomic swap; if validation fails, nothing changes.

Iceberg / Delta / Hudi implement this natively (table version, time
travel). For Parquet-on-S3 you do it with directory swaps or with
view-definition changes in the warehouse.

## Where to next

[HPC → cloud](hpc-to-cloud.md) — the operational pattern when your
pipeline straddles HPC and cloud.
