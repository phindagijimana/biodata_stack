# Event-driven architectures

> A pattern where systems communicate by emitting and consuming events
> rather than calling each other directly. Common in modern operational
> healthcare stacks.

## What "event-driven" means

A system is event-driven when changes propagate through *events* on a
durable bus, not synchronous RPC calls.

A request-driven shape:

```
Lab system → POST /observation → EHR → updates record → returns 200
```

An event-driven shape:

```
Lab system → emit ObservationCreated → bus
EHR consumes → updates record
Audit service consumes → records
Research warehouse consumes → indexes
```

The producer doesn't know who's listening. New consumers can be added
without touching the producer.

## When event-driven wins

- Many consumers of the same event (audit + warehouse + ML + alerting).
- Loose coupling between teams.
- Producer doesn't need to wait for downstream processing.
- Event log doubles as an audit trail and a replay source.

When it doesn't:

- Strict request-response semantics (the caller needs the answer).
- A small system with one producer and one consumer.
- An organisation that can't operate Kafka / Pub/Sub / equivalent.

## Event-storming for biomedical workflows

A useful design exercise (Brandolini's
[Event Storming](https://www.eventstorming.com/)): put the team in a
room, list every event that matters in the domain, sequence them.

For a hospital admission:

- `PatientArrived`
- `EncounterStarted`
- `OrderPlaced`
- `OrderResultsAvailable`
- `MedicationOrdered`
- `MedicationAdministered`
- `EncounterEnded`
- `EncounterBilled`
- `PaymentReceived`

Each of these is a discrete event a downstream system can react to.
Most existing hospital integrations represent these as HL7v2 messages
(`ADT^A04`, `ORM^O01`, `ORU^R01`, `RDS^O13`, `ADT^A03`, `DFT^P03`); a
modern event-driven design uses FHIR Subscription / SubscriptionTopic
or a Kafka topic carrying FHIR resources.

## Event schemas

Every event has a schema. Pin it:

```json
{
  "event_id": "uuid",
  "event_type": "Observation.created",
  "event_time": "ISO 8601",
  "source": "system identifier",
  "schema_version": "1.0.0",
  "data": {...}
}
```

Use Avro / Protobuf with a schema registry to enforce. JSON Schema for
JSON events. Producer registers; consumer reads the same version.

## CDC — Change Data Capture

A specific event-driven pattern: capture row-level changes from a
source database and publish them as events. Implementations:

- **Native CDC.** Postgres `wal2json`, MySQL binlog, SQL Server CDC.
- **Debezium.** The open-source CDC framework on Kafka Connect.
- **Fivetran / Hightouch / Airbyte.** Managed CDC services.

For an EHR's source database, CDC is how you get a low-latency mirror
to your research warehouse without coupling to the EHR's app code.

## Idempotent consumers

Events are at-least-once. Consumers see duplicates. Cures:

- **Idempotency key** per event. Consumer dedups by key.
- **Idempotent business operations.** Re-applying the same event has
  no extra effect.
- **Transactional outbox.** Producer writes the event and the local DB
  update in the same transaction; a separate publisher reads the
  outbox.

## Replay

A great property of event-driven systems: re-run any consumer from a
historical position. Useful when:

- Consumer logic changes; recompute derived state.
- A new consumer is added; backfill from the bus.
- A bug corrupts downstream state; rebuild from the bus.

Topic retention must cover the replay window. Long-retention topics
(weeks, months) are common for clinical events.

## Biomedical-specific concerns

- **PHI on the bus.** The bus is PHI infrastructure. Encryption,
  access control, retention.
- **Audit-grade events.** Audit logging events themselves are
  emitted as events on a (separate) bus, with stronger guarantees.
- **Compliance with FHIR Subscriptions.** Subscriptions inherit the
  PHI scope of the resource type.

## Where to next

[MLOps overlap](mlops.md) — where the DE platform meets ML serving.
