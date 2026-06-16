# Units, encodings & dates

Most cohort-extraction bugs are not algorithm bugs. They are unit, encoding,
or timezone bugs in the boring layer that turns a string into a number.

## Units

Clinical observations come in several unit systems that don't agree.

- **SI** — millimoles per litre (mmol/L), kilopascals (kPa), micromoles
  per litre (µmol/L).
- **Conventional (US)** — milligrams per decilitre (mg/dL), mmHg,
  milligrams per litre (mg/L).
- **Local / vendor** — some lab instruments emit unit strings that match
  neither.

UCUM ([Unified Code for Units of Measure](https://ucum.org/)) is the
recommended exchange representation; it's what FHIR
[Observation.valueQuantity.unit](https://hl7.org/fhir/R4/datatypes.html#Quantity)
references, and it's the unit system OMOP-CDM stores.

**Worked trap.** Glucose:

- US conventional: 99 mg/dL fasting is normal.
- SI: 5.5 mmol/L fasting is normal.

`99 mg/dL ≈ 5.5 mmol/L` (conversion factor 0.0555). If a downstream model
trained on US data sees an SI value passed through unconverted, every
patient will look hypoglycemic.

There is no protection against this beyond:

- **Carry the UCUM unit string with every numeric value.** Never store a
  bare number.
- **Convert at the analytic boundary, not the ingest boundary.** Source
  fidelity > convenience.
- **Range-check after conversion.** A glucose of 99 mmol/L is impossible
  (the patient would be dead); a range check catches the bug.

The [data quality chapter](../data-engineering/advanced/data-quality.md)
shows the Expectation pattern for unit-and-range checks.

## Numeric encodings

| Source        | Common pitfalls |
|---------------|-----------------|
| HL7v2 OBX-5   | `M` for "missing" silently parses as zero or NaN. |
| CSV exports   | Excel converts gene symbols (SEPT1, MARCH1) to dates ([Ziemann et al. 2016](https://doi.org/10.1186/s13059-016-1044-7)). |
| DICOM         | `Pixel Spacing` is two values not one; row-spacing first, then column-spacing. |
| VCF           | Allele frequency may be a comma-separated list (`AF=0.01,0.02`) for multi-allelic sites. |
| ICD-10-CM     | Decimal point is positional (`E11.9`), not arithmetic — don't `float()` an ICD code. |

When in doubt, read the spec, not the file.

## Dates and times

Dates are unreasonably hard. Three failure modes account for almost all
date bugs:

### 1. Date vs. datetime

A `birthDate` of `1953-04` is precise to the month. A `birthDate` of
`1953-04-15T03:11:00Z` is precise to the second *and is also wrong* — no
EHR records a birth time to the second; that string came from somewhere
defaulting unspecified components to zero.

FHIR explicitly supports reduced-precision dates. Most ETL tools collapse
them to midnight UTC. Both are valid choices; you must pick one and
document it.

### 2. Timezones

Timezones in clinical data are a triple-mess:

- The observation timezone (where the patient was).
- The system timezone (where the EHR's clock is set; often UTC, sometimes
  hospital-local).
- The export timezone (what your pipeline serialises to).

A `2024-10-13T01:30:00` on a US fall-back daylight-saving day is
ambiguous — it happens twice. Don't store naive datetimes for clinical
events. UTC + an explicit timezone field, or an ISO 8601 offset
(`2024-10-13T01:30:00-04:00`), is the only safe representation.

### 3. Date-of-Service vs. Date-of-Entry

A lab result has:

- `effective_time` — when the specimen was collected.
- `result_time` — when the lab released the result.
- `entered_time` — when it landed in the EHR.
- `loaded_time` — when it landed in your warehouse.

For epidemiology you almost always want `effective_time`. For operational
monitoring you want `loaded_time`. For audit logging you want all four.
Make the distinction explicit in your column names.

## Encodings: characters

Clinical text is rarely pure ASCII. Apostrophes in patient names, accented
characters, Greek letters in lab notes, emoji in patient-portal messages —
all real, all in production data. Use UTF-8 end-to-end and *test* the
boundary by injecting a known-pesky string (`Schoenberg`, `O'Brien`,
`α`-thalassemia, `🤰`) through your pipeline.

## ISO 8601 sub-traps

- Week numbers (`2024-W01-1`) — legal ISO 8601, but parsers vary.
- Negative years (`-0044-03-15`) — Caesar's death. Most parsers reject it.
- Year 0 — does not exist in ISO 8601:2004 but did in 8601:2019.
- 24:00:00 — legal ISO 8601, equals 00:00:00 next day. Many parsers reject.
- Local time without offset — *do not store*. Always pair with offset
  or UTC.

## Where to next

[Controlled terminologies](terminologies.md) — the categorical encoding
layer that sits on top of all of this.
