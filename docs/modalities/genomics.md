# Genomics — FASTQ → VCF

> The pipeline shape from raw sequencer reads to called variants. Knowing
> this shape is the difference between "I download VCFs" and "I can be
> the data engineer on a genomics study".

## Producers

- **Short-read sequencers.** Illumina NovaSeq, NextSeq, MiSeq. Output
  FASTQ. The dominant production technology.
- **Long-read sequencers.** PacBio Sequel, Oxford Nanopore (ONT). Output
  FASTQ or vendor-specific raw (PacBio BAM, ONT POD5).
- **Sequencing cores.** Operate the sequencers, deliver FASTQ, often
  align to BAM, sometimes call to VCF.
- **Cloud platforms.** Terra, DNAnexus, Cromwell-on-GCP, AnVIL,
  Seven Bridges. Run the long-running compute that turns FASTQ into VCF.

## The canonical pipeline

```mermaid
flowchart LR
    A[FASTQ] --> B[QC + trim<br/>fastp / Trimmomatic]
    B --> C[Align<br/>BWA-MEM / minimap2]
    C --> D[BAM / CRAM]
    D --> E[Variant call<br/>DeepVariant / GATK HaplotypeCaller]
    E --> F[VCF]
    F --> G[Joint genotyping<br/>GATK GenomicsDB / GLnexus]
    G --> H[Annotate<br/>VEP / SnpEff]
    H --> I[Tertiary analysis]
```

The
[GATK Best Practices](https://gatk.broadinstitute.org/hc/en-us/sections/360007226651-Best-Practices-Workflows)
are the de-facto reference for short-read germline + somatic pipelines.
[DeepVariant](https://github.com/google/deepvariant) (Poplin et al. 2018,
[10.1038/nbt.4235](https://doi.org/10.1038/nbt.4235)) is the strongest
single-sample germline caller for many workloads.

## Formats

| Format | Stage | Spec |
|--------|-------|------|
| **FASTQ** | Raw reads + per-base quality | Cock et al. 2010, [10.1093/nar/gkp1137](https://doi.org/10.1093/nar/gkp1137) |
| **SAM / BAM / CRAM** | Aligned reads | [SAM/BAM/CRAM specifications](https://samtools.github.io/hts-specs/) |
| **VCF / BCF** | Variant calls | [VCFv4.x](https://samtools.github.io/hts-specs/) |
| **GFF / GTF** | Gene-model annotations | [Sequence Ontology specs](https://github.com/The-Sequence-Ontology/Specifications) |
| **BED** | Region intervals | UCSC |
| **HDF5 / Zarr** | Genotype matrices at population scale | community |

CRAM is the modern compressed alternative to BAM (50% smaller, lossless if
the reference is available). At population scale you'll use CRAM, not BAM.

## Volume and access pattern

- **Whole-genome short-read (WGS), 30× coverage.** ~100 GB FASTQ →
  ~80 GB BAM / ~30 GB CRAM → ~1 GB VCF.
- **Whole-exome (WES).** ~10 GB FASTQ → ~10 GB BAM → ~200 MB VCF.
- **Targeted panel.** Megabytes.

A single-sample germline pipeline takes 2–12 CPU-hours on a 32-core
node. At 100k samples, joint genotyping and per-sample storage become the
dominant cost. This is the regime where Hail, Spark on Glow, Genomics
England's deCODE pipeline, and AnVIL exist.

## Identifiers and joins

- **`SM` (sample) tag** in BAM `@RG` header — the sample name from the
  sequencing core.
- **`PU` (platform unit)** — flowcell + lane.
- **`LB` (library)** — library identifier.
- The **biobank-side ID** (UK Biobank participant ID, dbGaP
  `study_subject_id`) joins back to the cohort phenotypes.

Genomic data is widely treated as inherently identifying. Even Safe
Harbor de-identification under HIPAA does not make germline genome
sequence de-identified for the purposes of the
[NIH Genomic Data Sharing Policy](https://sharing.nih.gov/genomic-data-sharing-policy)
— it has to go through controlled-access channels (dbGaP, AnVIL).

## Common traps

- **Reference build mismatch.** GRCh37 and GRCh38 coordinates are *not*
  interchangeable. `chr1:55505647` in GRCh37 is not `chr1:55505647` in
  GRCh38. Liftover with `picard LiftoverVcf` is lossy; always carry the
  build with the data. See
  [Heng Li's note on coordinate systems](http://genome.sph.umich.edu/wiki/UCSC_Genome_Browser_Coordinate_Conventions).
- **0-based vs. 1-based coordinates.** BED is 0-based half-open
  (`[start, end)`); VCF and GFF are 1-based closed (`[start, end]`).
  Off-by-one errors are silent and easy.
- **Multi-allelic sites.** A single VCF row can have multiple ALT alleles.
  Many tools assume biallelic; normalise with `bcftools norm -m -`
  before analysis.
- **Strand and reference allele.** A SNV at the same position can be
  represented on either strand; tools differ.
- **Sample swaps.** The single most common bug in sequencing pipelines.
  Always run an identity-by-state check (e.g., `Picard CrosscheckFingerprints`,
  `somalier relate`) on every cohort before publishing.

## Workflow tooling

The genomics community standardised on workflow languages early.

- **Nextflow** (`nf-core` curated pipelines) — [nextflow.io](https://www.nextflow.io/).
- **Snakemake** — [snakemake.readthedocs.io](https://snakemake.readthedocs.io/).
- **WDL + Cromwell** — Broad's standard.
- **CWL** (Common Workflow Language) — open-standard alternative.

The data-engineering section treats these as concrete instances of the
DAG mental model.

## Where to next

[Multi-omics & single-cell](omics.md) — the modalities downstream of, and
adjacent to, genomic sequencing.
