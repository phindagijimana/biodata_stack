# Audit logging

> The tamper-evident records of who did what with whose data. Legally
> required under HIPAA and GDPR; operationally invaluable.

## What audit logs are

An audit log is a chronological record of system events relevant to
accountability. For biomedical platforms, the events of interest:

- Authentication (logins, MFA challenges, failures).
- Authorisation (role grants, permission changes).
- Data access (queries, reads, downloads).
- Data modification (writes, deletes).
- Administrative actions (policy changes, key rotation).
- Exports and disclosures.

Each entry minimally records: who (subject), what (action), when
(timestamp), where (resource), result (success / fail), and a unique ID
for correlation.

## Legal basis

- **HIPAA Security Rule § 164.312(b)** — covered entities must implement
  audit-controls to record and examine activity in systems that contain
  or use ePHI.
- **HIPAA Privacy Rule § 164.528** — patients have a right to an
  accounting of disclosures of their PHI for up to 6 years.
- **GDPR Article 5(2)** — accountability principle.
- **GDPR Article 30** — records of processing activities.
- **GDPR Article 32** — security of processing, including the ability
  to ensure ongoing confidentiality, integrity, availability.
- **EU Clinical Trials Regulation / FDA 21 CFR Part 11** — electronic
  records and electronic signatures audit-trail requirements.

## Operational vs. audit logs

An operational log line: `INFO step=extract_condition rows=247
dt_ms=24`. Useful for debugging.

An audit log line:

```json
{
  "event_id": "uuid",
  "event_time_utc": "2026-06-16T14:02:11.123Z",
  "subject": {
    "user_id": "alice@example.org",
    "session_id": "sess-...",
    "ip_address": "10.0.20.55",
    "mfa_method": "totp"
  },
  "action": "query",
  "resource": {
    "system": "snowflake",
    "warehouse": "analytics",
    "database": "gold",
    "schema": "cohort",
    "table": "t2dm_cohort"
  },
  "query": {
    "sql": "...",
    "rows_returned": 6902,
    "patient_ids_accessed": ["..."],
    "duration_ms": 412
  },
  "purpose": "IRB-2024-115 cohort analysis",
  "result": "success",
  "prev_event_hash": "sha256:..."
}
```

The differences:

- Captures *who* (including authentication context).
- Captures *purpose* (links to authority).
- Captures *what data* (patient identifiers, where lawful to log).
- Is **tamper-evident** (hash-chained to the previous entry).

## Tamper evidence

A bare append-only log isn't tamper-evident: anyone with write access
can rewrite it. Three patterns:

- **Hash chaining.** Each entry includes the hash of the previous
  entry. Modifying an entry breaks the chain. Easy to detect.
- **Write-only storage.** S3 Object Lock, Azure Blob immutability,
  WORM tape. Storage layer refuses overwrites.
- **External attestation.** Periodic hash committed to a separate
  system (a trusted timestamp authority, or a public ledger).

For HIPAA-compliant audit logs, the combination of write-only storage
with hash chaining is the practical baseline.

## Retention

HIPAA's §164.316(b)(2): minimum 6 years from the date of creation or
last effective date, whichever is later.

GDPR doesn't fix a retention; it requires retention "no longer than
necessary" for the lawful purpose. For audit logs the lawful purpose
(accountability, breach investigation) generally supports multi-year
retention.

Per-DUA, per-study, per-trial may impose longer retention (clinical
trials commonly: study close-out + 15 years).

## What gets logged

For PHI-handling systems, log every:

- Authentication (login, logout, MFA challenge, password reset).
- Read of patient-identifying data, including queries that *could*
  return patient data even if they return zero rows.
- Write of patient data (insert, update, delete).
- Export (download, email, API export).
- Privileged action (role grant, policy change, key rotation).
- Failure (authorization deny, rate limit, suspected anomaly).

For non-PHI systems, log enough to support incident investigation but
don't log so much that the log itself becomes the privacy risk.

## What does *not* get logged

Audit logs should never contain:

- PHI in free-form fields when not strictly necessary. Log identifiers,
  not full records.
- Authentication credentials.
- Sensitive query strings that would re-expose data if the log leaked.

A log containing PHI inherits all the PHI obligations.

## Operational concerns

- **Reliability.** Audit logging must not silently fail. A queue
  blocking, full disk, or auth failure on the log destination must
  surface immediately.
- **Latency.** Audit writes happen synchronously with the action; never
  block on a slow audit sink in production. Use a durable buffer.
- **Volume.** A busy clinical platform produces millions of audit
  events per day. Plan storage, indexing, query.
- **Access control.** Audit logs are themselves sensitive; access to
  them is itself audited.
- **Searchability.** A request "show me every access to patient X in
  the last year" must return in minutes, not days.

## Tooling

| Tool | Use |
|------|-----|
| Cloud-provider audit (CloudTrail, Cloud Audit Logs, Activity Log) | Substrate; export to SIEM |
| Splunk, Elastic, Sumo Logic, Datadog | SIEM / SOAR |
| AWS Security Lake, OCSF | Open Cybersecurity Schema Framework standardisation |
| Snowflake `ACCOUNT_USAGE.ACCESS_HISTORY` | Native warehouse access logging |
| Databricks system tables | Native lakehouse logging |
| HashiCorp Boundary / Teleport | Session-level audit for human SSH / DB access |

## Where to next

[Breach response](breach-response.md) — what to do when the audit logs
reveal something they shouldn't.
