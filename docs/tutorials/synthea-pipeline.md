# Synthea FHIR → OMOP pipeline

> Build a full ETL from FHIR R4 bundles to a subset of OMOP-CDM tables,
> in DuckDB, with idempotency, schema tests, and a manifest.

## What you build

Bronze → Silver → Gold (OMOP):

```
fixtures/synthea-tiny/*.json
    → bronze/  (raw NDJSON per resource type)
    → silver/  (typed Parquet per resource type)
    → gold/    (OMOP person, visit_occurrence, condition_occurrence,
                drug_exposure, measurement)
```

## Step 1 — bronze

Walk the directory; emit one NDJSON per resource type.

```python
import json
from pathlib import Path
from collections import defaultdict

def landing_bronze(src: Path, dst: Path):
    dst.mkdir(parents=True, exist_ok=True)
    files = defaultdict(list)
    for bundle_path in src.glob("*.json"):
        bundle = json.loads(bundle_path.read_text())
        for entry in bundle["entry"]:
            r = entry["resource"]
            files[r["resourceType"]].append(r)
    for rt, resources in files.items():
        out = dst / f"{rt}.ndjson"
        with out.open("w") as f:
            for r in resources:
                f.write(json.dumps(r) + "\n")
```

## Step 2 — silver: typed Parquet per resource

Use DuckDB to read NDJSON and emit Parquet with the columns you'll
need downstream.

```python
import duckdb
con = duckdb.connect()

con.execute("""
  COPY (
    SELECT
      id,
      gender,
      try_cast(birthDate AS DATE) AS birth_date,
      meta::JSON ->> 'lastUpdated' AS fhir_last_updated
    FROM read_json_auto('bronze/Patient.ndjson')
  )
  TO 'silver/patient.parquet' (FORMAT 'parquet');
""")

con.execute("""
  COPY (
    SELECT
      id,
      subject::JSON ->> 'reference' AS subject_ref,
      code::JSON -> 'coding' -> 0 ->> 'system' AS code_system,
      code::JSON -> 'coding' -> 0 ->> 'code'   AS code,
      code::JSON -> 'coding' -> 0 ->> 'display' AS code_display,
      try_cast(onsetDateTime AS TIMESTAMP) AS onset_datetime,
      meta::JSON ->> 'lastUpdated' AS fhir_last_updated
    FROM read_json_auto('bronze/Condition.ndjson')
  )
  TO 'silver/condition.parquet' (FORMAT 'parquet');
""")
```

Similarly for Observation, MedicationRequest, Encounter.

## Step 3 — gold: OMOP shape

For each FHIR resource, produce the corresponding OMOP rows.

`person`:

```sql
COPY (
  SELECT
    md5(concat('synthea|', id)) AS person_id,
    CASE gender WHEN 'female' THEN 8532
                WHEN 'male' THEN 8507
                ELSE 0 END AS gender_concept_id,
    EXTRACT(YEAR FROM birth_date) AS year_of_birth,
    EXTRACT(MONTH FROM birth_date) AS month_of_birth,
    EXTRACT(DAY FROM birth_date) AS day_of_birth,
    id AS person_source_value
  FROM read_parquet('silver/patient.parquet')
)
TO 'gold/person.parquet' (FORMAT 'parquet');
```

`condition_occurrence`:

```sql
COPY (
  SELECT
    md5(concat('synthea|condition|', c.id)) AS condition_occurrence_id,
    md5(concat('synthea|', regexp_extract(c.subject_ref, '/([^/]+)$', 1))) AS person_id,
    /* SNOMED code → OHDSI concept_id via cross-map; here, naive */
    0 AS condition_concept_id,
    CAST(c.onset_datetime AS DATE) AS condition_start_date,
    c.code AS condition_source_value
  FROM read_parquet('silver/condition.parquet') c
)
TO 'gold/condition_occurrence.parquet' (FORMAT 'parquet');
```

In a real ETL, `condition_concept_id` is populated via the OHDSI
vocabulary table (`concept` joined on source code). The naive `0` here
is what you'd see before vocabulary mapping.

## Step 4 — manifest

```python
import hashlib, json
from datetime import datetime

def file_sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

manifest = {
    "pipeline": "synthea_to_omop",
    "pipeline_version": "0.1.0",
    "git_sha": "...",
    "ran_at_utc": datetime.utcnow().isoformat() + "Z",
    "inputs": {
        "fixture": "fixtures/synthea-tiny",
        "bundle_count": 10,
    },
    "outputs": {
        "person.parquet": {
            "sha256": file_sha("gold/person.parquet"),
            "rows": 10,
        },
        "condition_occurrence.parquet": {
            "sha256": file_sha("gold/condition_occurrence.parquet"),
            "rows": 247,
        },
    },
}
Path("gold/_manifest.json").write_text(json.dumps(manifest, indent=2))
```

## Step 5 — idempotent re-run

Check the manifest on entry; skip if inputs unchanged.

```python
def is_fresh(input_dir: Path, manifest_path: Path) -> bool:
    if not manifest_path.exists():
        return False
    m = json.loads(manifest_path.read_text())
    input_files = sorted(input_dir.glob("*.json"))
    current_count = len(input_files)
    return m["inputs"]["bundle_count"] == current_count
```

Real-world idempotency checks file hashes, not counts. The
[concepts in depth chapter](../data-engineering/concepts.md) goes
deeper.

## Step 6 — schema tests

```python
import pyarrow.parquet as pq
import pyarrow as pa

t = pq.read_table("gold/person.parquet")
assert t.schema.field("person_id").type == pa.string()
assert t.schema.field("year_of_birth").type in (pa.int64(), pa.int32(), pa.float64())
assert t.num_rows > 0
```

Or use [pandera](https://pandera.readthedocs.io/),
[Great Expectations](https://greatexpectations.io/), or dbt-tests.

## Step 7 — wire it into a DAG

The above steps form a 5-node DAG:

```mermaid
flowchart LR
    A[bronze] --> B[silver]
    B --> C[gold]
    C --> D[manifest]
    C --> E[tests]
```

Wrap in Snakemake / Dagster / Prefect / a shell script with proper
exit codes — pick your orchestrator. See
[Tooling landscape](../data-engineering/tooling.md).

## What's missing for production

This tutorial demonstrates the shape. For production you'd add:

- Real OHDSI vocabulary mapping (concept_id ≠ 0).
- Incremental ingestion (only process changed bundles).
- Full DataQualityDashboard run on the gold OMOP.
- Audit logging.
- PHI allow-list test (Synthea has no PHI; on real data this matters).
- Container packaging.

## Where to next

[GWAS in miniature](gwas-mini.md) — a tutorial on the genomics side.
