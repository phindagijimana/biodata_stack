# HL7v2 messaging

> The legacy standard nobody likes and everybody uses. ~95% of clinical
> data inside hospitals still moves over HL7v2 in 2026, even hospitals
> that have a FHIR API on the front.

## What HL7v2 is

[HL7 Version 2](https://www.hl7.org/implement/standards/product_section.cfm?section=13)
(first released 1989, current release 2.9 from 2019) is a pipe-and-hat-
delimited message format for clinical events: patient admit / discharge,
order, observation result, billing.

A message is a sequence of *segments*, each starting with a 3-letter
type code. A segment is a sequence of *fields* separated by `|`. A field
is a sequence of *components* separated by `^`.

Example ORU^R01 (observation result):

```
MSH|^~\&|LAB|HOSP|EHR|HOSP|202506161430||ORU^R01|MSG00001|P|2.5
PID|||MRN12345^^^HOSP^MR||DOE^JANE^M||19531104|F
OBR|1||LAB987|24317-0^Hemoglobin A1c^LN
OBX|1|NM|4548-4^Hemoglobin A1c^LN||6.8|%|<5.7||||F
```

That's "lab system sent the EHR a result of hemoglobin A1c 6.8% for
patient MRN12345 (Jane M Doe, female, born 1953-11-04), against LOINC
code 4548-4." The OBX `<5.7` is the reference range; `F` is "final".

## Message types

The triplet `event^trigger` denotes a message type. Common ones:

| Message | Trigger | Meaning |
|---------|---------|---------|
| ADT^A01 | Admit | Inpatient admit |
| ADT^A03 | Discharge | Discharge |
| ADT^A08 | Update | Update patient information |
| ADT^A40 | Merge | Patient-record merge |
| ORM^O01 | Order | New / change / cancel order |
| ORU^R01 | Observation result | Lab, vital, microbiology result |
| MDM^T02 | Document | Clinical document available |
| SIU^S12 | Scheduling | Appointment scheduled |
| DFT^P03 | Detail financial | Charge |
| RDS^O13 | Pharmacy dispense | Med dispensed |

## Transport

HL7v2 is the *format*. Transport is typically:

- **MLLP** (Minimal Lower Layer Protocol) — TCP framing with `0x0B` and
  `0x1C 0x0D` delimiters. Real-time, inside a hospital network.
- **Interface engine** — Mirth Connect (now NextGen), Rhapsody (now
  Lyniate), Cloverleaf (Infor), Iguana. The "ETL" of the clinical
  world; routes, transforms, filters HL7v2 between systems.
- **Batch files** — `.hl7` files on a file share, processed daily.
- **Tunneled over HTTPS** — modern compromise.

## Reading HL7v2 in Python

```python
import hl7  # python-hl7

msg = hl7.parse(message_text.replace("\n", "\r"))
msg_type = msg.segment("MSH")[9][0][0]
patient = msg.segment("PID")[3]
result = msg.segment("OBX")[5]
```

Don't write your own parser. python-hl7,
[hl7apy](https://hl7apy.org/), and the JVM-native
[HAPI HL7v2](https://hapifhir.github.io/hapi-hl7v2/) handle the
delimiter-escaping rules correctly.

## Common traps

- **Segment terminator is `\r`, not `\n`.** Editors that auto-convert
  line endings silently break messages.
- **Repeated fields use `~`.** A patient with two phone numbers stores
  them as `5551234~5555678` inside one field.
- **Escape sequences inside text.** `\F\`, `\S\`, `\R\`, `\T\`, `\E\`
  encode the delimiter characters. Naïve `split('|')` corrupts narrative
  fields.
- **Mixed versions.** A hospital may run 2.3, 2.4, and 2.5 in different
  feeds simultaneously. The spec is mostly backwards-compatible but
  *strict* validation will fail across versions.
- **Z-segments.** Vendors add custom `Z*` segments (`ZPI`, `ZOR`) that
  aren't in the standard. You must handle them or lose data.
- **Site-specific values in coded fields.** OBX-3 (`LOINC code`) is
  supposed to be LOINC. In practice it's often the local lab's
  proprietary code with LOINC in a sibling component.

## Mapping HL7v2 to FHIR or OMOP

The [HL7v2-to-FHIR mapping](https://build.fhir.org/ig/HL7/v2-to-fhir/)
project publishes the canonical translations. Most modern stacks land
HL7v2 in a bronze "as-received" lake, then transform to FHIR resources
(for exchange) or OMOP rows (for analytics). The transformation is
non-trivial — one ORU^R01 message can produce 1 `DiagnosticReport`,
N `Observation`s, and 1 update to a `ServiceRequest`.

## Where to next

[FHIR](fhir.md) — the modern successor that's slowly absorbing HL7v2's
role.
