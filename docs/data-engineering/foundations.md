# Foundations

## 1.1 What biomedical data engineering actually is

A **biomedical data engineer** builds and operates the systems that
move, transform, store, and serve biomedical data so that downstream
consumers — clinicians, biostatisticians, ML systems, regulators —
can rely on it. The output of a data engineer is not an analysis or a
model; it's *infrastructure that other people use*.

Three roles, frequently confused:

- **Biostatistician / data scientist** — asks questions of data;
  produces estimands, models, reports.
- **ML / AI engineer** — productionises models; lives at the boundary
  of research and serving.
- **Data engineer** — owns the pipelines that produce the data the
  other two consume. If their pipeline is down, nobody else works.

If you write code that takes FHIR resources from an EHR, transforms them
into OMOP-CDM tables, ships those to a research warehouse, and emits
audit-grade logs to a compliance team — congratulations, you're doing
biomedical data engineering. The "data" is conditions, drugs, labs, and
encounters; the "consumers" are eventually a clinical study, a registry,
or a model.

## 1.2 What "production-grade" means in biomedicine

A biomedical pipeline is **production-grade** when it satisfies, roughly,
these eight properties — six generic, two biomedical-specific:

The generic six (also in [NeuroStack](https://phindagijimana.github.io/neuro_stack/data-engineering/foundations/)):

- **Correct** — outputs match the contract you advertised.
- **Idempotent** — running it twice with the same inputs gives the
  same outputs and no side effects.
- **Observable** — when something goes wrong you can find out *what*,
  *where*, *when*, and ideally *why* without re-running the pipeline.
- **Recoverable** — a failed run can be resumed from the point of
  failure without redoing finished work.
- **Documented** — a new teammate can run it without paging you.
- **Tested** — changes are validated automatically before they hit
  production.

The biomedical-specific two:

- **Auditable.** Every read, transform, and emission of patient data
  produces a tamper-evident record. HIPAA's
  [§164.312(b)](https://www.ecfr.gov/current/title-45/section-164.312#p-164.312(b))
  audit-controls standard and the equivalent under GDPR Article 32 make
  this not-optional. See [Privacy / Audit logging](../privacy/audit-logging.md).
- **PHI-aware.** The pipeline knows which fields are identifiers, applies
  the right de-identification at the right boundary, and refuses to
  send identifiers to downstream zones not approved for them. The
  [Data contracts](advanced/data-contracts.md) and
  [Security & governance](advanced/security.md) chapters expand the
  pattern.

Most scientific pipelines satisfy *some* of these. A SQL extract that
already produces deterministic Parquet and logs row counts has
idempotency and partial observability. The rest of this section is
mostly about closing the remaining gaps.

!!! tip "Self-check"
    Pick your current pipeline. Score it 0–5 on each of the eight
    properties. Pillars scoring 0 or 1 are where the next milestone of
    work should go. Two scoring 0 is fine; six scoring 2 is fine; a
    pipeline scoring 0 on *Auditable* in production is a compliance
    incident.

## 1.3 Where biomedical data engineering differs from generic data engineering

Most of the senior-DE syllabus from Kleppmann or Reis-and-Housley
applies unchanged. The places it differs are worth flagging up front
because they catch newcomers:

- **No "just delete a row".** In a regulated dataset, deletes are
  audited events. You typically write a tombstone and a reason, not
  remove the row.
- **Identifiers are PHI.** "Just hashing the MRN" is not
  de-identification. See [HIPAA](../privacy/hipaa.md) and
  [De-identification techniques](../privacy/deidentification.md).
- **Cross-jurisdiction data movement is a legal event.** GDPR Article
  46, Schrems II, and Chinese PIPL all impose constraints. A "move this
  table to the cloud" decision can require legal sign-off.
- **The data has external consumers you don't see.** Regulators, IRBs,
  vendors of consented research apps, payers. They have audit rights
  even though they're not on Slack.
- **Reproducibility is *required*, not aspirational.** A paper
  published off your warehouse will be defended against re-analysis
  five years later. The pipeline that produced its data must be
  re-runnable.

## Where to next

[The DAG mental model](dag.md) — the abstraction every workflow tool
uses under the hood.
