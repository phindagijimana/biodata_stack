# Aim — internal

> Not published to the website. Lives at the repo root so it's visible on
> GitHub but excluded from the MkDocs build (which only ingests `docs/`).

## What we're aiming for

**BioDataStack** (the rendered handbook; repo slug `biodata_stack`) exists to
take **someone who is brand new to biomedical data** all the way to **senior
Research engineer / Data engineer / AI engineer in biomedicine at a PhD
level**.

In practice that means a reader who works through the handbook end-to-end
should be able to:

- Walk into any biomedical research group — clinical informatics, genomics
  core, imaging lab, digital-health startup — read its methods sections
  critically, and run its pipelines.
- Stand up a production cohort pipeline on HPC, cloud, or a trusted research
  environment (TRE / secure enclave), with proper observability, testing, and
  reproducibility.
- Ingest data across modalities (HL7v2 / FHIR / OMOP-CDM, DICOM, FASTQ /
  VCF, wearable streams) into an analytic-ready store without dropping
  identifiers or breaking provenance.
- Reason about HIPAA Safe Harbor vs. Expert Determination, GDPR Article 9,
  IRB / ethics review, and DUAs well enough to be the data engineer in the
  room when those conversations happen.
- Train and honestly evaluate a clinical model — tabular EHR, imaging,
  genomics — knowing the failure modes (site leakage, label leakage,
  censoring, distribution shift).
- Defend their analysis choices in front of a PhD committee, an FDA reviewer,
  or a senior data-engineering interviewer.

We treat "beginner → PhD" as a real, measurable claim:

- **Beginner entry**: a first-year graduate student with some Python should
  be able to install the environment, walk a Synthea / FHIR dataset, and
  produce their first cohort summary in their first afternoon (`Getting
  Started`).
- **PhD-level depth**: every methods chapter cites the primary literature
  with DOIs (or spec URL for standards), derives the key concept, and shows
  the worked example. Foundations, Standards, Modalities, Privacy &
  Regulatory, and the AI/ML training-mechanics chapter are written so a PhD
  student can defend the content in a thesis chapter.
- **Engineering at scale**: the Data engineering section (Part I + 25 Part II
  chapters) is calibrated against what a senior data engineer is expected to
  know — Kleppmann, Reis & Housley, SRE book, Kimball, dbt, Iceberg / Delta,
  Flink — *plus* the biomedical-specific layer (PHI handling, DUA scope,
  audit-grade logging, FDA Software-as-a-Medical-Device implications).

## Why we don't say this on the public site

Stating the aim on the website would distract from the content itself and
risk reading as marketing. Readers should be able to *judge from the content*
whether it meets the PhD-level claim — not be told it does.

So this document lives in the repo root, visible to maintainers and
contributors via the GitHub file tree, but is not part of the MkDocs build
(`mkdocs.yml` only ingests `docs/`).

## How BioDataStack and NeuroStack divide work

- **NeuroStack** is the depth project for neuroimaging — DWI, fMRI,
  segmentation, registration, BIDS, EEG/MEG.
- **BioDataStack** is the breadth project for biomedical data engineering —
  EHR, FHIR, OMOP, genomics, omics, wearables, pathology, trials, plus the
  generic data-engineering layer that applies across all of them.

Where they overlap (DAGs, idempotency, testing, observability,
reproducibility) BioDataStack treats the topic generically and links to
NeuroStack's neuroimaging worked example. The neuroimaging modality chapter
in BioDataStack is a short pointer — the full depth lives in NeuroStack.

## How we measure ourselves against the aim

Concrete signals the aim is being met:

- Every methods page cites at least one primary paper with a DOI **or** the
  authoritative spec URL.
- Every Privacy and Standards chapter cites the relevant regulation
  (45 CFR section, GDPR article, ISO clause, FHIR resource URL).
- Getting Started → first cohort summary can be completed in under an hour
  by a true beginner.
- The Capstone tutorial walks raw EHR → published analytic-ready dataset →
  figure, end-to-end, on one screen.
- Reading Paths gives at least four named sequences for distinct backgrounds
  (clinician, software engineer, ML researcher, bench biologist).
- The Glossary has ≥ 150 cross-linked entries spanning clinical informatics,
  genomics, statistics, data engineering, and ML.
- The repo's pytest suite + ruff + `mkdocs build --strict` all pass in CI.

Failing any of these is a defect to fix, not a feature to leave alone.

## Audience priority order

When trade-offs arise, we weight in this order:

1. The brand-new researcher who needs a working mental model before they can
   ask a precise question.
2. The PhD student who needs depth and the primary literature.
3. The software / data engineer / ML engineer pivoting in from outside
   biomedicine.
4. The clinician learning the engineering side.

Anything that benefits only the senior reader at the expense of the newcomer
is the wrong trade-off. Anything that simplifies for the newcomer but loses
the citation / regulation / math depth is also wrong.

## Maintainer notes

- This file is `aim.md` at the repo root.
- It is not in `docs/` and is not in `mkdocs.yml` nav, so `mkdocs build`
  ignores it.
- GitHub will render it via its file browser.
- Update this file when the aim genuinely shifts. Don't update it just
  because the content changed; the aim should outlive any specific chapter.
