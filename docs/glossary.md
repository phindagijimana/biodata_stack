# Glossary

> Definitions of recurring terms. Cross-linked to the chapters that
> introduce each.

## A

**ABAC** — Attribute-Based Access Control. Permissions expressed against
user / resource attributes (DUA tags, sensitivity labels), not just
roles. See [Security & governance](data-engineering/advanced/security.md).

**ACID** — Atomicity, Consistency, Isolation, Durability. Transaction
properties of a database. Lakehouse formats provide these on top of
object storage.

**ADaM** — Analysis Data Model. CDISC analysis-ready dataset standard.
See [Modalities / Trials](modalities/trials.md).

**Adequacy decision** — GDPR mechanism whereby the EU determines a
third country offers equivalent data protection.

**Adverse event (AE)** — Any untoward medical occurrence in a clinical
trial participant.

**AlphaFold** — Deep-learning protein-structure predictor. See
[AI / Genomics](ai/genomics.md).

**AnnData / h5ad** — Python single-cell data container.
[anndata](https://anndata.readthedocs.io/). See
[Modalities / Omics](modalities/omics.md).

**ANTs** — Advanced Normalization Tools. Image-registration toolkit.

**Apptainer** — HPC-friendly container runtime (formerly Singularity).
See [Containers](computing/containers.md).

**Athena** — OHDSI's vocabulary download portal.

**Audit log** — Tamper-evident record of access and modification.
See [Audit logging](privacy/audit-logging.md).

## B

**BAA** — Business Associate Agreement. HIPAA contract between a
covered entity and a service provider that handles PHI. See
[HIPAA](privacy/hipaa.md).

**BAM** — Binary Alignment Map. Compressed binary form of SAM.
[hts-specs](https://samtools.github.io/hts-specs/). See
[Modalities / Genomics](modalities/genomics.md).

**Bayesian inference** — Statistical paradigm computing posteriors via
Bayes' rule.

**BED** — Browser Extensible Data. 0-based half-open interval format
for genomic regions.

**BIDS** — Brain Imaging Data Structure. Directory-layout standard
for research neuroimaging. See [Standards / BIDS](standards/bids.md).

**Bitemporal** — Data model with both effective time and recorded time
as first-class columns. See [Data modeling](data-engineering/advanced/data-modeling.md).

**Breach** — Impermissible use or disclosure of PHI. See
[Breach response](privacy/breach-response.md).

**Broadcast join** — Spark join pattern where the small side is
replicated to all executors. See [Spark](data-engineering/advanced/spark.md).

**Bronze layer** — Lossless, immutable landing of raw source data.
See [Cohort case study](data-engineering/cohort-case-study.md).

## C

**Calibration** — Whether predicted probabilities match observed
frequencies. See [Evaluation pitfalls](ai/evaluation.md).

**CAP theorem** — Brewer's theorem: a partitioned distributed system
must choose between consistency and availability. See
[Distributed systems](data-engineering/advanced/distributed-systems.md).

**Catalog** — A metadata registry of datasets and their properties.
See [Catalogs & lineage](data-engineering/advanced/catalogs.md).

**CDC** — Change Data Capture. Streaming the changes from a source
database to downstream consumers. See
[Event-driven architectures](data-engineering/advanced/event-driven.md).

**CDISC** — Clinical Data Interchange Standards Consortium. See
[Modalities / Trials](modalities/trials.md).

**Censoring** — In survival analysis, the event has not occurred at
end of observation. See [Statistics primer](fundamentals/foundations/statistics.md).

**CER** — Comparative Effectiveness Research.

**Cohort** — A defined set of patients followed over time.

**Common Rule** — 45 CFR Part 46. US federal regulation governing
human-subjects research. See [IRB & ethics](privacy/irb-ethics.md).

**Concept ID** — In OMOP-CDM, the surrogate key for a controlled-
vocabulary concept. See [Standards / OMOP](standards/omop.md).

**Confidential computing** — Hardware-attested encrypted enclaves
(SEV-SNP, TDX, Nitro Enclaves). See [TREs](computing/tres.md).

**Container** — An OCI-image-based isolated process. See
[Containers](computing/containers.md).

**Cosinor** — Fitting a 24-hour cosine model to a time series for
circadian analysis. See
[Wearable feature engineering](tutorials/wearable-features.md).

**Covered entity** — Under HIPAA: a health plan, healthcare
clearinghouse, or healthcare provider that conducts certain
transactions electronically. See [HIPAA](privacy/hipaa.md).

**CRAM** — Compressed Reference-oriented Alignment Map. Smaller than
BAM; reference-dependent.

**Cross-validation** — Evaluation method splitting data into multiple
train/test folds.

## D

**DAG** — Directed Acyclic Graph. Underlying abstraction of every
workflow engine. See [DAG mental model](data-engineering/dag.md).

**Data contract** — Schema + semantics commitment between a producer
and a consumer. See [Data contracts](data-engineering/advanced/data-contracts.md).

**Data lake** — Schema-on-read store of raw or semi-structured data on
object storage.

**Data lakehouse** — Lake with ACID, schema, and table semantics
provided by Iceberg / Delta / Hudi. See
[Lakehouse internals](data-engineering/advanced/lakehouse.md).

**Data warehouse** — Schema-on-write, query-optimised analytic store.

**Date shifting** — De-identification technique: shift all dates per
subject by a random offset. See [De-identification](privacy/deidentification.md).

**dbGaP** — NIH database of Genotypes and Phenotypes. Controlled
access for genomic data.

**dbt** — Data build tool. Templated SQL transformations in a
warehouse. See [dbt](data-engineering/advanced/dbt.md).

**De-identification** — Removing or transforming identifiers so the
data is no longer PHI. See [De-identification](privacy/deidentification.md).

**Delta Lake** — Open table format. See
[Lakehouse internals](data-engineering/advanced/lakehouse.md).

**Differential privacy** — Formal privacy guarantee with epsilon
parameter. See [De-identification](privacy/deidentification.md).

**DICOM** — Digital Imaging and Communications in Medicine. The
universal medical-imaging standard. See [Standards / DICOM](standards/dicom.md).

**Discrimination** — In ML, the ability of a model to separate classes.
AUROC measures it.

**DRS** — GA4GH Data Repository Service. See [GA4GH](standards/ga4gh.md).

**DUA** — Data Use Agreement. See [DUAs](privacy/duas.md).

## E

**ECG / EEG / MEG** — Electrocardiography / electroencephalography /
magnetoencephalography. Time-series physiologic signals.

**EDC** — Electronic Data Capture. Trial-side data collection system.

**EHR** — Electronic Health Record. See [Modalities / EHR](modalities/ehr.md).

**ELT / ETL** — Extract-Load-Transform / Extract-Transform-Load. See
[Concepts](data-engineering/concepts.md).

**Encounter** — A clinical visit. OMOP: `visit_occurrence`.

**ENMO** — Euclidean Norm Minus One. Standard accelerometer summary.
See [Wearables](modalities/wearables.md).

**Enclave** — A managed analytic environment that hosts sensitive data.
See [TREs](privacy/enclaves-tres.md).

**Epic** — A dominant US EHR vendor.

**Expert Determination** — HIPAA de-identification path involving a
qualified statistical analysis. See
[Safe Harbor vs Expert Determination](privacy/safe-harbor-expert-determination.md).

## F

**Fact table** — Kimball dimensional modelling: a table of events
(condition_occurrence, drug_exposure).

**FAIR principles** — Findable, Accessible, Interoperable, Reusable.

**FASTQ** — Standard sequencing-read format.

**FDA SaMD** — Software as a Medical Device.
[FDA guidance](https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-and-machine-learning-aiml-enabled-medical-devices).

**Feature store** — System for computing and serving ML features.
See [MLOps overlap](data-engineering/advanced/mlops.md).

**Federated learning** — Training across multiple sites without
pooling raw data. See [TREs](privacy/enclaves-tres.md).

**FHIR** — Fast Healthcare Interoperability Resources. HL7 modern
standard. See [Standards / FHIR](standards/fhir.md).

**FinOps** — Financial accountability for cloud spend. See
[FinOps](data-engineering/advanced/finops.md).

**Five Safes** — Framework for trusted research environments.

**fMRI** — Functional MRI.

## G

**GA4GH** — Global Alliance for Genomics and Health. See
[Standards / GA4GH](standards/ga4gh.md).

**GATK** — Genome Analysis Toolkit. Broad Institute. See
[Major pipelines](landmark/pipelines.md).

**GDPR** — EU General Data Protection Regulation. See
[GDPR](privacy/gdpr.md).

**GIL** — Global Interpreter Lock. CPython's threading constraint.

**GIT / GitHub / GitLab** — Version control.

**Gold layer** — Analytic-ready, study-specific output of the
medallion architecture.

**GRCh37 / GRCh38** — Human reference genome builds.

**GWAS** — Genome-Wide Association Study.

## H

**Hail** — Spark-based genomic analysis framework.

**HIPAA** — Health Insurance Portability and Accountability Act. See
[HIPAA](privacy/hipaa.md).

**HL7v2** — Legacy HL7 messaging standard. See
[Standards / HL7v2](standards/hl7v2.md).

**HPC** — High-Performance Computing. See [HPC and Slurm](computing/hpc-slurm.md).

**htsget** — GA4GH streaming protocol for genomic reads. See
[Standards / GA4GH](standards/ga4gh.md).

## I

**i2b2** — Informatics for Integrating Biology and the Bedside.
Star-schema research warehouse model.

**IaC** — Infrastructure as Code. See
[Infrastructure as code](data-engineering/advanced/iac.md).

**ICD-10-CM** — International Classification of Diseases, 10th
revision, Clinical Modification. US billing diagnoses.

**Idempotent** — A pipeline whose re-run with identical inputs
produces identical outputs and no side effects. See
[Five pillars](data-engineering/five-pillars.md).

**Iceberg** — Open table format. See
[Lakehouse internals](data-engineering/advanced/lakehouse.md).

**Identifier** — A key that points to a specific entity. See
[Identifiers & linkage](fundamentals/identifiers.md).

**Imputation** — In genomics: statistical inference of un-genotyped
variants. In missing data: filling in missing values.

**Incidence** — Rate of new events per person-time.

**Index date** — Cohort entry time. See
[Epidemiology primer](fundamentals/foundations/epidemiology.md).

**IRB** — Institutional Review Board. See
[IRB & ethics](privacy/irb-ethics.md).

## J-K

**Jupyter** — Notebook environment.

**Kafka** — Distributed event streaming platform.

**Kimball** — Dimensional modelling methodology.

**KMS** — Key Management Service. Cloud-managed encryption keys.

## L

**Lakehouse** — Data lake + warehouse semantics combined.

**Latency** — Time between a request and response. Compare throughput.

**Lineage** — Graph of data flow from sources to outputs. See
[Catalogs & lineage](data-engineering/advanced/catalogs.md).

**Limited Data Set (LDS)** — HIPAA-defined dataset with most direct
identifiers removed, governed by a DUA.

**Liftover** — Coordinate conversion between genome reference builds.

**LOINC** — Logical Observation Identifiers Names and Codes. See
[Standards / LOINC](standards/loinc-snomed-rxnorm.md).

**LoRA** — Low-Rank Adaptation. Parameter-efficient fine-tuning. See
[Foundation models](ai/foundation-models.md).

## M

**MAF** — Minor Allele Frequency.

**Manifest** — JSON record of a pipeline run's inputs, outputs, code
SHA, container digest. See [Concepts](data-engineering/concepts.md).

**Materialized view** — Pre-computed query result.

**Medallion architecture** — Bronze → Silver → Gold lake layering.
See [Cohort case study](data-engineering/cohort-case-study.md).

**MERGE** — SQL upsert. See [SQL beyond SELECT](data-engineering/advanced/sql.md).

**Metastore** — Catalog of table schemas + locations.

**MIMIC-IV** — Public ICU dataset from BIDMC.

**MLflow** — Open-source ML lifecycle platform.

**MLOps** — Machine-learning operations. See
[MLOps overlap](data-engineering/advanced/mlops.md).

**MRN** — Medical Record Number.

## N

**Natural key** — Identifier with semantic meaning (MRN, SSN).
Compare surrogate key.

**Nextflow** — Container-first workflow engine.

**NIfTI** — Neuroimaging Informatics Technology Initiative format.

**nnU-Net** — Auto-configured 3D U-Net segmentation framework.

**NLP** — Natural Language Processing.

**Notebook** — Jupyter / Quarto / Posit Connect document.

## O

**OAuth2 / OIDC** — Authentication / authorisation standards.

**OBT** — One Big Table. Wide denormalised table.

**Object storage** — S3 / GCS / Azure Blob. Cheap, scalable, slow
to list.

**OHDSI** — Observational Health Data Sciences and Informatics.
Community behind OMOP-CDM.

**OMOP-CDM** — Observational Medical Outcomes Partnership Common Data
Model. See [Standards / OMOP](standards/omop.md).

**OpenLineage** — Cross-tool lineage spec.

**OpenSAFELY** — Federated analytic platform for NHS data.

**ORM** — Order message (HL7v2) or Object-Relational Mapper (software).

**ORU** — Observation Result message (HL7v2).

## P

**PACS** — Picture Archiving and Communication System. Clinical
imaging store.

**Parquet** — Apache columnar storage format.

**PCA** — Principal Component Analysis. Linear dimensionality
reduction.

**PCORnet** — Patient-Centered Outcomes Research Network. US CDM
network.

**Phenopackets** — GA4GH JSON schema for phenotypic profiles.

**Phenotype** — A clinical state or trait. In EHR research, a coded
definition of "has condition X".

**PHI** — Protected Health Information. See [HIPAA](privacy/hipaa.md).

**Polygenic Risk Score (PRS)** — Weighted sum of variant effect sizes
across the genome.

**Postmortem** — Blameless review after an incident. See
[Incident management](data-engineering/advanced/incident-management.md).

**Predicate pushdown** — Pushing query filters to the storage layer
for efficient scans.

**Presigned URL** — Time-limited scoped URL for object access. See
[Networking](data-engineering/advanced/networking.md).

**Prevalence** — Proportion of population with a condition.

**Probabilistic record linkage** — Fellegi-Sunter framework for
joining records without a shared key.

**Pseudonymisation** — GDPR concept: replace direct identifiers with
keys. Still personal data.

## Q-R

**Quarantine** — Holding pen for rows that failed data quality checks.

**RAG** — Retrieval-Augmented Generation. LLM pattern with external
knowledge.

**RBAC** — Role-Based Access Control.

**Record linkage** — Joining records across systems without shared key.

**Registry** — Repository for ML models, containers, or curated
clinical cohorts.

**Replication** — Copying data across regions / nodes for durability.

**RPO / RTO** — Recovery Point / Time Objective. See
[Disaster recovery](data-engineering/advanced/disaster-recovery.md).

**Runbook** — Documented procedure for known failure modes.

**RxNorm** — NLM normalised drug vocabulary.

## S

**S3 / GCS / Azure Blob** — Object storage services.

**Safe Harbor** — HIPAA de-identification by removal of 18 identifiers.
See [Safe Harbor vs Expert Determination](privacy/safe-harbor-expert-determination.md).

**SAM** — Sequence Alignment Map. Text alignment format.

**SCD** — Slowly Changing Dimension. See
[Data modeling](data-engineering/advanced/data-modeling.md).

**SDTM** — Study Data Tabulation Model. CDISC.

**Sepsis-3** — Consensus sepsis definition.

**Schema** — Structure of a dataset.

**Silver layer** — Typed, cleaned, schema-conformant version of bronze.

**Slurm** — HPC scheduler.

**SNOMED CT** — Systematized Nomenclature of Medicine — Clinical Terms.

**SOFA score** — Sequential Organ Failure Assessment.

**Snakemake** — Python-native workflow engine.

**SOP** — Standard Operating Procedure.

**Spark** — Distributed compute engine.

**SQL** — Structured Query Language.

**SRE** — Site Reliability Engineering.

**Surrogate key** — Opaque identifier without semantic meaning.

**Synthea** — Synthetic patient generator. MITRE.

## T

**TCGA** — The Cancer Genome Atlas.

**Terraform** — IaC tool.

**Throughput** — Volume per unit time.

**TLS** — Transport Layer Security.

**Tokenisation** — In privacy: replace identifier with token. In NLP:
split text into model-readable units.

**TRE** — Trusted Research Environment.

**TRIPOD-AI** — Reporting standard for ML prediction models.

## U

**UCUM** — Unified Code for Units of Measure.

**UMLS** — Unified Medical Language System. NLM metathesaurus.

**Unity Catalog** — Databricks (and now open-source) data catalog.

**Upsert** — Insert-or-update. SQL `MERGE`.

**USCDI** — US Core Data for Interoperability. ONC standard.

## V

**Valueset** — A defined set of codes representing a clinical concept.

**Variant** — A position in the genome differing from the reference.
SNV, indel, CNV, SV.

**VCF** — Variant Call Format.

**VPC** — Virtual Private Cloud.

## W

**Warehouse** — See "data warehouse".

**Watermark** — In streaming: the declared "I've seen everything up
to time T" boundary.

**WSI** — Whole-Slide Image (digital pathology).

**WDL** — Workflow Description Language.

## X-Y-Z

**XPT** — SAS Transport file format. FDA submission standard.

**Zero-trust** — Security model that requires authentication for every
request.

## Where to next

[Further reading](further-reading.md) — long-form references.
