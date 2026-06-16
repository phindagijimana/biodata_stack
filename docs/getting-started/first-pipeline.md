# 3. Your first pipeline

We'll walk a directory of Synthea FHIR bundles and emit two Parquet tables
shaped like the OMOP `person` and `condition_occurrence` tables. The point
isn't the specific transformation — it's to introduce four ideas that show
up in every later chapter:

- **A DAG** — three named steps with declared dependencies.
- **Idempotency** — re-running produces the same outputs.
- **A manifest** — a small JSON file that records what ran, against what
  inputs, with which code version.
- **Observability** — structured per-step log lines you could feed into a
  log aggregator.

## The DAG

```mermaid
flowchart LR
    A[walk FHIR<br/>bundles] --> B[extract<br/>person]
    A --> C[extract<br/>conditions]
    B --> D[write Parquet]
    C --> D
    D --> E[emit manifest]
```

Two independent extracts after the walk, one write step that joins them,
then a manifest at the end. The walk is one task; the two extracts can run
in parallel; the write must wait for both.

## Run it

```bash
python examples/02_synthea_to_omop.py \
    --input fixtures/synthea-tiny \
    --output outputs/synthea-tiny
```

You should see structured log lines like:

```
INFO step=walk_fhir bundles=10 dt_ms=12
INFO step=extract_person rows=10 dt_ms=8
INFO step=extract_condition rows=247 dt_ms=24
INFO step=write_parquet path=outputs/synthea-tiny/person.parquet rows=10
INFO step=write_parquet path=outputs/synthea-tiny/condition.parquet rows=247
INFO step=manifest path=outputs/synthea-tiny/_manifest.json
```

And on disk:

```
outputs/synthea-tiny/
├── _manifest.json
├── condition.parquet
└── person.parquet
```

## What's in the manifest

```json
{
  "pipeline": "synthea_to_omop",
  "version": "0.1.0",
  "git_sha": "abc1234",
  "ran_at": "2026-06-16T14:02:11Z",
  "inputs": {"fixture_sha": "..."},
  "outputs": {
    "person.parquet": {"rows": 10, "sha256": "..."},
    "condition.parquet": {"rows": 247, "sha256": "..."}
  }
}
```

That manifest is the single most useful artefact in a research pipeline.
With it, you can:

- Tell whether a downstream analysis ran on the data you think it did
  (compare SHA-256s, not file paths).
- Reproduce a result months later by checking out `git_sha` and re-running.
- Answer "is this output stale" — compare the manifest's `ran_at` and input
  hashes against the current inputs.

The [five pillars](../data-engineering/five-pillars.md) chapter expands the
manifest pattern; the [data quality](../data-engineering/advanced/data-quality.md)
and [data contracts](../data-engineering/advanced/data-contracts.md)
chapters expand the schema-validation side of it.

## Re-run it

```bash
python examples/02_synthea_to_omop.py \
    --input fixtures/synthea-tiny \
    --output outputs/synthea-tiny
```

The second run should be effectively a no-op:

```
INFO step=walk_fhir bundles=10 dt_ms=11
INFO step=extract_person SKIPPED (manifest matches)
INFO step=extract_condition SKIPPED (manifest matches)
INFO step=write_parquet SKIPPED (outputs fresh)
```

That's **idempotency**. The pipeline checks the input hashes against the
manifest, sees nothing changed, and exits without redoing the work.
Idempotency is what makes a pipeline safe to schedule, safe to resume after
a partial failure, and safe to debug interactively (you can re-run as many
times as you want).

!!! tip "Self-check"
    Delete `condition.parquet` only, then re-run. The pipeline should
    redo `extract_condition` and `write_parquet` for that one output, and
    leave `person.parquet` alone. If your scheduler can't do this, it
    isn't really a DAG engine.

## Where to next

[Your first cohort figure](first-figure.md) — read the Parquet tables and
draw "diabetes prevalence by age bucket".
