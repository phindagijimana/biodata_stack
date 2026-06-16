# Getting started

> If you can already write Python and run a shell command, the first
> afternoon should take you from zero to your first cohort figure.

This section is a strict sequence — each chapter assumes the previous one
ran. Aim for ~3 hours, broken into four short sessions.

1. **[Installing your environment](install.md)** — Python ≥ 3.10, the
   handbook package, and the small public fixtures we'll use throughout.
2. **[Your first FHIR / OMOP dataset](first-dataset.md)** — load a Synthea
   FHIR bundle, look at one patient, understand resource references.
3. **[Your first pipeline](first-pipeline.md)** — Synthea FHIR → tidy
   Parquet "person + condition" tables with the handbook's DAG primitive.
4. **[Your first cohort figure](first-figure.md)** — count diabetes cases
   per age bucket and draw the resulting bar chart.

If anything in this sequence fails on a clean machine, that is a bug worth
filing an [issue](https://github.com/phindagijimana/biodata_stack/issues)
against the repo.

## Why this dataset

[Synthea](https://github.com/synthetichealth/synthea) is an open-source
synthetic-patient simulator from the MITRE Corporation. It produces
fully-fictional but clinically-plausible FHIR bundles, with no PHI and no
DUA. That makes it the right starting point: you can experiment freely on
your laptop, and the structure (FHIR R4 resources, OMOP-CDM mappings) is
identical to what you'll see in real data later.

We use a 10-patient Synthea sample throughout. Real datasets you'll graduate
to are listed in [landmark / datasets](../landmark/datasets.md) —
[MIMIC-IV](https://physionet.org/content/mimiciv/) (ICU + ED),
[eICU-CRD](https://physionet.org/content/eicu-crd/),
[MIMIC-IV-ED](https://physionet.org/content/mimic-iv-ed/), the
[UK Biobank](https://www.ukbiobank.ac.uk/), [All of Us](https://www.researchallofus.org/),
[ADNI](https://adni.loni.usc.edu/), the [N3C Enclave](https://covid.cd2h.org/N3C/),
and the [OHDSI public OMOP-CDM data](https://www.ohdsi.org/data-standardization/).
All of those require credentialing, training, and DUAs. None of that is in
your way today — Synthea isn't gated.

## What you'll have at the end

- A Python virtualenv with the handbook package installed.
- A `fixtures/synthea-tiny/` directory with the worked dataset.
- A `outputs/` directory with `person.parquet` and `condition.parquet`
  emitted by your first pipeline.
- A PNG of "diabetes prevalence by age bucket" derived from those tables.
- A working mental model of FHIR → tidy table → cohort figure.

That last one matters more than the artefacts. Everything else in the
handbook is a refinement of this loop.

## After this

Once the four steps run, jump to the [reading paths](../paths/index.md) page
and pick the sequence for your background. Or read the
[data engineering foundations](../data-engineering/foundations.md) chapter
next — it's the natural follow-on.
