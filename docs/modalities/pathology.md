# Digital pathology — whole-slide imaging

> Gigapixel images of histology slides. The largest per-sample modality
> after long-read sequencing, and the one most likely to break your
> storage and viewer assumptions.

## Producers

- **Slide scanners.** Aperio (Leica), Hamamatsu Nanozoomer, 3DHistech,
  Philips IntelliSite, Roche / Ventana.
- **Pathology departments / digital-pathology programs.** Scan glass
  slides into whole-slide images (WSI).
- **Research biobanks.** Often re-scan archived slides for studies.

## Format

A whole-slide image is a multi-resolution image pyramid. The base layer
is typically 40k × 40k pixels (a 20 mm × 20 mm slide at 0.5 µm / pixel),
and the file contains progressively downsampled layers above it. Viewers
load tiles from the layer that matches the current zoom.

Vendor formats:

| Format | Vendor | Notes |
|--------|--------|-------|
| `.svs` | Aperio | TIFF-based; widely supported. |
| `.ndpi` | Hamamatsu | TIFF-based. |
| `.mrxs` | 3DHistech | TIFF + sidecar files. |
| `.scn` | Leica | Different from `.svs`. |
| `.isyntax` | Philips | Proprietary; needs vendor SDK. |
| `.tiff` (OME-TIFF) | Open | OME-XML metadata; the open exchange target. |
| `.zarr` (OME-NGFF) | Open | The future of cloud-native bioimaging. |

[OpenSlide](https://openslide.org/) is the canonical open-source library
for reading vendor formats. [bioformats](https://www.openmicroscopy.org/bio-formats/)
reads even more. [OME-NGFF](https://ngff.openmicroscopy.org/) is the
emerging cloud-native standard built on Zarr — the right target for new
infrastructure.

## Volume and access pattern

- **Single H&E slide.** 1–3 GB compressed.
- **Single IHC panel.** 2–4 GB.
- **Slide → tiles for ML.** A typical pipeline converts each WSI to
  ~10k–100k tiles (256 × 256 or 512 × 512 px); the tiles themselves
  can balloon to 5–10× the original WSI size.
- **Cohort scale.** 10k slides ≈ 30 TB raw; 1M slides is feasible at
  cloud scale (TCGA + CPTAC + commercial scans).

Access patterns:

- **Interactive viewing.** Loads ~30 tiles per pan/zoom from the closest
  pyramid layer. Latency-sensitive.
- **ML training.** Streams or pre-tiles into a training pipeline. Throughput-
  sensitive. Tiles are often pre-extracted to an object store.
- **Quality control.** Per-slide computed (focus, tissue area, stain
  saturation). One pass over the slide.

## Identifiers and joins

- **Slide barcode** — usually a 1D or 2D barcode on the glass; the WSI
  filename derives from it.
- **Accession / case number** — the pathology order; maps to one
  patient + one specimen + one slide-set.
- **Block ID** — a single paraffin block can produce many slides.
- **Specimen ID** — the tissue sample.

The chain is `patient → case → specimen → block → slide → WSI`. Lose any
link in the chain and a slide is research-orphaned.

## Common traps

- **PHI on the slide.** The slide label burned into the WSI at the
  scanner often contains patient identifiers (name, MRN, accession with
  patient context). The macro / thumbnail layer of a WSI is the first
  thing to strip during de-identification.
- **Scanner colour drift.** Stain colour varies *enormously* across
  scanners, even within a single department. Models trained on one
  scanner generalise poorly. Stain normalisation (Macenko, Reinhard,
  vahadane) is a standard preprocessing step. See
  Macenko et al. (2009),
  [10.1109/ISBI.2009.5193250](https://doi.org/10.1109/ISBI.2009.5193250).
- **Microns per pixel (MPP) variation.** "20×" and "40×" are not
  standard physical resolutions across scanners. Always normalise tile
  size in microns, not pixels.
- **Tissue detection.** A slide is mostly background. Naïve uniform
  tiling generates 80–95% empty tiles. Run an Otsu / U-Net tissue mask
  first.
- **Out-of-focus regions.** Modern scanners auto-focus per region; some
  regions still fail. A blur-detection QC pass per tile is standard.

## Public references you'll meet

- [TCGA](https://portal.gdc.cancer.gov/) — ~30k WSIs across 33 cancer
  types.
- [CPTAC](https://proteomic.datacommons.cancer.gov/pdc/) — pathology +
  proteogenomics.
- [PANDA challenge](https://www.kaggle.com/c/prostate-cancer-grade-assessment) —
  ~11k prostate biopsies, public.
- [CAMELYON16 / CAMELYON17](https://camelyon17.grand-challenge.org/) — lymph-
  node metastasis benchmarks.

## Foundation models

The last two years (2023-2025) saw a wave of pathology foundation
models trained on millions of WSIs:

- **CTransPath** (Wang et al. 2022,
  [10.1016/j.media.2022.102559](https://doi.org/10.1016/j.media.2022.102559))
- **UNI** (Chen et al. 2024,
  [10.1038/s41591-024-02857-3](https://doi.org/10.1038/s41591-024-02857-3))
- **CONCH** (Lu et al. 2024,
  [10.1038/s41591-024-02856-4](https://doi.org/10.1038/s41591-024-02856-4))
- **Virchow** (Vorontsov et al. 2024,
  [10.1038/s41591-024-03141-0](https://doi.org/10.1038/s41591-024-03141-0))

Downstream task heads (subtyping, biomarker prediction, prognosis) fine-
tune on top of these. See [AI / Foundation models](../ai/foundation-models.md).

## Where to next

[Clinical trials](trials.md) — the final per-modality chapter. Or back
to the [engineering layer](../data-engineering/foundations.md).
