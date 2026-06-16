# Capstone — raw EHR to figure

> The end-to-end exercise that integrates most of the handbook. One
> weekend; one repo; one published-style figure.

## The brief

> Build a reproducible pipeline that ingests FHIR R4 bundles, lands
> them in a bronze lake, transforms them into OMOP-CDM, derives a
> cohort of incident type-2-diabetes patients, computes baseline
> features, fits a simple readmission-risk model, and emits a
> published-style figure with full reproducibility metadata.

Use Synthea bundles (a moderately-sized cohort: 1,000 patients).

## Acceptance criteria

The capstone is complete when:

- [ ] `git clone <your repo> && cd <repo> && make pipeline` runs the
      whole pipeline from raw bundles to figure on a fresh machine
      in under 30 minutes.
- [ ] A `_manifest.json` for the figure traces back to the bronze
      bundles via a complete lineage.
- [ ] The repo contains: `pyproject.toml`, `uv.lock`, `Dockerfile`,
      `Makefile`, `tests/`, `.github/workflows/ci.yml`, `README.md`,
      `docs/`.
- [ ] CI passes on every commit.
- [ ] An attrition report is emitted at every cohort filter.
- [ ] A PHI allow-list test runs at the bronze→silver boundary.
- [ ] A subgroup performance report is emitted alongside the figure.
- [ ] The README links the figure to its commit SHA and manifest hash.

## High-level shape

```mermaid
flowchart LR
    A[Synthea bundles] --> B[bronze NDJSON]
    B --> C[silver Parquet]
    C --> D[gold OMOP]
    D --> E[cohort_t2dm.parquet]
    E --> F[features.parquet]
    F --> G[model.pkl + evaluation.json]
    G --> H[figure.png + figure_manifest.json]
    M[Manifests] -.- B & C & D & E & F & G & H
    A_R[Attrition report] -.- E
    P[PHI test] -.- C
    S[Subgroup eval] -.- G
```

## Suggested repo layout

```
biodata-capstone/
├── README.md
├── pyproject.toml
├── uv.lock
├── Dockerfile
├── Makefile
├── .github/workflows/ci.yml
├── fixtures/
│   └── synthea-1k/
├── src/
│   └── capstone/
│       ├── bronze.py
│       ├── silver.py
│       ├── omop.py
│       ├── cohort.py
│       ├── features.py
│       ├── model.py
│       ├── evaluate.py
│       ├── figure.py
│       └── manifest.py
├── tests/
│   ├── test_bronze.py
│   ├── test_silver_schema.py
│   ├── test_no_phi_in_silver.py
│   ├── test_omop_referential.py
│   └── test_e2e.py
├── docs/
│   ├── dag.png
│   ├── methods.md
│   └── runbook.md
└── workflow/
    └── Snakefile     # or dagster.yaml / pipeline.dag
```

## Step-by-step

1. **Day 1 morning — scaffold.** Repo, pyproject.toml, uv lock,
   Dockerfile, Makefile, CI workflow. Get `make test` green on an
   empty fixture.
2. **Day 1 afternoon — bronze + silver.** Walk bundles, emit NDJSON,
   convert to typed Parquet. Add schema tests + PHI allow-list test.
3. **Day 2 morning — OMOP gold + cohort.** Generate `person`,
   `visit_occurrence`, `condition_occurrence`. Derive incident T2DM
   cohort with washout. Emit attrition report.
4. **Day 2 afternoon — features.** Baseline HbA1c, BMI, eGFR (or
   plausible Synthea-derivable equivalents). Encounter counts in
   look-back window.
5. **Day 2 evening — model + figure.** Train a small calibrated
   classifier for an outcome (Synthea has procedures and
   conditions you can use as proxy outcomes; pick one with reasonable
   prevalence). Plot calibration + ROC. Subgroup breakdown.
6. **Day 2 night — manifests + reproducibility.** Wire manifests
   through every step. Tag a release. Update README to reference the
   release.

## What this teaches

- The medallion architecture in practice.
- Idempotency and the manifest pattern.
- Cohort attrition as a first-class artefact.
- PHI / contract-test discipline.
- Subgroup-aware evaluation as a default.
- Reproducibility from `git clone` to figure.

## What this is not

The Synthea cohort is synthetic — no clinical conclusion is licensed
from it. The same code on real EHR data is a 2-3× scale-up of
operational complexity (PHI handling, vocabulary mapping, DUA tagging,
audit logging). The
[EHR cohort case study](../data-engineering/cohort-case-study.md)
chapter outlines what's different at production scale.

## After the capstone

Submit a PR to your own repo's README adding a "Capstone Complete"
badge linked to the figure. Open-source the repo (it's Synthea-based;
no privacy concerns).

The capstone is the artefact you bring to a portfolio review or a
senior-DE interview. Use the [interview-prep chapter](../data-engineering/advanced/interviewing.md)
to practise discussing the design decisions.

## Where to next

Re-read the [aim](../index.md) and see how far you've come. Then pick
a real research project that needs this infrastructure, and apply.
