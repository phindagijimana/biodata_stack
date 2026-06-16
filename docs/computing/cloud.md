# Cloud (AWS, GCP, Azure)

> The other dominant substrate. Different operational shape from HPC;
> different cost model; the same containers run on both with care.

## The three clouds in 30 seconds

| Cloud | Notable biomedical services |
|-------|-----------------------------|
| **AWS** | S3, EC2, EKS, Batch, Lambda, Snowflake-on-AWS, HealthLake, HealthOmics, HealthImaging |
| **GCP** | GCS, GCE, GKE, Cloud Run, BigQuery, Healthcare API, Vertex AI |
| **Azure** | Blob Storage, AKS, ML, Genomics, Synapse, Fabric, FHIR Service |

Big-picture: AWS leads on raw service breadth; GCP leads on data-
analytics tooling (BigQuery); Azure leads on enterprise integration
and clinical FHIR pipelines.

Pick by where your organisation already has contracts (BAAs, DPAs,
data-residency).

## Core services every biomedical engineer touches

- **Object storage** (S3 / GCS / Azure Blob) — the bronze lake layer.
  Versioning, lifecycle, encryption mandatory for PHI.
- **IAM** — the access-control model. Roles, policies, group
  memberships.
- **Compute** — VMs (EC2 / GCE / Azure VM), containers (ECS / EKS /
  Cloud Run / AKS), batch (AWS Batch / GCP Batch).
- **Warehouse** — Snowflake / BigQuery / Redshift / Synapse / Databricks.
- **Secrets** — AWS Secrets Manager / GCP Secret Manager / Azure Key
  Vault.
- **Monitoring** — CloudWatch / Cloud Monitoring / Azure Monitor.
- **Audit** — CloudTrail / Cloud Audit Logs / Azure Activity Log.

## Healthcare-specific cloud services

| AWS | GCP | Azure |
|-----|-----|-------|
| HealthLake (FHIR datastore) | Healthcare API (FHIR + DICOM + HL7v2) | Azure Health Data Services (FHIR + DICOM + MedTech) |
| HealthImaging (DICOM) | Cloud Healthcare DICOM | DICOM service |
| HealthOmics (genomics workflows + variants) | Cloud Life Sciences API | Microsoft Genomics |
| Comprehend Medical (NLP) | Healthcare NLP API | Text Analytics for health |

These are managed services that solve the "store and query a FHIR /
DICOM dataset" problem with a BAA out of the box. They're more
expensive than rolling your own; the convenience is in compliance and
ops, not capability.

## HIPAA / GDPR posture

All three cloud providers offer:

- **BAA / DPA** (signable through the console for most accounts).
- **HIPAA-eligible services** lists. Note: not *every* service is
  HIPAA-eligible.
- **HITRUST certification** options.
- **Customer-managed encryption keys** (KMS / Cloud KMS / Key Vault).
- **VPC service endpoints / private connectivity** to keep traffic
  off public internet.
- **Region selection** for data-residency (EU, US, Canada, Asia).

A pipeline that uses a non-HIPAA-eligible service for PHI is a
compliance event. Always check the service against the eligibility
list.

## Cost shape

Cloud costs surprise newcomers from HPC. Three lines dominate:

- **Object storage egress** — moving data out is metered.
- **Warehouse compute** — Snowflake credits / BigQuery slots /
  Databricks DBUs. Pay-per-query model.
- **GPU instances** — $0.50-$5 / hour per accelerator.

See [FinOps](../data-engineering/advanced/finops.md). The biggest
single-mistake cost is leaving GPU instances running over the weekend.

## Cross-cloud, multi-cloud

A research consortium with sites on multiple clouds is increasingly
common. Patterns:

- **Open table formats** (Iceberg / Delta) on object storage, queried
  by whichever engine is local. Avoids data movement.
- **Federated query** (Snowflake cross-cloud, Trino, BigQuery
  Omni) for "data stays here, query goes there".
- **Standardised data models** (OMOP-CDM, BIDS) so analyses are
  portable across sites.

## On-prem connectivity

Most biomedical organisations have on-prem clinical systems they want
to integrate with cloud research environments:

- **VPN** — IPsec tunnel from on-prem to cloud VPC. Adequate for
  modest bandwidth.
- **Direct Connect / Interconnect / ExpressRoute** — dedicated private
  circuit. Lower latency, higher cost.

The networking design is mostly a security-engineering exercise; see
[Networking essentials](../data-engineering/advanced/networking.md).

## Where to next

[GPUs and accelerators](gpus.md) — the cloud's most expensive resource.
