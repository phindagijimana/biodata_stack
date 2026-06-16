# Tools

> A curated index of the open-source and commercial tools mentioned
> across the handbook. Cross-referenced to the chapters that cover them.

## Data engineering

| Tool | Use | Chapter |
|------|-----|---------|
| [Snakemake](https://snakemake.readthedocs.io/) | Workflow / DAG engine | [Tooling landscape](../data-engineering/tooling.md) |
| [Nextflow](https://www.nextflow.io/) | Container-first workflow engine | [Tooling landscape](../data-engineering/tooling.md) |
| [dbt](https://docs.getdbt.com/) | Warehouse-native transformations | [dbt](../data-engineering/advanced/dbt.md) |
| [Airflow](https://airflow.apache.org/) | Orchestrator | [Tooling landscape](../data-engineering/tooling.md) |
| [Dagster](https://dagster.io/) | Asset-oriented orchestrator | [Tooling landscape](../data-engineering/tooling.md) |
| [Argo Workflows](https://argoproj.github.io/argo-workflows/) | Kubernetes-native workflow | [Tooling landscape](../data-engineering/tooling.md) |
| [Apache Spark](https://spark.apache.org/) | Distributed compute | [Spark](../data-engineering/advanced/spark.md) |
| [Apache Flink](https://flink.apache.org/) | Stateful stream processing | [Streaming](../data-engineering/advanced/streaming.md) |
| [Apache Iceberg](https://iceberg.apache.org/) | Open table format | [Lakehouse internals](../data-engineering/advanced/lakehouse.md) |
| [Delta Lake](https://delta.io/) | Open table format | [Lakehouse internals](../data-engineering/advanced/lakehouse.md) |
| [DuckDB](https://duckdb.org/) | Embedded OLAP SQL | [Python stack](../computing/python-stack.md) |
| [Polars](https://pola.rs/) | Rust-based DataFrame | [Python stack](../computing/python-stack.md) |
| [Great Expectations](https://greatexpectations.io/) | Data quality framework | [Data quality](../data-engineering/advanced/data-quality.md) |
| [Soda Core](https://www.soda.io/oss) | Data quality | [Data quality](../data-engineering/advanced/data-quality.md) |
| [OpenLineage](https://openlineage.io/) | Lineage spec | [Catalogs & lineage](../data-engineering/advanced/catalogs.md) |
| [DataHub](https://datahubproject.io/) | Data catalog | [Catalogs & lineage](../data-engineering/advanced/catalogs.md) |
| [Apache Kafka](https://kafka.apache.org/) | Event streaming | [Streaming](../data-engineering/advanced/streaming.md) |
| [Materialize](https://materialize.com/) | Streaming SQL | [Real-time analytics](../data-engineering/advanced/real-time.md) |
| [Terraform / OpenTofu](https://opentofu.org/) | Infrastructure as code | [IaC](../data-engineering/advanced/iac.md) |

## Standards and vocabularies

| Tool | Use | Chapter |
|------|-----|---------|
| [FHIR spec](https://hl7.org/fhir/) | FHIR R4/R5 reference | [Standards / FHIR](../standards/fhir.md) |
| [OMOP-CDM](https://ohdsi.github.io/CommonDataModel/) | Common data model | [Standards / OMOP](../standards/omop.md) |
| [OHDSI ATLAS](https://atlas.ohdsi.org/) | Cohort builder | [Major pipelines](../landmark/pipelines.md) |
| [HAPI FHIR](https://hapifhir.io/) | Java FHIR server / client | [Standards / FHIR](../standards/fhir.md) |
| [fhir.resources](https://pypi.org/project/fhir.resources/) | Python FHIR models | [Python stack](../computing/python-stack.md) |
| [python-hl7](https://python-hl7.readthedocs.io/) | HL7v2 parser | [Standards / HL7v2](../standards/hl7v2.md) |
| [pydicom](https://pydicom.github.io/) | DICOM Python | [Standards / DICOM](../standards/dicom.md) |
| [dcm2niix](https://github.com/rordenlab/dcm2niix) | DICOM → NIfTI | [Modalities / Imaging](../modalities/imaging.md) |
| [bids-validator](https://bids-standard.github.io/bids-validator/) | BIDS validation | [Standards / BIDS](../standards/bids.md) |
| [VSAC](https://vsac.nlm.nih.gov/) | Value set authority | [Terminologies](../fundamentals/terminologies.md) |
| [Athena (OHDSI)](https://athena.ohdsi.org/) | Vocabulary download | [Standards / OMOP](../standards/omop.md) |

## Imaging

| Tool | Use | Chapter |
|------|-----|---------|
| [MONAI](https://monai.io/) | Medical imaging DL | [AI / Imaging](../ai/imaging.md) |
| [nnU-Net](https://github.com/MIC-DKFZ/nnUNet) | Auto-configured segmentation | [AI / Imaging](../ai/imaging.md) |
| [TotalSegmentator](https://github.com/wasserth/TotalSegmentator) | CT segmentation | [AI / Imaging](../ai/imaging.md) |
| [fMRIPrep](https://fmriprep.org/) | fMRI preprocessing | [Major pipelines](../landmark/pipelines.md) |
| [QSIPrep](https://qsiprep.readthedocs.io/) | DWI preprocessing | [Major pipelines](../landmark/pipelines.md) |
| [OpenSlide](https://openslide.org/) | WSI reading | [Modalities / Pathology](../modalities/pathology.md) |
| [slideflow](https://slideflow.dev/) | WSI pipelines | [Modalities / Pathology](../modalities/pathology.md) |

## Genomics

| Tool | Use | Chapter |
|------|-----|---------|
| [GATK](https://gatk.broadinstitute.org/) | Variant calling | [Modalities / Genomics](../modalities/genomics.md) |
| [DeepVariant](https://github.com/google/deepvariant) | Deep-learning variant caller | [Modalities / Genomics](../modalities/genomics.md) |
| [bwa](https://github.com/lh3/bwa) | Short-read aligner | [Modalities / Genomics](../modalities/genomics.md) |
| [samtools / bcftools / htslib](https://www.htslib.org/) | BAM/VCF utilities | [Modalities / Genomics](../modalities/genomics.md) |
| [PLINK 2](https://www.cog-genomics.org/plink/2.0/) | GWAS engine | [Tutorials / GWAS mini](../tutorials/gwas-mini.md) |
| [REGENIE](https://rgcgithub.github.io/regenie/) | Whole-genome regression | [AI / Genomics](../ai/genomics.md) |
| [Hail](https://hail.is/) | Spark-based genomics | [Tooling landscape](../data-engineering/tooling.md) |
| [scanpy](https://scanpy.readthedocs.io/) | Single-cell | [Modalities / Omics](../modalities/omics.md) |

## Clinical NLP / LLMs

| Tool | Use | Chapter |
|------|-----|---------|
| [cTAKES](https://ctakes.apache.org/) | Clinical NLP | [Major pipelines](../landmark/pipelines.md) |
| [MetaMapLite](https://lhncbc.nlm.nih.gov/ii/tools/MetaMap.html) | UMLS concept extraction | [Major pipelines](../landmark/pipelines.md) |
| [Microsoft Presidio](https://microsoft.github.io/presidio/) | PII/PHI detection | [De-identification](../privacy/deidentification.md) |
| [scispaCy](https://allenai.github.io/scispacy/) | Biomedical spaCy models | [Python stack](../computing/python-stack.md) |
| [Med-PaLM / Med-Gemma](https://sites.research.google/med-palm/) | Clinical LLMs | [Foundation models](../ai/foundation-models.md) |
| [Meditron](https://huggingface.co/epfl-llm/meditron-70b) | Open biomedical LLM | [Foundation models](../ai/foundation-models.md) |
| [vLLM](https://docs.vllm.ai/) | LLM inference server | [Foundation models](../ai/foundation-models.md) |

## Privacy / TRE

| Tool | Use | Chapter |
|------|-----|---------|
| [ARX](https://arx.deidentifier.org/) | k-anonymity | [De-identification](../privacy/deidentification.md) |
| [OpenDP](https://opendp.org/) | Differential privacy | [De-identification](../privacy/deidentification.md) |
| [pydeface](https://github.com/poldracklab/pydeface) | MRI defacing | [De-identification](../privacy/deidentification.md) |
| [Azure TRE](https://microsoft.github.io/AzureTRE/) | Reference TRE | [Computing / TREs](../computing/tres.md) |
| [OpenSAFELY](https://www.opensafely.org/) | Federated analytic platform | [Privacy / TREs](../privacy/enclaves-tres.md) |
| [Terra](https://terra.bio/) | Managed genomics workbench | [Privacy / TREs](../privacy/enclaves-tres.md) |

## Where to next

The [glossary](../glossary.md) ties the vocabulary together, and
[further reading](../further-reading.md) lists the long-form references.
