# Real-time analytics

> The middle ground between streaming (event-by-event processing) and
> batch (nightly). Sub-minute freshness for queryable analytic
> dashboards.

## When real-time is needed

Most "real-time" requirements in biomedicine are over-stated. Genuine
needs:

- **ICU early-warning scores.** Sepsis prediction needs minute-latency.
- **Operational dashboards.** ED wait times, OR utilisation, bed
  occupancy.
- **Pharmacy / lab interruptions.** Stock-out alerts; critical-value
  callbacks.
- **Adverse-event surveillance.** During post-marketing safety
  monitoring (FAERS, EU-EVDAS).
- **Trial enrollment dashboards.** Where the screen is being checked
  daily.

Where it isn't needed (despite the request):

- Most research cohort builds.
- Most clinical-trial analytic deliverables.
- Most epidemiology.

For these, 24-hour batch is fine.

## The architectures

Three popular shapes:

### 1. Lambda — batch + streaming layers

```mermaid
flowchart LR
    S[Source] --> B[Batch layer]
    S --> ST[Streaming layer]
    B --> SV[Serving]
    ST --> SV
```

Marz & Warren (2015). Heavy operationally; two codebases doing the
same logic in two engines. Falling out of favour.

### 2. Kappa — streaming only

```mermaid
flowchart LR
    S[Source] --> K[Kafka]
    K --> ST[Streaming layer]
    ST --> SV[Serving + historical replay]
```

Kreps (2014). One codebase; replay from Kafka for historical recompute.
Requires a topic with long retention.

### 3. Modern lakehouse with incremental views

```mermaid
flowchart LR
    S[Source] --> K[Kafka]
    K --> IC[Iceberg / Delta]
    IC --> IV[Materialized views<br/>auto-refresh]
    IV --> SV[Serving]
```

Snowflake Dynamic Tables, Databricks Materialized Views,
[Materialize](https://materialize.com/), [RisingWave](https://risingwave.com/),
[ksqlDB](https://ksqldb.io/). Declarative SQL; the engine handles
incremental refresh.

## Serving layers for real-time

For dashboards: a low-latency OLAP store:

- [ClickHouse](https://clickhouse.com/) — single-digit-ms queries on
  big data.
- [Apache Druid](https://druid.apache.org/) — time-series and
  event-stream specialised.
- [Apache Pinot](https://pinot.apache.org/) — user-facing real-time
  analytics.
- [StarRocks](https://www.starrocks.io/), [Apache Doris](https://doris.apache.org/) —
  newer entrants.

For ML feature serving:

- [Feast](https://feast.dev/) — online + offline feature store.
- [Tecton](https://www.tecton.ai/) — managed Feast-derivative.
- [Featureform](https://featureform.com/).

## Latency budget

A 1-second end-to-end alert from "vitals taken at the bedside" to
"sepsis score on the screen" budgets:

- 200 ms scanner → middleware.
- 100 ms middleware → Kafka.
- 200 ms Kafka → Flink processing → score.
- 200 ms score → serving table.
- 300 ms serving table → dashboard render.

If any layer exceeds budget, the dashboard stalls. Profile end-to-end.

## Watermarks and late data

In a real-time analytic store, late data has to either:

- **Trigger re-aggregation.** Materialize / Snowflake Dynamic Tables
  handle this automatically.
- **Be dropped.** The fastest, sometimes incorrect.

For sepsis alerting, late data dropping is acceptable — the next
vital sign will trigger a new score. For an ICU billing dashboard,
late data must be re-aggregated.

## Compliance angle

Real-time PHI dashboards inherit all the obligations of static PHI
displays, with the extra wrinkle that:

- **Audit logging** must capture the real-time view too, not just
  batch queries.
- **Display masking** must work at the serving layer; column-level
  policies don't always propagate.
- **Stale-data risk** has clinical safety implications: a dashboard
  showing 30-second-old vitals during a code is worse than no
  dashboard. Bound the staleness with an SLO and a "data delayed"
  banner.

## Where to next

[Ingestion patterns](ingestion.md) — the upstream layer that feeds
both batch and real-time.
