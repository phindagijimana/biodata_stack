# Benchmarks & challenges

> Public evaluation venues that calibrate the state of the art.

## Imaging

- **[MICCAI Challenges](https://www.miccai.org/)**. The dominant venue
  for medical-imaging benchmarks. Multiple challenges per year:
  BraTS (brain tumour), LiTS (liver tumour), KiTS (kidney tumour),
  CheXpert, AutoPET, etc.
- **[BraTS](https://www.med.upenn.edu/cbica/brats2024/)**. Brain Tumour
  Segmentation. Annual MICCAI challenge since 2012; longest-running
  3D medical-imaging benchmark.
- **[Medical Decathlon](http://medicaldecathlon.com/)**. 10 segmentation
  tasks across modalities; nnU-Net's coming-out paper.
- **[fastMRI Challenge](https://fastmri.med.nyu.edu/)**. NYU. MRI
  reconstruction from under-sampled k-space.
- **[CAMELYON16 / 17](https://camelyon17.grand-challenge.org/)**.
  Lymph-node metastasis pathology.
- **[PANDA Challenge](https://www.kaggle.com/c/prostate-cancer-grade-assessment)**
  (Kaggle). Prostate biopsy grading.
- **[RSNA Challenges](https://www.rsna.org/)**. Annual RSNA-hosted
  radiology challenges (pneumonia, intracranial hemorrhage, pulmonary
  embolism).

## Genomics

- **[CASP](https://predictioncenter.org/)**. Critical Assessment of
  Structure Prediction. Biennial; AlphaFold2 won CASP14 in 2020.
- **[CAGI](http://www.genomeinterpretation.org/)**. Critical Assessment
  of Genome Interpretation. Variant-effect prediction.
- **[CAFA](https://www.biofunctionprediction.org/cafa/)**. Critical
  Assessment of Function Annotation. Protein function prediction.
- **[PrecisionFDA](https://precision.fda.gov/)**. FDA-hosted variant-
  calling challenges.
- **[Truth Challenge V2](https://github.com/Illumina/PlatinumGenomes)**.
  Illumina-hosted variant-calling truth-set.

## Single-cell

- **[scIB](https://www.nature.com/articles/s41592-021-01336-8)**.
  Single-cell integration benchmark (Luecken et al. 2022). The
  reference benchmark for integration methods.
- **[OpenProblems](https://openproblems.bio/)**. Open benchmarks for
  scRNA-seq tasks.
- **[Multimodal Single-Cell Integration](https://www.kaggle.com/competitions/open-problems-multimodal/)**
  (Kaggle).

## Clinical NLP

- **[n2c2 / i2b2 challenges](https://n2c2.dbmi.hms.harvard.edu/)**.
  Annual clinical-NLP shared tasks (concept extraction, relations,
  de-identification, temporal). The historical benchmark series.
- **[SemEval / BioCreative](https://biocreative.bioinformatics.udel.edu/)**.
  Biomedical NLP shared tasks.
- **[MedQA, MultiMedQA](https://github.com/jind11/MedQA)**. Medical
  question answering benchmarks; what Med-PaLM 2 and frontier LLMs are
  evaluated against.
- **[USMLE-style benchmarks](https://www.usmle.org/)**. Frontier-LLM
  scores reported here; *not* clinical generalisation.

## Clinical-decision-support and outcome prediction

- **[PhysioNet Challenges](https://physionet.org/about/challenge/)**.
  Annual; ICU outcome prediction, sepsis, AKI, atrial fibrillation.
- **[Sepsis Early Warning](https://physionet.org/content/challenge-2019/)**.
  PhysioNet 2019 sepsis prediction challenge.
- **[Synthea Challenge](https://synthetichealth.github.io/synthea/)**.
  Synthetic-data benchmarks.

## EHR ML

- **[MIMIC-derived benchmarks](https://github.com/MLforHealth/MIMIC-IV-Data-Pipeline)**.
  Multiple groups publish leaderboards for in-hospital mortality,
  readmission, length-of-stay on MIMIC-IV.
- **[EHRSHOT](https://ehrshot.stanford.edu/)** (Stanford). Few-shot
  prediction on de-identified EHR data.

## How to read a benchmark result

When a paper reports "we achieve state-of-the-art on Benchmark X":

- **What's the metric?** AUROC alone is not enough; calibration,
  subgroup performance, decision-curve.
- **What's the test set?** Held-out, external, prospective?
- **Sample size?** 50-patient test sets oversell.
- **Statistical comparison?** Are they "ahead" of the prior best by a
  noise margin?
- **Reproducibility?** Code public? Data public?
- **Training data contamination?** Did the benchmark leak into the
  training data (especially for frontier LLMs)?

A SOTA without all of these is a paper, not progress.

## Where benchmarks fail

Public benchmarks have classic failure modes:

- **Saturation.** Top of the leaderboard is within noise of the
  measurement; further "progress" is overfitting.
- **Distribution narrowness.** A benchmark on one site / scanner /
  population doesn't predict generalisation.
- **Label leakage.** Test labels accidentally available at training.
  Has happened with several public datasets.
- **Ageing.** A 5-year-old benchmark may reflect outdated clinical
  practice.

A new clinical-AI benchmark in 2026 typically requires:

- Multi-site test sets.
- Prospective component.
- Subgroup analyses required.
- Calibration reporting required.
- Time-stamped benchmarks (frozen test set; new test set every year).

## Where to next

That concludes the Landmark section. Next, the
[Tutorials](../tutorials/index.md) — runnable end-to-end exercises.
