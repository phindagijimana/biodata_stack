# Catalogs & lineage

> The map of "what tables exist, who owns them, and what depends on
> what". Indispensable past a dozen pipelines.

## What a catalog does

A modern data catalog answers, for any dataset in the platform:

- **Description.** What is it for; who is it for.
- **Schema.** Columns, types, freshness, sample values.
- **Ownership.** Team, on-call, business owner.
- **Lineage.** What pipelines and tables produced it; what depends on
  it.
- **Quality.** Latest test results, freshness, anomalies.
- **Access.** Who can read; under what authority.
- **Use.** Which dashboards, ML models, downstream tables consume it.

Without a catalog at scale, every question above becomes a Slack
question.

## Tools

| Tool | Strength |
|------|----------|
| [DataHub](https://datahubproject.io/) | Open-source, broad connector catalog |
| [OpenMetadata](https://open-metadata.org/) | Open-source, newer, opinionated |
| [Atlan](https://atlan.com/), [Collibra](https://www.collibra.com/), [Alation](https://www.alation.com/) | Commercial; broader governance features |
| [Unity Catalog](https://www.databricks.com/product/unity-catalog) | Databricks-native; now open-source |
| [Apache Polaris](https://polaris.apache.org/) | Iceberg REST catalog reference impl |
| [Marquez](https://marquezproject.ai/) | OpenLineage backend |
| [OHDSI ATLAS](https://atlas.ohdsi.org/) | OMOP-specific concept-set / cohort catalog |

For a 2026 biomedical platform: Unity Catalog or Polaris as the
*table* catalog (Iceberg / Delta tables, IAM-aware); DataHub or
OpenMetadata as the *human* catalog (docs, ownership, lineage browsing).
ATLAS as the *cohort* catalog.

## OpenLineage

[OpenLineage](https://openlineage.io/) is the cross-tool lineage
standard. Airflow, dbt, Spark, Flink emit OpenLineage events; backends
like Marquez aggregate them into a unified graph.

A lineage event captures:

- The job run (id, time, status).
- Inputs (datasets, versions).
- Outputs (datasets, versions).
- Run-time facets (schema, statistics, run parameters).

End-to-end lineage from a CSV upload through Spark, dbt, into a
dashboard becomes possible with OpenLineage instrumentation at each
stage.

## Why lineage matters in biomedicine

- **Reproducibility.** A published figure traces back to the source
  FHIR bundle through every transform. The bundle version is the
  artefact of evidence.
- **Impact analysis.** "If we change this silver model, who breaks?"
- **Compliance.** "Show me every system this patient's data flowed
  through" is an answerable question when lineage is captured.
- **Right-to-withdraw cascading.** A withdrawn patient's data needs to
  be deleted from every derived table. Lineage tells you what those
  are.
- **DUA scoping.** A DUA limits use to specific downstream studies;
  lineage proves no other study consumed the data.

## Ownership

Every dataset has exactly one owning team. Multi-team ownership
becomes nobody's responsibility.

A useful convention: in the catalog, every dataset has a
`responsible_owner` (team email) and a `business_owner` (sometimes a
scientific PI). The responsible owner is the on-call for technical
issues; the business owner approves scope changes.

## Catalog as governance

When the catalog holds the ground truth, the right thing to ask is:

- "Who has read access to this dataset?" → catalog tells you.
- "Which dashboards depend on this column?" → catalog tells you.
- "Is this dataset's freshness within SLO?" → catalog shows it.

Catalogs without governance integration become wikis. Governance
without catalog integration becomes spreadsheets. Together they're the
nervous system of a senior platform.

## Maintenance

A catalog with stale metadata is worse than no catalog (it lies). The
ergonomic shape:

- **Schema** auto-populated from the source.
- **Lineage** auto-populated from OpenLineage events.
- **Quality** auto-populated from the DQ tool.
- **Description, ownership, business context** authored by humans, in
  PR-reviewed YAML stored next to the model (e.g., dbt model `.yml`).

That way the human-authored fields are version-controlled and the
auto-populated fields are always fresh.

## Where to next

[Real-time analytics](real-time.md) — when the catalog has to surface
near-real-time tables.
