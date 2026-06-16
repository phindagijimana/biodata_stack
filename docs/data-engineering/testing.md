# Testing pipelines

> Code tests catch code bugs. Data tests catch data bugs. Biomedical
> pipelines need both — and a third category, *contract* tests, that
> live between them.

## The testing pyramid

```mermaid
flowchart TB
    A[Unit] --> B[Integration] --> C[Contract] --> D[End-to-end]
```

- **Unit.** A pure function on small synthetic input → expected output.
  Fast, hermetic.
- **Integration.** A step or stage executed against a fixture sub-tree
  of bronze data. Slower; still hermetic.
- **Contract.** Schema and semantic checks at layer boundaries. Catches
  upstream / downstream changes.
- **End-to-end.** Run the whole pipeline on a tiny dataset and verify
  the gold output.

The pyramid shape — many unit tests, fewer integration tests, a handful
of end-to-end tests — comes from
[Cohn (2009)](https://www.mountaingoatsoftware.com/blog/the-forgotten-layer-of-the-test-automation-pyramid).
It still applies to data work.

## Fixture subjects

A *fixture* in biomedical testing is a tiny, hand-built representative
dataset. Ten patients from Synthea. One MIMIC-IV demo bundle. One TCGA
case. A 1-tile WSI.

A fixture is checked into git (or git-LFS, or DataLad). The pipeline's
test suite runs end-to-end on it in CI in under 60 seconds.

Two properties matter:

- **Diverse enough to exercise edge cases.** One patient with no
  conditions; one with thousands. One patient with a reduced-precision
  birthDate. One Observation with a missing `valueQuantity.unit`.
- **Small enough to run in CI.** No imaging file over a few MB. No more
  than a few hundred conditions total.

The handbook ships a `fixtures/synthea-tiny/` for exactly this purpose.

## DE-specific test types

In addition to the generic unit / integration / e2e, biomedical
pipelines benefit from these:

### 1. Schema tests

The columns exist, have the right type, and (where applicable) draw from
the expected vocabulary. dbt's
[generic tests](https://docs.getdbt.com/docs/build/data-tests) and
[Great Expectations](https://greatexpectations.io/) both express these
ergonomically.

### 2. Row-count and distribution tests

> "After silver, condition row count should be 95-105% of bronze
> condition row count."
> "Hemoglobin A1c values should be in [3.0, 20.0] with median in
> [5.0, 9.0]."

These catch silent bugs (a JOIN that fan-outs, a unit-conversion that
drops a decimal) that schema tests miss.

### 3. Referential integrity tests

> "Every `condition_occurrence.person_id` exists in `person`."
> "Every `MedicationRequest.subject.reference` resolves to a Patient."

OMOP DataQualityDashboard implements ~3,000 of these for OMOP-CDM. dbt
has `relationships` tests. Great Expectations expresses them as
`expect_column_values_to_be_in_set`.

### 4. Vocabulary tests

> "Every `condition_concept_id` is non-zero (i.e., the source code
> mapped to something)."
> "Every `condition_concept_id` is a descendant of *condition or
> finding*, not a *procedure* or *drug*."

The "concept_id = 0" rate is the single most diagnostic data-quality
metric for an OMOP ETL.

### 5. PHI / contract tests

> "No `Patient.name`, `Patient.identifier`, `Patient.address`, phone,
> or email field reaches the silver layer."

A simple regex / column-allow-list test at the layer boundary catches
the highest-blast-radius bug a biomedical pipeline can ship: a PHI
leak into a de-identified zone.

### 6. Determinism tests

Run the pipeline twice; assert outputs are byte-equal (or
content-hash-equal after a deterministic sort). Catches the silent
non-determinism failures listed in
[Concepts in depth](concepts.md).

### 7. Backfill tests

Re-run a specific historical window; assert the result matches the
already-stored value. Catches a regression that quietly changes a
historical row.

## Where to put the tests

- **Code-side unit tests** — `tests/` in the same repo as the
  pipeline. `pytest`.
- **Data-side expectations** — Great Expectations / Soda Core
  expectations as YAML or Python in the same repo.
- **dbt model tests** — alongside the model in `models/` / `tests/`.
- **End-to-end fixture run** — a CI job (`make test-e2e`) that runs
  the whole pipeline against `fixtures/`.

Don't keep expectations in a SaaS-only UI. They are code; they belong
in git, reviewed by PR.

## In CI

A minimal biomedical-DE CI job runs, in order:

1. `ruff check` (style).
2. `mypy` (type check).
3. `pytest -q` (unit + integration).
4. `dbt parse && dbt build --select fixtures` (the gold sub-DAG against
   the fixture data).
5. Great Expectations checkpoint against the fixture's outputs.
6. `mkdocs build --strict` (docs).

If any step fails, the PR doesn't merge. See [CI/CD](cicd.md).

## Where to next

[CI/CD](cicd.md) — the surrounding pipeline that runs the tests.
