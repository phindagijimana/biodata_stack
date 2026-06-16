# Security & governance

> The access-control and policy layer above the data. In biomedicine
> this is non-negotiable; auditors will read your IAM trees.

## Three layers

1. **Identity** — who the user is. SSO (Okta, Azure AD, Google
   Workspace, Auth0). MFA always.
2. **Authorisation** — what the user can do. IAM roles, attribute-based
   access control (ABAC), cell-level access on warehouses.
3. **Audit** — proof of who did what. CloudTrail, Cloud Audit Logs,
   Snowflake `ACCESS_HISTORY`, warehouse query logs piped to a SIEM.

A well-run biomedical platform has all three with documented
end-to-end traces.

## Least privilege

The principle: every identity has *exactly* the permissions it needs
and no more. Practically:

- Pipeline service accounts read source bronze, write silver, nothing
  else.
- Analyst users have read on gold; *no* direct read on bronze.
- Admin actions (rotate key, drop table) are time-bound elevations,
  not standing access.
- Default-deny on every new resource.

The implementation: well-scoped IAM roles, SAML / OIDC group mappings,
session-based access.

## Encryption

- **In transit.** TLS 1.2+ everywhere. No exceptions.
- **At rest.** Default encryption on every storage tier. Customer-
  managed keys (CMK) for regulated PHI.
- **In use.** Confidential computing (SEV-SNP, TDX, Nitro Enclaves)
  for the highest-risk workloads; not yet mainstream.

For PHI specifically: keys live in a hardware security module (HSM) or
cloud-managed KMS, and rotation is automated. Forget the key, lose the
data.

## RBAC vs. ABAC vs. cell-level

- **RBAC.** Role-based. `data_analyst` → can read gold tables. Easy to
  reason about; coarse-grained.
- **ABAC.** Attribute-based. "user has attribute `dua=t2dm_2024`" →
  can read cohort tables tagged `dua=t2dm_2024`. Fine-grained; harder
  to audit.
- **Cell-level / column-level.** "user with role X sees only
  de-identified columns". Snowflake, BigQuery, Databricks Unity Catalog
  all support this.

Biomedical platforms typically combine RBAC (group membership) + ABAC
(DUA tag) + cell-level (PHI masking). The result is enforceable but
needs a careful policy catalog.

## Secrets management

Anti-pattern: secrets in environment variables in CI logs; in
`.bashrc`; in a repo with a `.gitignore` exception.

Pattern: a secrets manager (Vault, AWS Secrets Manager, GCP Secret
Manager, Doppler) injected at runtime; rotated automatically; access
audited.

For a biomedical pipeline, the secrets you'll meet:

- Database credentials.
- Cloud-provider service-account keys.
- EHR vendor API tokens / OAuth2 client secrets.
- SFTP keys for trial partner exchanges.
- Encryption keys.

Each gets its own secret, rotated independently.

## Governance artefacts

A senior biomedical platform has documented:

- A **data classification policy** (Public / Internal / Confidential /
  PHI).
- A **data dictionary** for every table, with classification per
  column.
- An **access policy** per classification (who, under what authority,
  for how long).
- A **breach response runbook** (see [Privacy / Breach response](../../privacy/breach-response.md)).
- A **DPA / BAA** with every external vendor that touches the data
  (BAA = HIPAA Business Associate Agreement; DPA = GDPR Data Processing
  Agreement).

## Audit logging done seriously

Audit logs differ from operational logs:

- **Tamper-evident.** Append-only; hash-chained or written to WORM
  storage.
- **Long-retention.** HIPAA's 6-year audit-control retention is the
  *minimum*; many DUAs require longer.
- **Restricted.** Access to audit logs is itself audited.
- **Reviewable.** Logs are searchable for "who accessed patient X in
  the last year" within a reasonable time.

See [Privacy / Audit logging](../../privacy/audit-logging.md).

## The cross-account / cross-tenant boundary

A research collaboration that shares data across institutions is a
network boundary. The patterns:

- **Data Use Agreements** legalise the move (see [Privacy / DUAs](../../privacy/duas.md)).
- **Object-store presigned URLs** for transient, scoped reads.
- **GA4GH DRS + Passports** for federated access.
- **Trusted Research Environments** for "data stays here, you bring
  the analysis".

The right pattern depends on the sensitivity of the data and the
operational realities of the collaboration.

## Where to next

[Infrastructure as code](iac.md) — how the policies above are managed
without click-ops.
