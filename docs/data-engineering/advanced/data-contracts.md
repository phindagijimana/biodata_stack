# Data contracts

> A schema + semantics commitment between a producer and a consumer.
> The single highest-leverage governance pattern in 2026.

## The problem

A typical biomedical data flow:

```
EHR vendor → HL7v2 / FHIR → interface engine → bronze → silver → gold → ML model
```

Every arrow is a potential breakage. The EHR releases a software
update; one of its fields starts emitting `null` where it used to emit
`""`. Six weeks later, downstream cohort counts drift; six months
later, an ML model's calibration silently degrades.

The team that wrote the upstream change had no way to know which
downstream consumers depended on the field. The team that owns the
downstream consumer had no way to know the upstream had changed.

A *data contract* makes that dependency machine-checkable.

## What a contract is

A data contract is, at minimum:

- The **schema** of a dataset (columns, types, nullability).
- The **semantics** of each column (units, allowed values, business
  rules).
- The **freshness SLO** ("updated within 24 h, 99% of weeks").
- The **owner** (who to page if it breaks).
- The **change policy** (how a breaking change is announced).

Stored as YAML or JSON Schema, version-controlled in git, enforced by
both producer (at write) and consumer (at read).

## A minimal contract

```yaml
# contracts/silver_condition.yaml
dataset: silver_condition
owner: data-platform@example
freshness_sla_hours: 24
schema:
  - name: id
    type: string
    nullable: false
    description: FHIR Condition.id
  - name: subject_ref
    type: string
    nullable: false
    pattern: "^Patient/.+$"
  - name: code
    type: string
    nullable: false
  - name: code_system
    type: string
    nullable: false
    allowed_values:
      - http://snomed.info/sct
      - http://hl7.org/fhir/sid/icd-10-cm
  - name: onset_date
    type: date
    nullable: true
  - name: fhir_last_updated
    type: timestamp
    nullable: false
policies:
  phi:
    contains_phi: false
    pii_columns: []
  retention_days: 1825
breaking_changes_require_pr: true
```

## How it's enforced

- **At write time.** The producing job validates its output against the
  contract; non-conformant rows are rejected (or quarantined).
- **At read time.** The consumer validates the contract is still
  current; the read fails if the contract was breaking-changed.
- **In CI.** A PR that changes the contract triggers a review by every
  consumer team. A PR that changes the producer without updating the
  contract fails CI.

Implementations: [Apache Iceberg's schema](https://iceberg.apache.org/docs/latest/schemas/),
[dbt contracts](https://docs.getdbt.com/docs/collaborate/govern/model-contracts),
[Soda contracts](https://docs.soda.io/soda/data-contracts.html),
[Schemata](https://github.com/ananthdurai/schemata), [data-diff](https://www.datafold.com/),
[Open Data Contract Specification](https://opendatacontract.com/).

## Biomedical-specific clauses

A biomedical data contract benefits from additional clauses generic
data-product contracts don't need:

- **PHI declaration.** Does this dataset contain PHI? If so, under
  what authority (DUA, IRB approval, Safe Harbor, Expert
  Determination)? See [Safe Harbor vs Expert Determination](../../privacy/safe-harbor-expert-determination.md).
- **Vocabulary version.** Which SNOMED CT / RxNorm / ICD-10-CM
  release does this dataset's coded fields conform to?
- **Source dataset / IRB approval reference.** Audit-grade reference
  back to the source authority.
- **Retention.** Required minimum (HIPAA 6-year audit-control
  retention) and required maximum (DUA expiration, withdrawal
  obligations).
- **Allowed consumers.** A specific list of downstream pipelines or
  studies authorised to read.

## When breaking changes are required

Sometimes the upstream legitimately changes shape — FHIR R5
deprecates a field, a vocabulary release renames a concept. The
breaking-change protocol:

1. PR to the contract with the new version.
2. Notification to all listed consumers; deadline given.
3. Producer emits *both* old and new shapes during the transition.
4. Consumers migrate; readers stop reading the old shape.
5. Producer stops emitting the old shape after the deadline.

This sounds heavyweight. It's lighter than a 03:00 page caused by an
unannounced schema change.

## Where to next

[Security & governance](security.md) — the layer above contracts that
covers access control and audit.
