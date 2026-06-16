# Reading paths

The full handbook is ~150 chapters. You don't have to read them in order.
This page is a set of named sequences for distinct backgrounds. Each path
is ~10-20 chapters; each is internally ordered.

If you don't see your background here, Path 3 (Clinical-informatics PhD)
below is the closest to a general-purpose tour.

---

## Path 1 — Software engineer pivoting into health-tech

**Premise.** You've shipped production services. You know SQL, Python,
CI/CD, basic cloud. You've never seen FHIR, OMOP, HIPAA, or PHI.

1. [Getting started](../getting-started/index.md) — full 4-chapter sequence.
2. [Fundamentals / The biomedical data landscape](../fundamentals/landscape.md)
3. [Fundamentals / Identifiers & linkage](../fundamentals/identifiers.md)
4. [Standards / HL7v2](../standards/hl7v2.md)
5. [Standards / FHIR](../standards/fhir.md)
6. [Standards / OMOP-CDM](../standards/omop.md)
7. [Modalities / EHR & claims](../modalities/ehr.md)
8. [Privacy / HIPAA](../privacy/hipaa.md)
9. [Privacy / De-identification techniques](../privacy/deidentification.md)
10. [Data engineering / Foundations](../data-engineering/foundations.md) →
    [DAG](../data-engineering/dag.md) →
    [Five pillars](../data-engineering/five-pillars.md)
11. [Data engineering / EHR cohort case study](../data-engineering/cohort-case-study.md)
12. [Data engineering / Advanced / Data contracts](../data-engineering/advanced/data-contracts.md)
13. [Computing / Trusted research environments](../computing/tres.md)
14. [AI / Evaluation pitfalls](../ai/evaluation.md)
15. [Tutorials / MIMIC-IV cohort extraction](../tutorials/mimic-cohort.md)

After this you can read the rest of the Advanced DE section selectively
(you already know most of it); the new material for you is the regulatory
and clinical-workflow context.

---

## Path 2 — Clinician learning the engineering side

**Premise.** You're a clinician, fellow, or clinical researcher. You can
write enough Python to scrape a spreadsheet but you've never set up a venv.
You can read methods sections; you cannot read a Spark job.

1. [Getting started](../getting-started/index.md) — take it slow. Plan
   one full afternoon, not an hour.
2. [Fundamentals / foundations / Python](../fundamentals/foundations/python.md)
3. [Fundamentals / foundations / SQL](../fundamentals/foundations/sql.md)
4. [Fundamentals / foundations / Statistics](../fundamentals/foundations/statistics.md)
5. [Fundamentals / The biomedical data landscape](../fundamentals/landscape.md)
6. [Fundamentals / Identifiers & linkage](../fundamentals/identifiers.md)
7. [Fundamentals / Controlled terminologies](../fundamentals/terminologies.md)
8. [Standards / FHIR](../standards/fhir.md)
9. [Standards / OMOP-CDM](../standards/omop.md)
10. [Modalities / EHR & claims](../modalities/ehr.md)
11. [Data engineering / Foundations](../data-engineering/foundations.md)
12. [Privacy / HIPAA](../privacy/hipaa.md) →
    [De-identification](../privacy/deidentification.md) →
    [IRB & ethics](../privacy/irb-ethics.md)
13. [AI / Evaluation pitfalls](../ai/evaluation.md)
14. [Tutorials / MIMIC-IV cohort extraction](../tutorials/mimic-cohort.md)

Skip the Advanced DE chapters until you have a project that calls for them.

---

## Path 3 — Clinical-informatics PhD

**Premise.** You're a PhD student in clinical / biomedical informatics or
computational biology. You can write Python and some SQL. You're going to
defend this material in front of a committee.

1. All of [Getting started](../getting-started/index.md).
2. All of [Fundamentals](../fundamentals/index.md).
3. All of [Standards](../standards/index.md).
4. Pick two [modalities](../modalities/index.md) that match your thesis;
   skim the rest.
5. All of [Data engineering — foundations through portfolio](../data-engineering/index.md).
6. Selectively, the [Advanced DE](../data-engineering/advanced/index.md)
   chapters relevant to your stack (probably: data-modeling,
   data-quality, data-contracts, dbt, mlops, security, versioning).
7. All of [Privacy](../privacy/index.md).
8. All of [AI / ML](../ai/index.md).
9. [Computing](../computing/index.md) — at least
   reproducibility, TREs, and dependency management.
10. [Landmark / Foundational papers](../landmark/papers.md) and
    [Reference datasets](../landmark/datasets.md) — read every entry.
11. All four [tutorials](../tutorials/index.md), ending with the
    [capstone](../tutorials/capstone.md).

Plan ~12 weeks at 8 hours / week.

---

## Path 4 — ML researcher moving from CV/NLP into clinical AI

**Premise.** You know PyTorch / JAX, distributed training, evaluation, and
ML systems. You've never had to defend a label definition, a data split, or
a deployment decision under HIPAA.

1. [Getting started](../getting-started/index.md) — fast.
2. [Fundamentals / The biomedical data landscape](../fundamentals/landscape.md)
3. [Fundamentals / Identifiers & linkage](../fundamentals/identifiers.md)
4. [Standards / FHIR](../standards/fhir.md) and
   [OMOP-CDM](../standards/omop.md) — skim, then deep-read whichever your
   target dataset uses.
5. [Modalities / EHR & claims](../modalities/ehr.md) and either
   [Imaging](../modalities/imaging.md), [Genomics](../modalities/genomics.md),
   or [Pathology](../modalities/pathology.md) per your application.
6. [Privacy / HIPAA](../privacy/hipaa.md) and
   [Safe Harbor vs Expert Determination](../privacy/safe-harbor-expert-determination.md).
7. [Privacy / Secure enclaves & TREs](../privacy/enclaves-tres.md).
8. [AI / Tabular EHR models](../ai/tabular-ehr.md),
   [Foundation models](../ai/foundation-models.md), and
   [Evaluation pitfalls](../ai/evaluation.md) — read these *together*.
9. [Data engineering / Five pillars](../data-engineering/five-pillars.md)
10. [Data engineering / Advanced / MLOps overlap](../data-engineering/advanced/mlops.md)
11. [Data engineering / Advanced / Data contracts](../data-engineering/advanced/data-contracts.md)
12. [Data engineering / Advanced / Versioning everything](../data-engineering/advanced/versioning.md)
13. [Computing / GPUs](../computing/gpus.md)
14. [Tutorials / Capstone](../tutorials/capstone.md)

If your application is imaging, also work through
[NeuroStack](https://phindagijimana.github.io/neuro_stack/) — its
analysis section and AI/ML section are deeper than what we cover here.

---

## Path 5 — Bench biologist or genomicist adding the data layer

**Premise.** You're a wet-lab scientist or genomics core analyst. You can
run a Snakemake pipeline and read a VCF; you've never written a service or
done patient-level analytics.

1. [Getting started](../getting-started/index.md).
2. [Fundamentals / foundations / Python](../fundamentals/foundations/python.md) and
   [SQL](../fundamentals/foundations/sql.md).
3. [Fundamentals / The biomedical data landscape](../fundamentals/landscape.md)
4. [Modalities / Genomics](../modalities/genomics.md) and
   [Multi-omics](../modalities/omics.md).
5. [Standards / GA4GH](../standards/ga4gh.md).
6. [Privacy / HIPAA](../privacy/hipaa.md) — the genomic-data-sharing pieces.
7. [Data engineering / Foundations](../data-engineering/foundations.md) →
   [DAG](../data-engineering/dag.md) →
   [Five pillars](../data-engineering/five-pillars.md).
8. [Data engineering / Performance & scale](../data-engineering/performance.md).
9. [Data engineering / Advanced / Lakehouse internals](../data-engineering/advanced/lakehouse.md)
10. [Data engineering / Advanced / Spark](../data-engineering/advanced/spark.md).
11. [Computing / HPC and Slurm](../computing/hpc-slurm.md) →
    [Containers](../computing/containers.md) →
    [Cloud](../computing/cloud.md).
12. [Tutorials / GWAS in miniature](../tutorials/gwas-mini.md).
