# BioStack

> *The open biomedical data engineering handbook.*

### 🌐 Read it online → **[https://phindagijimana.github.io/biodata_stack/](https://phindagijimana.github.io/biodata_stack/)**

[![Site](https://img.shields.io/badge/site-BioStack-0f9d8f?logo=readthedocs&logoColor=white)](https://phindagijimana.github.io/biodata_stack/)
[![GitHub](https://img.shields.io/badge/github-phindagijimana%2Fbiodata__stack-181717?logo=github)](https://github.com/phindagijimana/biodata_stack)
[![LinkedIn](https://img.shields.io/badge/linkedin-Philbert%20Ndagijimana-0a66c2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/philbert-ndagijimana-319570188/)
[![Email](https://img.shields.io/badge/email-phindagiji%40gmail.com-d14836?logo=gmail&logoColor=white)](mailto:phindagiji@gmail.com)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)

---

**BioStack** is an open reference for engineering biomedical data — imaging,
genomics and multi-omics, electronic health records, claims, wearables, digital
pathology, and clinical-trial data — written for people getting started in
biomedical research, biostatistics, clinical informatics, computational
biology, and the engineering that supports them.

It is the broader sibling of [NeuroStack](https://github.com/phindagijimana/neuro_stack),
which goes deep on neuroimaging. Where the two overlap (DAGs, idempotency,
testing, observability), this handbook treats the topic generically and links
to NeuroStack for the neuroimaging worked example.

This repo is **both** a documentation site and a small Python package of
reusable utilities. The site is hosted on GitHub Pages; the package ships
helpers that appear in the worked examples (FHIR walking, OMOP cohort
extraction, BIDS / DICOM helpers re-exported from NeuroStack, manifest
emission, tiny DAG primitives).

## What's inside

- `docs/` — the handbook content, rendered with
  [MkDocs Material](https://squidfunk.github.io/mkdocs-material/).
  - **Fundamentals** — the biomedical data landscape, identifiers, units,
    common standards.
  - **Modalities** — imaging (linking to NeuroStack), genomics / multi-omics,
    EHR / claims, wearables, pathology, clinical trials.
  - **Standards & interoperability** — FHIR, OMOP-CDM, OHDSI, HL7v2, DICOM,
    BIDS, GA4GH, ISO 11073, LOINC, SNOMED, RxNorm.
  - **Data engineering** — DAGs, pipelines, idempotency, observability,
    testing, scale. Anchored in real biomedical case studies.
  - **Privacy, security, regulatory** — HIPAA, GDPR, IRB, de-identification,
    safe harbour vs. expert determination, DUAs, secure enclaves, audit.
  - **AI / ML** — tabular EHR models, imaging models (linking out), genomics
    models, evaluation pitfalls specific to clinical data.
  - **Computing** — Python scientific stack, containers, HPC, cloud, trusted
    research environments, GPU.
  - **Landmark work** — foundational papers, reference datasets, major
    pipelines you'll meet again and again.
- `src/biodata_handbook/` — the companion Python package: FHIR + OMOP helpers,
  manifest emission, tiny DAG primitives.
- `examples/` — short scripts that exercise the package on tiny fixture data.
- `tests/` — pytest suite for the package.

## Quick start

```bash
# clone and install
git clone https://github.com/phindagijimana/biodata_stack.git
cd biodata_stack
pip install -e ".[docs,dev]"

# preview the site locally
mkdocs serve

# run an example
python examples/01_walk_fhir.py fixtures/synthea-tiny
```

## Reading the handbook online

Visit the rendered site at
**[https://phindagijimana.github.io/biodata_stack/](https://phindagijimana.github.io/biodata_stack/)**
once GitHub Pages is enabled (see `.github/workflows/docs.yml`).

## Status

Early. Content is being written chapter-by-chapter. The data-engineering and
standards sections are the most complete; modalities and AI/ML are growing
over time. Contributions and corrections are welcome — open an issue or a PR.

## Contact

Maintainer: **Philbert Ndagijimana**

- 💼 LinkedIn: <https://www.linkedin.com/in/philbert-ndagijimana-319570188/>
- 📧 Email: [phindagiji@gmail.com](mailto:phindagiji@gmail.com)

For handbook content questions, prefer
[opening an issue](https://github.com/phindagijimana/biodata_stack/issues)
so the discussion stays public and others can benefit. Use email / LinkedIn
for collaboration or private inquiries.

## License

[MIT](LICENSE).
