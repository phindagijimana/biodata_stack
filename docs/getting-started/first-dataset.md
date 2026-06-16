# 2. Your first FHIR / OMOP dataset

## What FHIR is, in 60 seconds

**FHIR** — Fast Healthcare Interoperability Resources — is the modern HL7
standard for exchanging healthcare data over HTTP. The current normative
release is [R4](https://hl7.org/fhir/R4/) (2019); R5 is published but R4 is
still the production target for most US implementations because of the
[USCDI](https://www.healthit.gov/isa/united-states-core-data-interoperability-uscdi)
/ ONC Cures Act rules.

A FHIR dataset is a collection of **resources** — `Patient`, `Encounter`,
`Condition`, `Observation`, `MedicationRequest`, etc. — each represented as
a JSON document with a stable `id` and typed `reference` fields that link
to other resources. A `Bundle` is a transport envelope that wraps many
resources for one shipment.

Synthea outputs one FHIR R4 bundle per simulated patient.

## Look at one patient

```python
import json
from pathlib import Path

bundle_path = next(Path("fixtures/synthea-tiny").glob("*.json"))
bundle = json.loads(bundle_path.read_text())

print(f"resources in bundle: {len(bundle['entry'])}")
resource_types = {e["resource"]["resourceType"] for e in bundle["entry"]}
print(f"resource types: {sorted(resource_types)}")
```

A real Synthea bundle for one patient typically has 100–2,000 resources.
Most are `Observation` (vital signs, lab results), `Encounter` (visits), and
`Claim`. The actual patient demographics live in a single `Patient`
resource.

## Pull the Patient

```python
patient = next(
    e["resource"]
    for e in bundle["entry"]
    if e["resource"]["resourceType"] == "Patient"
)

print(patient["id"])
print(patient["gender"], patient["birthDate"])
print(patient["name"][0])
```

Notice:

- `id` is a UUID, not a medical record number. References from other
  resources use `Patient/<id>`.
- `gender` is FHIR-coded (`male`, `female`, `other`, `unknown`).
- `birthDate` is ISO 8601, possibly with reduced precision (`1953-04`).
- `name` is a list. A real patient may have legal name + preferred name +
  former name. Don't assume `name[0]` is the right one for display.

## Pull all conditions for this patient

```python
conditions = [
    e["resource"]
    for e in bundle["entry"]
    if e["resource"]["resourceType"] == "Condition"
]
for c in conditions[:5]:
    coding = c["code"]["coding"][0]
    print(coding["system"], coding["code"], coding["display"])
```

Each `Condition.code` is a CodeableConcept — a list of codings, each from a
controlled vocabulary identified by its `system` URL. Synthea uses
SNOMED CT (`http://snomed.info/sct`); a real EHR may emit SNOMED, ICD-10-CM,
or both for the same condition.

!!! warning "Don't conflate codes across systems"
    `44054006` in SNOMED is diabetes mellitus type 2. `E11.9` in ICD-10-CM
    is also diabetes mellitus type 2 without complications. They are not
    the same string. Always carry the `system` alongside the `code` — see
    [Identifiers & linkage](../fundamentals/identifiers.md) and
    [Controlled terminologies](../fundamentals/terminologies.md).

## Where OMOP fits

[OMOP-CDM](https://ohdsi.github.io/CommonDataModel/) is the
**Observational Medical Outcomes Partnership Common Data Model**. Where
FHIR is a transport / exchange standard, OMOP is a *storage* standard —
a fixed relational schema with tables like `person`, `visit_occurrence`,
`condition_occurrence`, `drug_exposure`, all keyed against an OHDSI
vocabulary that maps source codes (SNOMED, ICD-10-CM, RxNorm, …) into a
unified `concept_id` space.

A common production pattern is:

```
FHIR (exchange)  ──►  Bronze lake  ──►  OMOP (analytic)
```

That's the pattern the [first pipeline](first-pipeline.md) chapter
demonstrates: FHIR JSON → tidy Parquet shaped like the OMOP `person` and
`condition_occurrence` tables (with simplified vocabulary handling so you
can see the structure without booting Postgres).

## Where to next

[Your first pipeline](first-pipeline.md) — turn the bundle into Parquet.
