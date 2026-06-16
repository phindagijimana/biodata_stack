# The biomedical data landscape

## Producers, consumers, custodians

Every biomedical dataset has three roles attached to it. Mixing them up is
the single most common cause of project failure.

- **Producer** — the system or process that emits the data. A scanner. An
  EHR system. A sequencer. A wearable. A CRF in a clinical trial.
- **Consumer** — the system or person that reads the data. A clinician
  reviewing a chart. A statistician fitting a model. A registry. A regulator.
- **Custodian** — the legally accountable party. A covered entity under
  HIPAA. A data controller under GDPR. A trial sponsor under
  [ICH-GCP](https://database.ich.org/sites/default/files/E6_R3_Step4_FinalGuideline_2025_0106.pdf).

A data engineer sits between producer and consumer, with the custodian's
permission. Everything else — DUAs, IRB, audit logs — is paperwork around
that triangle.

## The modalities

| Modality            | Typical primary file        | Typical volume per patient | Lives in |
|---------------------|-----------------------------|----------------------------|----------|
| EHR clinical        | HL7v2 messages, FHIR JSON   | KB–MB                      | EHR / data warehouse |
| Claims              | X12 837, NCPDP              | KB                         | Payor / clearinghouse |
| Imaging — radiology | DICOM, NIfTI                | 10 MB – 10 GB              | PACS / research store |
| Imaging — pathology | SVS, NDPI, OME-TIFF (WSI)   | 1–10 GB                    | LIS / research store |
| Genomics — short read | FASTQ → BAM/CRAM → VCF    | 30–100 GB raw              | Sequencing core / cloud |
| Genomics — long read  | uBAM, FAST5/POD5          | 100 GB+                    | Sequencing core / cloud |
| Multi-omics         | mzML, mzXML, h5ad (sc)     | 100 MB – 100 GB            | Core / archive |
| Wearables           | JSON, Parquet, vendor SDK   | KB/day → GB/year           | Vendor cloud / research |
| Clinical trial      | SDTM / ADaM XPT or Parquet  | KB–MB                      | EDC / sponsor archive |

The orders of magnitude matter. They drive the storage choice (object
store vs. relational warehouse vs. block store), the compute pattern
(streaming vs. batch vs. interactive), and the cost model (per-GB-month
vs. per-CPU-hour vs. per-query).

## The lifecycle

Most biomedical datasets pass through six stages. Naming the stage
unblocks most "where should this go" arguments.

```mermaid
flowchart LR
    A[Acquisition] --> B[Ingestion]
    B --> C[Curation]
    C --> D[Analytic store]
    D --> E[Sharing / publication]
    E --> F[Archive]
```

- **Acquisition** — the scanner runs, the patient is seen, the wearable
  logs an event. Custody starts here.
- **Ingestion** — a copy lands in your platform. Bronze layer (medallion
  architecture). Lossless, immutable. See
  [Data engineering / Advanced / Ingestion patterns](../data-engineering/advanced/ingestion.md).
- **Curation** — schema normalisation, identifier resolution,
  de-identification if required, quality flags. Silver layer.
- **Analytic store** — a denormalised, query-optimised representation
  (OMOP-CDM, a feature store, a cohort table, a registry). Gold layer.
- **Sharing / publication** — controlled-access release (dbGaP, EGA,
  AnVIL, JGA), open release (PhysioNet, Synapse), or a frozen versioned
  derivative for a publication.
- **Archive** — long-term retention (cold storage, paper), often with a
  legally-mandated minimum (typically ≥ 6 years for HIPAA records of
  uses and disclosures; longer in trials and pediatrics).

The same dataset can be in multiple stages at once. Your DICOM PACS holds
acquired studies; the de-identified BIDS export sits in the analytic store;
the published derived measurements live on Synapse; the original tapes
live in a vault.

## Who pays, who owns

A dataset is only useful if you know:

- **Who pays** for the storage and the compute. Often not the producer.
- **Who owns** the data in the legal sense. Often not the custodian.
- **Who has the right to publish** which derivatives. Often constrained
  by the DUA and the IRB approval.

In a research consortium with N sites, all three answers can differ per
site. The [DUA chapter](../privacy/duas.md) covers how that gets formalised.

## Where to next

[Identifiers & linkage](identifiers.md) — the keys that make all of this
joinable.
