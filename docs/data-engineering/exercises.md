# Exercises

> Small, concrete tasks. Each takes 30–120 minutes against your own
> repo (or against the handbook's `fixtures/synthea-tiny`). Each adds
> one production-grade property.

## 1 — Draw your DAG

Open `docs/dag.png` (or create it). Draw the DAG of your current
pipeline by hand. Save and commit. Reference it from your README.

## 2 — Write a manifest

For each output of your pipeline, emit a `_manifest.json` next to it
with:

- `pipeline` name and `version`.
- `git_sha` of the code.
- `ran_at` timestamp (UTC, ISO 8601).
- For each input: a hash and the path.
- For each output: a hash, row count, and the path.

Commit it. Re-run the pipeline; verify the manifest changes only when
inputs change.

## 3 — Make it idempotent

Wrap your pipeline's main entrypoint with a check: read the existing
output's manifest; compute the input hashes; if they match, log
`SKIPPED (manifest matches)` and exit zero. Run twice; the second run
should produce no new work.

## 4 — Add structured logs

Replace every `print` with a structured `logger.info` call. Emit
`task=<name>`, `step=<step>`, and `dt_ms=<duration>` keys at minimum.
Pipe through `jq` to verify the structure.

## 5 — Add a row-count expectation

Pick one transformation. Write an expectation: "rows out should be
between 90% and 110% of rows in". Use [Great Expectations](https://greatexpectations.io/),
[Soda Core](https://soda.io/oss), [pandera](https://pandera.readthedocs.io/),
or hand-rolled `assert`. Break the transformation deliberately;
verify the expectation fails.

## 6 — Add a PHI allow-list test

Pick the boundary in your pipeline that crosses from PHI into
de-identified. Write a test that fails if any column not in a known
allow-list reaches the de-identified output. Try smuggling
`patient_email` through; verify the test catches it.

## 7 — Add an attrition report

For your cohort pipeline, emit a small CSV / TSV with one row per
filter step:

```
step                                       n
=============================================
After incident T2DM                   12,470
After ≥365d washout                   10,206
After adult                           10,140
Final                                  6,902
```

Commit it next to the cohort. Reference it from the README.

## 8 — Test on a tiny fixture

If your repo's tests run on a copy of production data, replace them
with a checked-in fixture (Synthea, MIMIC-IV demo, ten hand-built
rows). Verify the test suite still catches the most recent bug you fixed.

## 9 — CI on every PR

If you haven't already: a `.github/workflows/ci.yml` that runs
`pytest -q` on every PR. Open a deliberately broken PR; verify CI
blocks the merge.

## 10 — Write a runbook for your most recent paging event

Open a markdown file at `docs/runbooks/<name>.md`. Write the runbook
for whatever broke most recently. Two pages maximum; the structure is
in [Reliability](reliability.md).

## 11 — Profile the slowest step

Use `cProfile` (Python), `EXPLAIN ANALYZE` (SQL), or the Spark UI to
identify the actual slowest step. Decide whether the optimisation is
worth the effort *before* you spend the effort.

## 12 — Backfill a single subject

Pick one historical subject. Re-run *just* their part of the
pipeline. Diff the output against what was already there. If the diff
isn't empty (and shouldn't be), figure out why.

## 13 — Replace a 1k-row CSV with Parquet

Pick one CSV intermediate. Replace with Parquet. Measure: file size,
read time, peak memory.

## 14 — Add a freshness SLO panel

If you have any dashboarding, add a panel showing the last-update
timestamp of your gold output. Mark a horizontal line at your SLO
threshold (e.g., 24 h).

## 15 — Write a 1500-word design review of your own pipeline

The brief is in [Portfolio roadmap, Milestone 6](portfolio-roadmap.md).
Write it. Get someone outside your team to read it. Iterate.

## Where to next

Pick your next [advanced topic](advanced/index.md). The
[data modeling](advanced/data-modeling.md), [data quality](advanced/data-quality.md),
and [data contracts](advanced/data-contracts.md) chapters are the
highest-leverage starting points for most biomedical engineers.
