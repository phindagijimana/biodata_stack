# AI / ML

> Building models on biomedical data. The technical mechanics of ML
> are well-covered elsewhere; this section is about the parts specific
> to clinical, genomic, and imaging data — the parts that bite in
> regulated settings.

## The chapters

- **[Tabular EHR models](tabular-ehr.md)** — risk scores, sepsis
  prediction, readmission models. The most common shape of clinical
  ML.
- **[Imaging models](imaging.md)** — segmentation, classification,
  reconstruction. Links to NeuroStack for neuroimaging-specific
  depth.
- **[Genomics models](genomics.md)** — variant effect prediction, PRS,
  GWAS, single-cell.
- **[Foundation & language models](foundation-models.md)** — medical
  LLMs, pathology foundation models, clinical-note understanding.
- **[Evaluation pitfalls](evaluation.md)** — the failure modes that
  separate a defensible clinical model from a published-but-broken
  one.

## How to read

The [evaluation pitfalls](evaluation.md) chapter is the most
load-bearing of the five. Read it first if you're going to use one of
the other four. Then pick the chapter for your modality.

## What this section assumes

You can train a PyTorch / sklearn / JAX model. You know what AUROC,
calibration, and cross-validation are. You don't yet know what
"clinically defensible" adds on top.

If you're new to ML proper, the [Fast.ai courses](https://www.fast.ai/)
and Murphy's [*Probabilistic Machine Learning*](https://probml.github.io/pml-book/)
are the standard external references.
