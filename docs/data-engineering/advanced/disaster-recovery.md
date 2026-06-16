# Disaster recovery

> What you do when the unthinkable happens. A platform without a
> tested DR plan is one ransomware event away from a six-month
> outage.

## RPO and RTO

Two numbers anchor every DR plan:

- **RPO — Recovery Point Objective.** How much data can you afford to
  lose? "We can lose up to 1 hour of data" means RPO = 1 hour.
- **RTO — Recovery Time Objective.** How long can you afford to be
  down? "We must be back within 4 hours" means RTO = 4 hours.

Different datasets have different RPO/RTO:

| Dataset | Typical RPO | Typical RTO |
|---------|-------------|-------------|
| Bronze (immutable lake) | minutes (S3 versioning) | 1 hour |
| Silver / Gold (regen from bronze) | none — replayable | 4-24 hours |
| Operational audit log | seconds | minutes |
| Clinical alerting service | < 1 minute | < 5 minutes |
| Research cohort gold | days (re-derivable) | 24-48 hours |

Pick RPO/RTO with the consumer. A research warehouse doesn't need
sub-minute recovery; an alerting service does.

## Backup hygiene

The 3-2-1 rule: three copies, two media, one off-site / off-cloud.

For a biomedical platform:

- Primary: live in the working cloud account.
- Secondary: cross-region replica.
- Tertiary: cross-cloud or cold-storage archive.

Plus:

- **Versioning** on object stores (S3 / GCS / Azure Blob versioning).
- **Immutability windows** (S3 Object Lock, GCS retention policies)
  for ransomware protection. A backup an attacker can rewrite is not
  a backup.
- **Encrypted at rest with a key not in the same account** — otherwise
  losing the account loses the key losing the backup.

## Restore drills

The single most under-practised activity in DR. A backup you've never
restored is a backup that doesn't work.

Sane cadence:

- **Quarterly restore drill** of a non-trivial dataset.
- **Annual end-to-end** simulated disaster: assume the primary region
  is gone, recover into the secondary.
- **Tabletop exercises** for ransomware, key loss, accidental delete,
  vendor outage.

Drills surface real problems: the restore tool doesn't actually work
under load, the runbook references a Slack channel that no longer
exists, the secondary region's IAM was never set up. Better to find
out in a drill.

## Ransomware

The 2020s saw multiple hospital ransomware attacks (HSE Ireland 2021,
Change Healthcare 2024). Pattern of survival:

- Immutable backups outside the production account / cloud.
- Restore drills that meet a real RTO.
- Network segmentation so encrypted production doesn't reach the
  backup vault.
- A documented incident-response playbook with legal, PR, regulators
  in the loop.

The technical part is necessary but not sufficient — the legal and
communications side dominate the public response.

## Data-loss events specific to biomedicine

- **Source EHR retroactively deletes records.** A patient demands
  withdrawal under HIPAA / GDPR; the EHR removes the record. Your
  warehouse must follow suit *and* preserve audit of the removal.
- **Vendor outage.** A managed FHIR provider goes offline. You can no
  longer ingest live data. The bronze lake is the buffer; how long
  can downstream tolerate stale data?
- **Cross-region replication lag.** During a regional outage, your
  replica may be hours behind. Your RPO commitment to consumers must
  reflect the replication SLA.
- **Vocabulary withdrawal.** SNOMED CT retracts a concept that your
  downstream tables reference. Mostly silent until the next study
  refresh. The vocabulary version pinned in the manifest is your
  protection.

## DR for the lakehouse

Bronze in versioned object storage with replication is the spine. From
bronze, silver / gold can be rebuilt. So the bronze DR plan is the
plan that matters most.

For Iceberg / Delta tables, replicate the metadata as well as data:
the table is the *snapshot pointer*, not just the Parquet files.

## DR for the warehouse

Snowflake / BigQuery / Redshift give cross-region failover and
time-travel; document which is part of your DR plan and which is
incidental. Time-travel covers "accidental delete by analyst"; cross-
region replication covers "region down".

## The compliance angle

HIPAA's [§164.308(a)(7)](https://www.ecfr.gov/current/title-45/section-164.308#p-164.308(a)(7))
contingency-plan requirements: data backup plan, disaster-recovery plan,
emergency-mode operation plan, testing-and-revision procedures,
applications-and-data-criticality analysis. Each of these is something
your DR plan must address explicitly.

GDPR Article 32 requires "the ability to restore the availability and
access to personal data in a timely manner in the event of a physical or
technical incident".

DR isn't optional for biomedical platforms; it's a legal control.

## Where to next

[Incident management](incident-management.md) — when an incident is
underway.
