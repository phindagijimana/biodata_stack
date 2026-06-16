# Imaging models

> Segmentation, classification, detection, registration, reconstruction.
> The engineering shape; NeuroStack carries the per-modality depth for
> neuroimaging.

## What you'll be asked to build

In a typical biomedical imaging shop:

- **Classification.** Disease vs. no disease, grade, sub-type, biomarker
  prediction.
- **Detection.** Lesion / nodule / mitosis / specific finding location.
- **Segmentation.** Pixel- or voxel-wise mask of a structure or
  pathology.
- **Registration.** Alignment of two images (atlas, longitudinal, multi-
  modal).
- **Reconstruction / enhancement.** From under-sampled / low-dose
  acquisition to high-quality image.
- **Survival / outcome prediction** from image plus tabular.

## Architectures by 2026

For 3D medical imaging:

- **nnU-Net** (Isensee et al. 2021,
  [10.1038/s41592-020-01008-z](https://doi.org/10.1038/s41592-020-01008-z))
  — the U-Net auto-configuration framework that still wins most
  segmentation challenges.
- **Swin UNETR** and 3D transformer variants for larger-context tasks.
- **MedSAM** (Ma et al. 2024,
  [10.1038/s41467-024-44824-z](https://doi.org/10.1038/s41467-024-44824-z))
  — Segment Anything fine-tuned for medical imaging.
- **TotalSegmentator** (Wasserthal et al. 2023,
  [10.1148/ryai.230024](https://doi.org/10.1148/ryai.230024)) — open-
  source 117-class CT segmentation, broad clinical adoption.

For pathology:

- **CTransPath, UNI, CONCH, Virchow** — pathology foundation models
  (cited in [Modalities / Pathology](../modalities/pathology.md)).
- Downstream task heads (subtyping, biomarker prediction, prognosis)
  fine-tune on top.

For radiology language-vision:

- **CheXpert / MIMIC-CXR-VQA / RadFM / MAIRA-2 / MedGemma**
  — multimodal models combining radiology images and reports.

## Data shape

Imaging models train on tensor data with strict spatial conventions.
Three engineering hotspots:

- **Loading.** A 4D fMRI volume is ~1 GB; a WSI tile pyramid is
  10–100 GB. Streamed loaders (`monai.data`, `slideflow`, `torch.dataset`
  with memory mapping) are required at scale.
- **Augmentation.** Spatial augmentation in 3D must preserve voxel
  spacing semantics. Flipping a brain L-R changes neuroanatomy
  interpretation; rotations introduce interpolation artefacts.
- **Coordinate handling.** Voxel space, world space, atlas space all
  carry meaning. See
  [NeuroStack / Coordinate systems](https://phindagijimana.github.io/neuro_stack/fundamentals/coordinate-systems/).

## Frameworks

| Framework | Strength |
|-----------|----------|
| [MONAI](https://monai.io/) | The standard for medical-imaging deep learning |
| [PyTorch](https://pytorch.org/) | Substrate |
| [nnU-Net](https://github.com/MIC-DKFZ/nnUNet) | Auto-configured U-Net pipelines |
| [TorchIO](https://torchio.readthedocs.io/) | I/O and transforms |
| [slideflow](https://slideflow.dev/) | WSI pipelines |
| [openseg-research](https://github.com/CSAILVision/sceneparsing) | General segmentation |

## Site / scanner generalisation

The single most under-acknowledged failure mode in clinical imaging AI:
**a model trained on one scanner doesn't generalise to another**.

- Magnetic field strength (1.5T vs 3T MRI).
- Reconstruction kernel (CT soft / standard / lung).
- Contrast agent, dose, timing.
- Vendor differences (GE / Siemens / Philips).
- Site-specific protocols.

A model with 95% accuracy at the training site can drop to 65% at a
new site without domain adaptation. Practical mitigations:

- Train on as many sites as you can.
- Augment aggressively to simulate scanner variation.
- Pre-normalise intensities (z-score, histogram matching, stain
  normalisation for pathology).
- Test prospectively at deployment sites *before* deployment.

## Reproducibility for imaging models

Every imaging model carries a non-trivial preprocessing stack — DICOM
→ NIfTI, registration, skull-stripping, intensity normalisation.

A reproducible imaging pipeline pins:

- Container image digest of the preprocessing tools.
- Atlas / template version.
- Random seeds.
- Hardware (GPU model affects float ordering, can change segmentations
  slightly).

See [BIDS](../standards/bids.md) and BIDS Apps for the conventional
substrate.

## FDA-cleared imaging AI

As of 2024, the FDA had cleared 600+ AI/ML-enabled medical-device
products
([FDA list of authorized AI/ML-enabled devices](https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-and-machine-learning-aiml-enabled-medical-devices)),
the majority in radiology. The standard pathway is 510(k); a few are
De Novo or PMA.

The post-market change-management framework (PCCP, Predetermined Change
Control Plans) lets cleared devices update models without re-submission,
within a pre-specified envelope.

## Where to go for depth

For neuroimaging:

- [NeuroStack / Fundamentals / Medical imaging](https://phindagijimana.github.io/neuro_stack/fundamentals/medical-imaging/)
- [NeuroStack / Analysis](https://phindagijimana.github.io/neuro_stack/analysis/)
- [NeuroStack / AI / ML](https://phindagijimana.github.io/neuro_stack/ai/)

For pathology:

- [Modalities / Pathology](../modalities/pathology.md)
- [Foundation models](foundation-models.md)

For radiology more broadly:

- [MONAI documentation](https://docs.monai.io/)
- [RSNA AI Resources](https://www.rsna.org/research/artificial-intelligence-resources)
- [The Medical Image Computing and Computer Assisted Intervention (MICCAI) tutorials](https://miccai.org/)

## Where to next

[Genomics models](genomics.md) — the analogous chapter for genomic data.
