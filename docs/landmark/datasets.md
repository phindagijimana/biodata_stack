# Reference datasets

> The public biomedical datasets your project will probably touch.
> Each entry: what it is, scale, access pathway, primary citation.

## Clinical / EHR

- **[MIMIC-IV](https://physionet.org/content/mimiciv/)**. ICU + ED
  data from BIDMC, Boston. ~300k stays, ~30k patients in MIMIC-IV ICU.
  PhysioNet credentialing + DUA required.
  Johnson et al. 2023,
  [10.1038/s41597-023-02136-9](https://doi.org/10.1038/s41597-023-02136-9).
- **[MIMIC-IV-ED](https://physionet.org/content/mimic-iv-ed/)**. ED
  data. ~440k visits.
- **[MIMIC-CXR](https://physionet.org/content/mimic-cxr/)**. Chest
  X-ray + reports. ~377k images.
- **[eICU-CRD](https://physionet.org/content/eicu-crd/)**. Multi-
  centre US ICU data. ~200k stays.
- **[N3C](https://covid.cd2h.org/N3C/)** Enclave. NCATS-coordinated
  COVID-era national cohort. OMOP-CDM. Application + DUA.
- **[All of Us](https://www.researchallofus.org/)**. NIH precision-
  medicine cohort. Researcher Workbench access. ~1M participants
  (growing).
- **[UK Biobank](https://www.ukbiobank.ac.uk/)**. UK population
  cohort. ~500k participants with genomics + imaging + phenotypes.
  Application required.
- **[Synthea](https://github.com/synthetichealth/synthea)**. Synthetic
  patient generator. No DUA. Used throughout this handbook.

## Imaging

- **[ADNI](https://adni.loni.usc.edu/)**. Alzheimer's Disease
  Neuroimaging Initiative. Longitudinal MRI + PET + clinical + genetic.
  Application + DUA.
- **[OASIS-3](https://www.oasis-brains.org/)**. Open Access Series of
  Imaging Studies. Aging + Alzheimer's.
- **[ABCD](https://abcdstudy.org/)**. Adolescent Brain Cognitive
  Development. Longitudinal, ~12k participants. Application.
- **[HCP](https://www.humanconnectome.org/)**. Human Connectome
  Project. Multi-modal MRI.
- **[fastMRI](https://fastmri.med.nyu.edu/)**. NYU MRI reconstruction.
  ~1500 brain + knee studies. Application.
- **[TCIA](https://www.cancerimagingarchive.net/)**. The Cancer Imaging
  Archive. Many cancer types, many modalities.
- **[CheXpert](https://stanfordmlgroup.github.io/competitions/chexpert/)**.
  Stanford. ~224k chest X-rays + labels.
- **[NIH ChestX-ray14](https://nihcc.app.box.com/v/ChestXray-NIHCC)**.
  ~112k chest X-rays + weak labels.
- **[PadChest](https://bimcv.cipf.es/bimcv-projects/padchest/)**.
  Spanish chest X-ray dataset. ~160k images.

## Pathology

- **[TCGA](https://portal.gdc.cancer.gov/)** WSIs and molecular data
  across 33 cancer types.
- **[CPTAC](https://proteomic.datacommons.cancer.gov/pdc/)**. Pathology
  + proteomics.
- **[CAMELYON16 / 17](https://camelyon17.grand-challenge.org/)**. Lymph-
  node metastasis benchmarks.
- **[PANDA](https://www.kaggle.com/c/prostate-cancer-grade-assessment)**.
  Prostate biopsy Gleason grading. Kaggle.
- **[TissueNet](https://www.deepcell.org/)**. Multiplexed tissue
  imaging.

## Genomics

- **[1000 Genomes](https://www.internationalgenome.org/)**. ~2500
  individuals; population-scale reference.
- **[gnomAD](https://gnomad.broadinstitute.org/)**. Aggregated
  population allele frequencies.
- **[ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/)**. Curated
  variant clinical interpretations.
- **[dbSNP](https://www.ncbi.nlm.nih.gov/snp/)**. Public SNP database.
- **[GTEx](https://gtexportal.org/)**. Bulk RNA-seq across ~50 human
  tissues.
- **[TOPMed](https://topmed.nhlbi.nih.gov/)**. NHLBI deep-WGS programme.
- **[dbGaP](https://www.ncbi.nlm.nih.gov/gap/)**. NIH controlled-access
  data archive.
- **[AnVIL](https://anvilproject.org/)**. NHGRI cloud platform; hosts
  many controlled datasets.

## Single-cell

- **[Human Cell Atlas](https://www.humancellatlas.org/)**. Reference
  atlas of human cells.
- **[Tabula Sapiens](https://tabula-sapiens-portal.ds.czbiohub.org/)**.
  ~500k cells across 24 tissues.
- **[CELLxGENE](https://cellxgene.cziscience.com/)**. Public scRNA-seq
  browser; downloads.
- **[Allen Brain Map](https://portal.brain-map.org/)**. Brain atlases.

## EEG / MEG / wearables

- **[OpenNeuro](https://openneuro.org/)**. Open BIDS-formatted brain
  imaging datasets.
- **[PhysioNet](https://physionet.org/)**. Physiologic-signal hosting
  (ECG, EEG, sleep). MIMIC also hosted here.
- **[Sleep-EDF](https://physionet.org/content/sleep-edfx/)**. Sleep
  staging benchmark.
- **[TUH EEG Corpus](https://isip.piconepress.com/projects/tuh_eeg/)**.
  Temple University clinical EEG.
- **[UK Biobank accelerometer](https://www.ukbiobank.ac.uk/)**. ~100k
  participants with 7-day wrist accelerometry.

## Notes / NLP

- **[i2b2 NLP shared task corpora](https://www.i2b2.org/NLP/DataSets/)**.
  Discharge summaries with annotation.
- **[MIMIC-III/IV notes](https://physionet.org/content/mimiciv-note/)**.
  De-identified clinical notes.
- **[n2c2 challenges](https://n2c2.dbmi.hms.harvard.edu/)**. Successor
  to i2b2.

## Trials

- **[ClinicalTrials.gov](https://clinicaltrials.gov/)**. Trial
  registry; structured + free-text.
- **[YODA Project](https://yoda.yale.edu/)**. Trial data sharing
  platform.
- **[Project Data Sphere](https://www.projectdatasphere.org/)**.
  Oncology trial data.

## How to evaluate a dataset before committing

Before depending on a public dataset:

- Is the access pathway compatible with my timeline?
- What's the DUA scope?
- Is the dataset frozen, or updated periodically?
- What's the citation requirement?
- What's the licence on derivatives?
- Has the dataset been deprecated / superseded? (Many ML benchmarks
  have rotated as concerns about labelling / consent emerged.)

## Where to next

[Major pipelines](pipelines.md) — the tools that consume these datasets.
