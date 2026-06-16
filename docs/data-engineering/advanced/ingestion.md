# Ingestion patterns

> The work of getting data *in*. The pipeline starts here, and so do
> many of its bugs.

## Sources, taxonomised

Biomedical ingestion sources fall into a few patterns:

| Pattern | Examples | Typical pull mode |
|---------|----------|--------------------|
| **REST API with paging** | FHIR, ClinicalTrials.gov, OpenFDA | Loop + cursor |
| **REST API with async export** | FHIR Bulk, Synapse | Trigger + poll + collect |
| **HL7v2 stream** | Hospital interface engine | TCP / MLLP listener or Kafka |
| **Database CDC** | EHR vendor's source DB | Debezium / Fivetran / native CDC |
| **SFTP drop** | Trial CROs, payer extracts | Cron + scan |
| **S3 / GCS bucket** | Imaging cores, biobanks | Event notification + pull |
| **Webhook push** | Wearable vendors, REDCap | HTTP receiver + queue |
| **Manual upload** | Investigator-curated spreadsheets | Form + UI + validation |

A senior platform supports several of these; a junior platform often
supports one well and the rest as one-off scripts.

## The bronze layer's job

Bronze is the landing zone. Its only job: write down what came in,
losslessly, with provenance metadata, immutably.

Bronze record shape:

```json
{
  "ingest_time": "2026-06-16T14:02:11Z",
  "source_system": "epic-fhir-prod",
  "source_url": "https://fhir.example/Patient/abc",
  "request_hash": "...",
  "response_status": 200,
  "response_headers": {...},
  "payload": {...}
}
```

Properties:

- Append-only.
- Each record is self-describing.
- The original payload is preserved exactly; no transforms.
- Bronze files are immutable; updates create new files.

Bronze is the layer you can rebuild silver and gold from. Lose bronze
and you've lost the artefact of evidence.

## Idempotency at ingest

A pull that retries must not duplicate rows downstream. Patterns:

- **Cursor / watermark.** "Pull all records modified since last
  watermark"; advance the watermark only after successful write.
- **Content-addressed deduplication.** Hash the payload; reject
  duplicates.
- **Unique-key upserts.** Bronze keyed on `(source, source_id,
  source_version)`; second insert is a no-op.

For FHIR Bulk, `_since` is the watermark; for Kafka, the consumer
offset; for SFTP drops, the filename (assumed unique).

## Backfills at ingest

A reliable ingest supports re-pulling a historical window. Patterns:

- **Reset the watermark** and re-pull; idempotent layer below dedups.
- **Targeted re-pull** by date range or ID range.
- **Side-load.** Manually deposited bronze files for a one-off recovery.

A pull that can't be replayed is a fragile pull.

## Schema discovery at ingest

When the source schema can change (FHIR profile drift, a new field on
a vendor API), ingest needs to handle it gracefully:

- **Schema-on-read.** Bronze accepts whatever JSON; silver layer
  surfaces the schema change.
- **Schema registry.** Avro / Protobuf / JSON Schema with explicit
  versions; producer must register the new shape before sending.
- **Tolerant parsers.** Unknown fields preserved into a `raw` column
  or a `meta` JSON; not dropped.

In practice, schema-on-read at bronze + schema-on-write at silver is
the most workable compromise: bronze tolerates anything, silver
validates against a contract, schema drift becomes a build-time
failure in silver.

## Validation at ingest

Validate at the *boundary* — bronze-write or silver-load:

- **Structural.** Parses as JSON. Required fields present.
- **Semantic.** Identifiers conform to expected pattern. Codes draw
  from expected vocabularies.
- **Cross-record.** No duplicate identifiers within this pull.

Failed records go to a quarantine table, not silently dropped. See
[Data quality](data-quality.md).

## Throttling and politeness

A research warehouse pulling FHIR from a clinical EHR can DoS the
upstream if it doesn't throttle. Sane defaults:

- 1–10 concurrent connections.
- Exponential backoff on 429 / 503.
- Respect any `Retry-After` header.
- Off-hours bulk windows (overnight).
- A negotiated rate-limit with the upstream operator.

For Bulk Data, the spec includes back-pressure (the polling URL says
"still preparing"). Respect it.

## The "manual upload" trap

Investigators love spreadsheets. A "just let me upload this CSV"
ingest is a common request and a common bug source.

Sane shape:

- Schema-validated upload form (column names, types, allowed values).
- Server-side validation before acceptance.
- Reject on first error with a downloadable error report.
- Audit-logged: who uploaded what, when.
- Provenance preserved: the original CSV is bronze.

[Redivis](https://redivis.com/), [Synapse](https://www.synapse.org/),
[REDCap Data Imports](https://projectredcap.org/) are mature platforms
for this.

## Where to next

[Event-driven architectures](event-driven.md) — the asynchronous shape
for non-pull ingestion.
