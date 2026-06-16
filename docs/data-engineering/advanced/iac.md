# Infrastructure as code

> Every piece of cloud / k8s / warehouse / orchestrator configuration
> lives in a versioned text file. Click-ops is a smell.

## The premise

If a resource — an S3 bucket, an IAM role, a Snowflake database, a
Dagster code location — can be created by a click, it can be created
unevenly. Two environments drift; recovery from disaster requires
remembering 200 clicks. Worse, you can't audit "what changed yesterday
in prod".

IaC is the practice: every resource declared in a text file, every
change a PR.

## The tools

| Tool | Coverage | Strength |
|------|----------|----------|
| **Terraform / OpenTofu** | Multi-cloud, multi-SaaS | Mature, broad provider catalog |
| **Pulumi** | Multi-cloud | Real programming languages instead of HCL |
| **CloudFormation** | AWS only | Native AWS, no agent |
| **CDK (AWS / Terraform CDK)** | Multi-cloud | Programmatic on top of CF / TF |
| **Ansible** | Config management | Imperative, agentless |
| **Helm + Kustomize** | Kubernetes | Templated manifests |
| **Argo CD / Flux** | GitOps for k8s | Continuous reconciliation |

For most biomedical platforms in 2026: Terraform (or OpenTofu) for
cloud / SaaS resources; Helm + Argo CD for application deployment.

## A worked example

```hcl
# terraform/modules/silver_lake/main.tf

resource "aws_s3_bucket" "silver" {
  bucket = "${var.org}-silver-${var.env}"
}

resource "aws_s3_bucket_versioning" "silver" {
  bucket = aws_s3_bucket.silver.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "silver" {
  bucket = aws_s3_bucket.silver.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm     = "aws:kms"
      kms_master_key_id = var.kms_key_arn
    }
  }
}

resource "aws_iam_role" "silver_writer" {
  name = "silver-writer-${var.env}"
  assume_role_policy = data.aws_iam_policy_document.pipeline_assume.json
}

resource "aws_iam_role_policy" "silver_writer_policy" {
  role = aws_iam_role.silver_writer.id
  policy = data.aws_iam_policy_document.silver_write.json
}

data "aws_iam_policy_document" "silver_write" {
  statement {
    actions = ["s3:PutObject", "s3:DeleteObject"]
    resources = ["${aws_s3_bucket.silver.arn}/*"]
  }
  statement {
    actions = ["kms:GenerateDataKey", "kms:Decrypt"]
    resources = [var.kms_key_arn]
  }
}
```

Properties:

- Versioning on. Snapshot retention covers right-to-withdraw deletes
  via lifecycle policies (not shown).
- Server-side encryption with a customer-managed KMS key.
- A scoped IAM role: write objects, encrypt them, nothing else. No
  `s3:*`, no `kms:*`.
- Every environment instantiates the module: `dev`, `staging`, `prod`.
  No drift.

## Patterns

- **Module-per-concern.** One module for "a silver lake"; one for "a
  warehouse role"; one for "an Airflow code location". Compose at the
  top level.
- **Environments as values, not branches.** `dev`, `staging`, `prod`
  are different variable values on the same code, not different
  branches.
- **Drift detection.** `terraform plan` on a cron; if `plan` shows
  changes against a clean state, someone clicked. Alert.
- **State management.** Terraform state holds the last-known-good world.
  Store it in S3 + DynamoDB lock; never on a laptop.
- **CI for terraform.** `tflint`, `tfsec`, `terraform plan` on every PR.

## What goes in IaC for a biomedical platform

- Cloud accounts, organisation units, SCPs.
- S3 / GCS / Azure Blob buckets with versioning, encryption, public-
  access-block.
- IAM roles, KMS keys, secrets-manager secret stubs.
- VPCs, subnets, security groups, VPC endpoints.
- Warehouse databases / schemas / roles (Snowflake, BigQuery, Databricks).
- Orchestrator deployments (Dagster, Airflow, Argo).
- Monitoring (Grafana dashboards, Prometheus alert rules).
- DNS, certificates, load balancers.

What *doesn't* go in IaC:

- Ad-hoc human investigations.
- Manual one-time bootstrap (the first account itself).

## Compliance angle

IaC is a compliance superpower. A SOC 2 / HITRUST / ISO 27001 auditor
asking "show me how this S3 bucket got its encryption settings" gets
a git log, not a screenshot.

The audit trail your IaC produces is itself an artefact of evidence.
Treat it that way: protect the state, protect the repo, code-review
every PR.

## Where to next

[FinOps](finops.md) — keeping the IaC-declared infrastructure inside a
budget.
