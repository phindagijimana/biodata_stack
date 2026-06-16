# Major pipelines

> Canonical biomedical pipelines you'll integrate with or build on top
> of. Each entry is a brief: what it does, what to expect, the
> primary reference.

## Genomics

- **[GATK Best Practices](https://gatk.broadinstitute.org/)**. Broad
  Institute. Germline short-variant discovery, somatic variant
  discovery, joint genotyping. The de-facto reference; cited everywhere.
- **[DeepVariant](https://github.com/google/deepvariant)**. Google.
  Deep-learning germline variant caller. Stronger than GATK
  HaplotypeCaller on PacBio and ONT.
- **[nf-core](https://nf-co.re/)**. Curated, peer-reviewed Nextflow
  pipelines for genomics + transcriptomics. ~80 pipelines as of 2024.
- **[Sarek](https://nf-co.re/sarek/)** (nf-core). Somatic + germline
  short + structural variant calling.
- **[RNAseq](https://nf-co.re/rnaseq/)** (nf-core). Bulk RNA-seq from
  FASTQ to counts.
- **[Hail](https://hail.is/)**. Spark-based genome-scale analysis.
  Mandatory at the UK-Biobank / All-of-Us scale.
- **[Parabricks](https://www.nvidia.com/en-us/clara/genomics/)**.
  GPU-accelerated GATK / DeepVariant. 10× faster, paid.
- **[ColabFold](https://github.com/sokrypton/ColabFold)**. AlphaFold2 in
  Colab. Most-used protein-structure inference for the long tail of
  research.

## Neuroimaging

(Linked to NeuroStack's
[Major pipelines](https://phindagijimana.github.io/neuro_stack/landmark/pipelines/)
for the deep dive.)

- **[fMRIPrep](https://fmriprep.org/)**. Task / resting-state fMRI
  preprocessing. The current standard.
- **[sMRIPrep](https://www.nipreps.org/smriprep/)**. T1w-only
  preprocessing.
- **[QSIPrep](https://qsiprep.readthedocs.io/)**. Diffusion-weighted
  preprocessing.
- **[XCP-D](https://xcp-d.readthedocs.io/)**. Post-fMRIPrep
  noise regression and connectivity.
- **[MRIQC](https://mriqc.readthedocs.io/)**. Image quality control.
- **[FreeSurfer](https://surfer.nmr.mgh.harvard.edu/)**.
  Cortical surface reconstruction and morphometry.
- **[FSL](https://fsl.fmrib.ox.ac.uk/fsl/)**. Oxford. General
  neuroimaging analysis toolkit.
- **[AFNI](https://afni.nimh.nih.gov/)**. NIH. General neuroimaging
  toolkit.
- **[nnU-Net](https://github.com/MIC-DKFZ/nnUNet)**. Auto-configuring
  3D segmentation. Wins most challenges.
- **[TotalSegmentator](https://github.com/wasserth/TotalSegmentator)**.
  117-class CT body segmentation.

## Clinical NLP

- **[cTAKES](https://ctakes.apache.org/)**. Apache. Clinical text
  analysis on UMLS.
- **[MetaMap / MetaMapLite](https://lhncbc.nlm.nih.gov/ii/tools/MetaMap.html)**.
  NLM. UMLS-based concept extraction.
- **[scispaCy](https://allenai.github.io/scispacy/)**. AllenAI. spaCy
  models for biomedical text.
- **[medspaCy](https://github.com/medspacy/medspacy)**. Clinical-text
  extensions to spaCy.
- **[Microsoft Presidio](https://microsoft.github.io/presidio/)**. PII /
  PHI detection and de-identification.
- **[Philter](https://github.com/BCHSI/philter-ucsf)**. UCSF.
  De-identification of clinical text.

## EHR-cohort building

- **[OHDSI ATLAS](https://atlas.ohdsi.org/)**. Cohort and concept-set
  authoring for OMOP-CDM.
- **[Capr](https://github.com/OHDSI/Capr)**. R-native cohort definition
  builder.
- **[HADES](https://ohdsi.github.io/Hades/)**. OHDSI R analytics stack:
  CohortMethod, PatientLevelPrediction, CohortDiagnostics, FeatureExtraction.
- **[DataQualityDashboard](https://ohdsi.github.io/DataQualityDashboard/)**.
  ~3,000 automated DQ checks for OMOP.

## ETL frameworks for biomedicine

- **[OHDSI ETL Best Practices](https://ohdsi.github.io/CommonDataModel/etlBestPractices.html)**.
  Patterns + tooling for source-system → OMOP ETL.
- **[Pathling](https://pathling.csiro.au/)**. CSIRO. Spark-based FHIR
  analytics; FHIR → analytic-friendly views.
- **[google-cloud-healthcare-data-harmonization](https://github.com/GoogleCloudPlatform/healthcare-data-harmonization)**.
  Google's HL7v2 / FHIR / DICOM normalisation.
- **[fhir-pyrate](https://github.com/UMEssen/fhir-pyrate)**. FHIR
  search and bulk data → pandas.

## Cohort definition libraries

- **[PheKB](https://phekb.org/)**. Phenotype KnowledgeBase. Validated
  phenotype definitions.
- **[eMERGE phenotypes](https://emerge-network.org/electronic-phenotyping-resources/)**.
  Curated, externally-validated phenotypes.
- **[Phecodes](https://phewascatalog.org/phecodes)**. ICD-10/9 rollup
  groupings for PheWAS analyses.

## Pipelines for trials data

- **[admiral](https://pharmaverse.github.io/admiral/)**. R package
  ecosystem for ADaM dataset creation. Pharmaverse.
- **[metacore / metatools / xportr](https://pharmaverse.github.io/)**.
  Metadata + Define-XML + XPT export tooling.
- **[Pinnacle 21](https://www.pinnacle21.com/)**. SDTM / ADaM
  validation. The de-facto reference for CDISC conformance.

## Wearables

- **[GGIR](https://cran.r-project.org/web/packages/GGIR/index.html)**.
  R. Standard accelerometer processing pipeline. UK Biobank uses it.
- **[Cosinor](https://github.com/cran/cosinor)**. Circadian analysis.
- **[OpenSAFELY-style federated pipelines](https://www.opensafely.org/)**
  for digital-health datasets.

## How pipelines compose

A typical end-to-end biomedical-research stack composes ~5-10 of these:

```
FHIR Bulk Export
    → bronze (NDJSON)
    → silver (Parquet, via dbt)
    → OMOP-CDM (via OHDSI ETL)
    → ATLAS cohort definition
    → HADES PatientLevelPrediction
    → published model + paper
```

Or for genomics:

```
FASTQ from core
    → nf-core/sarek (alignment + variant calling)
    → joint genotyping with GATK GenomicsDB
    → Hail / Glow / PLINK2 (large-scale analysis)
    → PRS construction with PRS-CS
    → linked to OMOP cohort
    → GWAS / PheWAS
```

Senior biomedical engineering is mostly knowing how to compose these
well.

## Where to next

[Benchmarks & challenges](benchmarks.md) — the venues that evaluate
pipelines competitively.
