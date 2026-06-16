# FHIR (R4 / R5)

> The modern HL7 standard for exchanging healthcare data over HTTP.
> If you're writing a clinical API in 2026, you're writing FHIR.

## What FHIR is

[FHIR](https://hl7.org/fhir/) — Fast Healthcare Interoperability
Resources — is HL7's modern interoperability standard.

- First DSTU release: 2014.
- Current normative release: **R4** (2019,
  [R4 spec](https://hl7.org/fhir/R4/)).
- R5 published 2023, R6 in ballot. Most US production work is on R4.

FHIR's model:

- **Resources.** Domain objects (`Patient`, `Encounter`, `Observation`,
  `Condition`, `MedicationRequest`, `DiagnosticReport`, …). Currently
  ~150 resource types.
- **JSON representation.** XML also exists but JSON dominates.
- **REST API.** `GET /Patient/123`, `POST /Observation`, `GET
  /Observation?subject=Patient/123&category=vital-signs`.
- **References.** Resources point to each other by typed URL
  (`Patient/123`, `Observation/abc`).
- **Bundles.** Transport envelopes for multiple resources.

## A minimal Patient

```json
{
  "resourceType": "Patient",
  "id": "p-001",
  "identifier": [
    {"system": "urn:oid:1.2.36.146.595.217.0.1", "value": "12345"}
  ],
  "active": true,
  "name": [{"family": "Doe", "given": ["Jane", "M"]}],
  "gender": "female",
  "birthDate": "1953-11-04"
}
```

Note:

- `id` is server-assigned (string, 1-64 chars).
- `identifier` is the *natural* key (MRN, SSN, …). `system` is a URI
  identifying the issuer.
- `gender` is constrained to a fixed valueset
  (`male | female | other | unknown`). Administrative gender, not
  clinical sex.
- `birthDate` supports reduced precision (`1953`, `1953-11`,
  `1953-11-04`).

## CodeableConcepts and Quantities

A condition's diagnosis code:

```json
"code": {
  "coding": [
    {"system": "http://snomed.info/sct", "code": "44054006",
     "display": "Diabetes mellitus type 2"},
    {"system": "http://hl7.org/fhir/sid/icd-10-cm", "code": "E11.9",
     "display": "Type 2 diabetes mellitus without complications"}
  ],
  "text": "Type 2 diabetes"
}
```

A lab result:

```json
"valueQuantity": {
  "value": 6.8, "unit": "%", "system": "http://unitsofmeasure.org",
  "code": "%"
}
```

The `system` URL for units is UCUM; you can compute over UCUM units
programmatically (most libraries can convert `mg/dL` ↔ `mmol/L`).

## Profiles and implementation guides

A *Profile* constrains a resource for a specific use case — required
fields, allowed code systems, cardinality. An *Implementation Guide* (IG)
bundles profiles + examples + capability statements for a domain.

You'll meet:

- [**US Core**](https://www.hl7.org/fhir/us/core/) — the US baseline,
  aligned with USCDI. Required by the ONC Cures Act.
- [**SMART on FHIR**](https://docs.smarthealthit.org/) — OAuth2-based
  app launch within an EHR.
- [**Bulk Data Access (Flat FHIR)**](https://hl7.org/fhir/uv/bulkdata/) —
  asynchronous export of large patient cohorts as NDJSON.
- [**International Patient Summary**](https://hl7.org/fhir/uv/ips/) —
  the EU/IHE summary record.
- Domain IGs: Genomics, mCODE (cancer), Imaging (FHIRcast), CARIN BB
  (claims), Da Vinci (payor).

## Bulk Data Access

The Bulk Data spec is how you pull a cohort out of an EHR or HIE without
making 10 million single GETs. Flow:

```mermaid
sequenceDiagram
    Client->>Server: POST $export (Group/all-patients)
    Server-->>Client: 202 Accepted + polling URL
    Note right of Server: server prepares NDJSON files
    Client->>Server: GET polling URL
    Server-->>Client: 200 with file URLs (NDJSON, per resource type)
    Client->>S3: GET each NDJSON
```

You end up with a directory like:

```
export/
├── Patient.ndjson
├── Encounter.ndjson
├── Condition.ndjson
├── Observation.ndjson
└── ...
```

This is the right ingest pattern for a research warehouse.

## Versioning and history

Every FHIR server tracks resource versions. `GET /Patient/123/_history`
returns the version history; `GET /Patient/123/_history/2` returns
version 2. The `meta.versionId` and `meta.lastUpdated` fields on every
resource carry the version stamp.

For analytic stores, you typically either:

- Take a snapshot via Bulk Data Export, and rely on the source
  server's history if you need point-in-time.
- Subscribe via [FHIR Subscriptions](https://hl7.org/fhir/R4/subscription.html)
  / R5 SubscriptionTopic, and apply changes incrementally with
  full audit history.

The [SCD type 2 pattern](../data-engineering/advanced/data-modeling.md)
in the data modeling chapter shows how to land FHIR history into a
relational warehouse.

## Common traps

- **R4 vs. R5.** A `Subscription` in R4 is not the same shape as R5; a
  `MedicationRequest` differs in subtle ways. Pin the FHIR version per
  feed.
- **Trailing whitespace.** Some servers emit `gender` as `"female "`
  with a trailing space. Validators flag it; tolerant clients accept
  it; pipelines mis-bucket on it.
- **Reference resolution.** `subject: {reference: "Patient/123"}` is
  literal; `subject: {identifier: {...}}` is logical. The latter
  requires a separate lookup.
- **`Bundle` vs. transaction `Bundle`.** A search-result `Bundle` is
  not the same as a transaction `Bundle` posted back to commit
  multiple resources atomically.
- **`extension` everywhere.** US Core requires `us-core-race` and
  `us-core-ethnicity` as extensions, not first-class fields. Generic
  parsers miss them.
- **`_history` is not always available.** Some servers expose only
  current state. Don't assume history.

## Tooling

| Tool | Use |
|------|-----|
| [HAPI FHIR](https://hapifhir.io/) | Reference Java server + clients |
| [FHIR® Specification](https://hl7.org/fhir/R4/) | The spec itself |
| [Inferno](https://inferno.healthit.gov/) | ONC Cures-Act conformance testing |
| [fhir.resources](https://pypi.org/project/fhir.resources/) | Python pydantic models |
| [Pathling](https://pathling.csiro.au/) | Spark-based FHIR analytics |
| [FHIR Bulk Data Server reference](https://bulk-data.smarthealthit.org/) | Public test server |
| [Synthea](https://github.com/synthetichealth/synthea) | Synthetic FHIR generator (used in Getting started) |

## Where to next

[OMOP-CDM](omop.md) — FHIR's complementary, analytic-oriented standard.
