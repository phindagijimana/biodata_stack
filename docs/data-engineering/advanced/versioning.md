# Versioning everything

> The principle: any artefact a downstream consumer sees has a version
> they can reference. The practice: a manifest per output, and a
> discipline of never overwriting silently.

## What gets versioned

For a biomedical pipeline:

- **Code** — git SHA.
- **Container image** — tag + digest (`@sha256:...`).
- **Configuration** — file hash, version string.
- **Dataset** — bronze export date, dataset version, snapshot ID.
- **Vocabulary** — OHDSI / SNOMED / RxNorm release.
- **Cohort definition** — concept-set hash from ATLAS.
- **Pipeline run** — the orchestrator's run ID.
- **Outputs** — file SHA-256, row count, schema version.

Each of these lives in a manifest emitted with the output.

## Why bare timestamps aren't enough

"This was run on 2024-06-15" doesn't tell you:

- Which code SHA produced it.
- Which vocabulary it used.
- Whether the inputs were the same as another 2024-06-15 run.

A timestamp is metadata; a hash is identity. You want both.

## The manifest revisited

From the [Getting started / first pipeline](../../getting-started/first-pipeline.md)
chapter, expanded:

```json
{
  "pipeline": "synthea_to_omop",
  "pipeline_version": "0.4.2",
  "run_id": "dagster-runs/abc-123",
  "git_sha": "f3a9c7b",
  "container_digest": "sha256:1d4e...",
  "ran_at_utc": "2026-06-16T14:02:11Z",
  "config": {"hash": "9f1c...", "version": "v2"},
  "inputs": {
    "bronze_export_date": "2026-06-15",
    "bronze_manifest_hash": "ab12...",
    "vocabulary_version": "v5.0-2024-11-15",
    "concept_set_hash": "ce4d..."
  },
  "outputs": {
    "person.parquet": {"rows": 12345, "sha256": "..."},
    "condition_occurrence.parquet": {"rows": 543210, "sha256": "..."}
  }
}
```

That blob is the lineage atom. From it, anyone six months from now can
re-run the pipeline byte-identically.

## Dataset versioning patterns

- **Time-partitioned with a release name.** `bronze/v=2026-06-15/`.
  Immutable per release.
- **Snapshot via Iceberg / Delta.** `SELECT ... FROM gold.cohort FOR
  VERSION AS OF 142`. Time travel.
- **DataLad / git-annex.** Git-style versioning of large research
  datasets. Common in neuroimaging.
- **Synapse / Redivis / Zenodo.** Versioned dataset publication
  platforms.
- **dbt snapshots.** SCD type 2 baked into dbt for any source.

## Schema versioning

A schema change is a versioned event. Backward-compatible (add
nullable column) is a minor; backward-incompatible (drop column,
change type, rename) is a major.

Codify in your data contracts (see [Data contracts](data-contracts.md)).
Bump versions; document deprecations; give consumers a migration
window.

## Vocabulary versioning is special

A SNOMED CT release is a versioned event. The mapping from source
codes to OMOP `concept_id` changes with each release. A re-run against
a new vocabulary may quietly change cohort counts.

Defenses:

- Pin the vocabulary version per pipeline run; store in the manifest.
- Make vocabulary upgrade an explicit decision, with a re-baselining
  step.
- Annotate cohort definitions with the vocabulary version they were
  authored against.

The OHDSI Vocabulary is downloadable from [Athena](https://athena.ohdsi.org/);
keep a versioned mirror.

## Cohort definition versioning

A cohort is a definition (concept-sets + temporal logic) and an
instantiation (the actual rows). The definition can change; the
instantiation must be tied to the definition version.

[ATLAS](https://atlas.ohdsi.org/) and [Capr](https://github.com/OHDSI/Capr)
support exporting concept-sets as content-addressed JSON. Hash the JSON;
the cohort is "v3 of concept-set hash abc against vocab release
v5.0-2024-11-15 against database snapshot 2026-06-15".

## Manifest as the audit artefact

Every claim about your data in a publication or a regulatory
submission should reduce to a manifest reference. "Cohort gold version
2026-06-15 (manifest hash xyz) was queried for the analysis." A
reviewer who wants to check can re-run the pipeline against the same
inputs and verify the outputs match.

This is reproducibility as engineering, not aspiration.

## Where to next

[Networking essentials](networking.md) — the layer below all of this.
