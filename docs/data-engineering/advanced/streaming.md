# Streaming

> Continuous data: HL7v2 feeds, FHIR Subscriptions, wearable telemetry,
> ICU waveforms. The patterns that turn an endless event source into a
> queryable analytic store.

## Batch vs. streaming

- **Batch.** Process a finite set of records on a schedule. Latency:
  minutes to hours. Simple to reason about.
- **Streaming.** Process records as they arrive. Latency: milliseconds
  to seconds. State management is the hard part.

In biomedical settings, streaming is the right tool for:

- Real-time alerting on ICU waveforms (sepsis, deterioration scores).
- Hospital-wide HL7v2 routing (the interface engine).
- Continuous wearable ingestion at population scale.
- Adverse-event surveillance against a live EHR feed.

It is *not* the right tool for nightly cohort builds, monthly
warehouse refreshes, or one-shot research extracts.

## The streaming stack

| Layer | Tool |
|-------|------|
| Source | HL7v2 interface engine (Mirth, Rhapsody), FHIR Subscriptions, vendor SDK |
| Transport | Kafka, Kinesis, Pub/Sub, EventHubs |
| Processing | Flink, Spark Structured Streaming, ksqlDB, Materialize |
| Sink | Lakehouse (Iceberg / Delta), warehouse, OLAP store, alerts |

Kafka is the dominant transport. Flink is the dominant low-latency
processor.

## Time in streaming

The single hardest concept. Three times per event:

- **Event time** — when did it happen in the world.
- **Processing time** — when did your stream processor see it.
- **Ingestion time** — when did it land at the broker.

Events arrive *out of order* and *late*. A waveform packet from an ICU
bedside monitor may sit in a queue for 30 seconds before reaching your
processor; the next packet may overtake it.

Modern streaming engines handle this with **watermarks** — a declared
"we think we've seen all events up to time T". Late events trigger
re-aggregation or are dropped, depending on configuration.

Streaming 101 in two papers worth reading: Akidau et al. (2015),
[*The Dataflow Model*](https://research.google/pubs/pub43864/), and
[*Streaming 101 / 102*](https://www.oreilly.com/radar/the-world-beyond-batch-streaming-101/).

## Exactly-once delivery — yes and no

You will read "exactly-once delivery" everywhere. The honest version:

- A broker can guarantee at-least-once or at-most-once delivery, never
  truly exactly-once.
- A stream processor can give you exactly-once *processing semantics*
  by combining at-least-once delivery with idempotent or transactional
  writes downstream.

For biomedical pipelines, "exactly-once processing into an idempotent
sink" is the realistic goal. The combination of Flink + Iceberg or
Spark Structured Streaming + Delta achieves this.

## A worked example — HL7v2 ORU → silver Observation

```mermaid
flowchart LR
    A[HL7v2<br/>interface engine] --> K[Kafka topic<br/>hl7.oru]
    K --> F[Flink job<br/>parse + map to FHIR]
    F --> S[Iceberg silver<br/>observation_stream]
    F --> AL[Sepsis alert<br/>topic]
```

Properties:

- Kafka topic with 7-day retention; the bronze layer is implicit in the
  topic.
- Flink job is stateful per patient — it accumulates recent vitals to
  compute the sepsis score.
- Writes to Iceberg with exactly-once semantics; alert topic is
  consumed by a separate paging service.

The same Kafka topic is also consumed by:

- A batch dbt job that reads the silver Iceberg table for cohort builds.
- An ML inference service that subscribes to a derived feature stream.

The streaming and batch sides share the same gold tables. This is the
*Kappa* architecture (Kreps 2014,
[Questioning the Lambda Architecture](https://www.oreilly.com/radar/questioning-the-lambda-architecture/)).

## Operational concerns

- **Backpressure.** When the sink is slow, the processor has to either
  buffer (memory pressure) or block (latency).
- **State checkpointing.** Flink and Spark Structured Streaming persist
  state to durable storage; checkpoint cadence is a knob.
- **Replay.** When you change the processing logic, you need to replay
  from a Kafka offset; topic retention must cover the replay window.
- **Schema evolution.** Use Avro + Schema Registry (or Protobuf, or
  JSON Schema) so producers and consumers agree on shape.

## Biomedical-specific concerns

- **HL7v2 is `\r`-terminated.** Mirth Connect handles this; bespoke
  Kafka producers often get it wrong.
- **PHI in topics.** A Kafka topic containing PHI inherits the
  obligations. The interface engine usually lives inside the
  hospital's PHI zone.
- **Audit.** Streaming writes still need audit logging at the
  downstream-access boundary.
- **Retention.** Topic retention must respect minimum-retention
  obligations *and* respect right-to-withdraw delete obligations.

## Where to next

[dbt](dbt.md) — the transformation framework that pairs with batch
warehouse loads.
