# Tutorials

> Runnable end-to-end walk-throughs. Each tutorial assumes you've done
> the [Getting started](../getting-started/index.md) sequence.

## The tutorials

- [MIMIC-IV cohort extraction](mimic-cohort.md) — extract an ICU
  cohort and a baseline mortality model.
- [Synthea FHIR → OMOP pipeline](synthea-pipeline.md) — full ETL
  from FHIR bundles to OMOP-CDM tables in DuckDB.
- [GWAS in miniature](gwas-mini.md) — a small genome-wide association
  exercise on 1000 Genomes.
- [Wearable feature engineering](wearable-features.md) — accelerometer
  → activity features → a small ML model.
- [Capstone — raw EHR to figure](capstone.md) — the end-to-end
  capstone integrating most of the handbook.

## Access requirements

| Tutorial | Dataset | Access |
|----------|---------|--------|
| Synthea pipeline | Synthea 10-patient bundle | Bundled in repo |
| MIMIC cohort | MIMIC-IV demo (100 patients) | PhysioNet credentialing; demo is public |
| GWAS mini | 1000 Genomes Phase 3, chr22 only | Public |
| Wearable features | UK Biobank sample (or a Fitbit Web API demo) | Limited (UKB requires application) |
| Capstone | Synthea + MIMIC-IV demo | Mostly public |

For tutorials requiring credentialed datasets, each chapter documents
the application process and DUA. Plan ahead — credentialing can take
weeks.

## How long each takes

| Tutorial | Estimated time |
|----------|----------------|
| Synthea pipeline | 1-2 hours |
| MIMIC cohort | 2-4 hours |
| GWAS mini | 2-3 hours |
| Wearable features | 2-3 hours |
| Capstone | One weekend |

## What you build

A reader who completes all five has a portfolio of:

- A working FHIR-to-OMOP ETL.
- An MIMIC ICU cohort analysis with a baseline mortality model.
- A reproducible mini-GWAS.
- A wearable feature pipeline.
- A capstone artefact: raw EHR → cleaned cohort → published-style
  figure with a reproducibility README.

That's most of the [Portfolio roadmap](../data-engineering/portfolio-roadmap.md)
milestones, realised.
