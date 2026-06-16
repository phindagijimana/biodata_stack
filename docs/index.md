# BioStack

> *The open biomedical data engineering handbook.*

BioStack is a reference for people who write code that moves and shapes
biomedical data — EHR extracts, FHIR streams, genomic VCFs, imaging cohorts,
wearable telemetry, clinical-trial submissions — and who need to do that work
well enough to be trusted with real patients' records and real research
deadlines.

It is the breadth project. The depth project for neuroimaging is
[NeuroStack](https://github.com/phindagijimana/neuro_stack); where the two
overlap, BioStack treats the topic generically and links to NeuroStack's
worked example.

## Who this is for

- **First-year graduate students** in clinical informatics, computational
  biology, biostatistics, or medical engineering who have written Python and
  now have to handle real data.
- **Software engineers** moving into a healthcare team — startup, hospital,
  pharma, payor — who already know how to write production code but need to
  internalise HIPAA, FHIR, OMOP, DUAs, and the rest of the biomedical
  vocabulary.
- **PhD students** who need methods chapters with citations they can defend
  in a thesis or a paper.
- **Clinicians and bench scientists** who keep being asked "can you just pull
  this cohort" and want to understand what's actually happening under the
  hood.

The [reading paths](paths/index.md) page suggests a sequence for each.

## How the handbook is structured

```mermaid
flowchart LR
    GS[Getting started] --> F[Fundamentals]
    F --> M[Modalities]
    F --> S[Standards]
    M --> DE[Data engineering]
    S --> DE
    DE --> P[Privacy & regulatory]
    DE --> AI[AI / ML]
    P --> AI
    DE --> C[Computing & infra]
    AI --> T[Tutorials]
    DE --> T
```

- **[Getting started](getting-started/index.md)** — install the environment,
  load a Synthea FHIR bundle, build a tiny cohort, draw a figure. One
  afternoon.
- **[Fundamentals](fundamentals/index.md)** — the biomedical data landscape,
  identifiers, units, controlled terminologies, plus the Python / SQL /
  statistics / biology primers you can skip if you already have them.
- **[Modalities](modalities/index.md)** — one chapter per major data
  modality: imaging, genomics, multi-omics, EHR & claims, wearables, digital
  pathology, clinical trials.
- **[Standards & interoperability](standards/index.md)** — HL7v2, FHIR,
  OMOP-CDM, DICOM, BIDS, GA4GH, LOINC / SNOMED / RxNorm.
- **[Data engineering](data-engineering/index.md)** — the core engineering
  layer. DAGs, the five pillars (orchestration, idempotency, isolation,
  observability, configuration), case studies, then 25 advanced chapters
  (data modeling → lakehouse → Spark → streaming → MLOps overlap).
- **[Privacy, security, regulatory](privacy/index.md)** — HIPAA, GDPR,
  de-identification, Safe Harbor vs. Expert Determination, DUAs, IRB
  workflow, secure enclaves, audit logging, breach response.
- **[AI / ML](ai/index.md)** — tabular EHR models, imaging models, genomics
  models, foundation models, and the evaluation pitfalls that specifically
  bite in clinical data.
- **[Computing](computing/index.md)** — Python scientific stack, containers,
  HPC and Slurm, cloud, GPUs, trusted research environments, reproducibility.
- **[Landmark work](landmark/index.md)** — the papers, datasets, and
  pipelines you'll meet again and again.
- **[Tutorials](tutorials/index.md)** — runnable end-to-end walk-throughs.
  Capstone: raw EHR → published figure.

## How to use it

Three reading styles:

- **Linear** — top to bottom. Best if you're new to biomedical data
  engineering. Plan ~30 hours of reading + ~20 hours of doing.
- **Path-based** — pick a [reading path](paths/index.md). Each path is a
  curated chapter sequence for one background (clinician, software engineer,
  ML researcher, bench biologist).
- **Reference** — when you hit a specific problem ("how do I de-identify
  free-text notes", "what's a slowly changing dimension type 2 in OMOP"),
  use the [glossary](glossary.md) or search to land on the relevant page.

## The companion package

The repo ships a small Python package, `biodata_handbook`, with the helpers
that appear in worked examples — FHIR walking, OMOP cohort extraction,
manifest emission, tiny DAG primitives. Install with:

```bash
pip install -e ".[docs,dev]"
```

The [getting started → first pipeline](getting-started/first-pipeline.md)
chapter runs the package end-to-end against the tiny Synthea fixture in
`fixtures/`.

## Contributing

See [CONTRIBUTING.md](https://github.com/phindagijimana/biodata_stack/blob/main/CONTRIBUTING.md).
Short version: cite primary sources, prefer worked examples to prose, one
chapter per PR.

## Contact

Maintainer: **Philbert Ndagijimana**

- LinkedIn — [philbert-ndagijimana](https://www.linkedin.com/in/philbert-ndagijimana-319570188/)
- Email — [phindagiji@gmail.com](mailto:phindagiji@gmail.com)

For handbook content questions, prefer
[opening an issue](https://github.com/phindagijimana/biodata_stack/issues)
so the discussion stays public. Use email / LinkedIn for collaboration or
private inquiries.

## License

[MIT](https://github.com/phindagijimana/biodata_stack/blob/main/LICENSE).
