# Modalities

> Per-modality chapters. Each chapter answers the same five questions so
> they're easy to compare.

For every modality the chapter covers:

- **Producer.** Where the data comes from. Scanner? EHR module? Sequencer?
  Wearable SDK?
- **Format.** The on-disk representation and the spec that defines it.
- **Volume and access pattern.** How big, how often, what compute pattern
  reads it.
- **Identifiers and joins.** How a record links back to a patient and to
  other modalities.
- **Common traps.** The two or three bugs that catch newcomers within
  the first week.

## The chapters

- **[Imaging — DICOM, NIfTI, BIDS](imaging.md)** — radiology and
  research imaging. Links out to NeuroStack for neuroimaging depth.
- **[Genomics — FASTQ → VCF](genomics.md)** — short-read sequencing from
  raw reads to variant calls.
- **[Multi-omics & single-cell](omics.md)** — bulk and single-cell
  RNA-seq, proteomics, metabolomics, integrated multi-modal datasets.
- **[EHR & claims](ehr.md)** — structured clinical data, free text, and
  the encounter-vs-claim distinction.
- **[Wearables & digital health](wearables.md)** — consumer and
  research-grade wearables, raw vs. derived metrics, the ISO 11073
  family.
- **[Digital pathology — WSI](pathology.md)** — whole-slide images, tile
  pyramids, OME-NGFF.
- **[Clinical trials — CDISC](trials.md)** — CDASH, SDTM, ADaM, the
  CDISC pipeline and submission targets.

## Pick the modality your project actually needs

If your background is "image is image", the genomics chapter will surprise
you with how much it operates like an EHR table after the bioinformatics
pipeline is done — at that point it's just genotype matrices joined to
covariates. If your background is "data is rows", the imaging chapter will
surprise you with how much of the work is just file-system and storage
choices.

## Where to next

Read the chapter(s) closest to your project; skim the others for
vocabulary. Then move to [Standards](../standards/index.md) for the
exchange specifications that tie them all together.
