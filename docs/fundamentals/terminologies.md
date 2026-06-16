# Controlled terminologies

A **controlled terminology** (or **vocabulary**) is a maintained list of
codes plus the rules for using them. In biomedicine you'll meet ten of them
constantly. Knowing which one to reach for and how their lifecycles work
saves entire weeks of cohort-building.

## The big ten

| Code system | Domain | Typical scale | Maintainer |
|-------------|--------|---------------|------------|
| **SNOMED CT** | Conditions, findings, procedures, body sites | ~350k active concepts | SNOMED International |
| **ICD-10-CM** | Diagnoses (US billing) | ~70k codes | CDC/NCHS |
| **ICD-10-PCS** | Inpatient procedures (US billing) | ~80k codes | CMS |
| **CPT / HCPCS** | Outpatient services (US billing) | ~10k codes | AMA / CMS |
| **LOINC** | Lab tests, vital signs, imaging exam types | ~100k codes | Regenstrief Institute |
| **RxNorm** | Drugs (US) | ~100k normalised forms | NLM |
| **ATC** | Drugs (WHO) | ~5k codes | WHO Collaborating Centre |
| **NDC** | Specific US drug packages | ~300k codes | FDA |
| **UCUM** | Units of measure | ~1k | Regenstrief Institute |
| **HGNC** | Gene symbols | ~45k approved | HUGO |

A **CodeableConcept** in FHIR is a list of `(system, code, display)`
triples representing the same concept across multiple of these
vocabularies.

## How vocabularies version

Every one of these vocabularies is versioned and updates on a schedule
(quarterly, biannually, annually). When you store a code in your warehouse
you should *always* store the vocabulary version too. Failing to do this
turns "did the diagnosis change?" into an unanswerable question — was it
a clinical change, or just a vocabulary refresh?

- **SNOMED CT** — six-monthly international release; the US Edition
  ships separately.
- **ICD-10-CM** — annual updates effective each October 1 in the US.
  ICD-11 has been released by WHO (2022) but US implementation is years
  out.
- **LOINC** — biannual releases.
- **RxNorm** — weekly increments, monthly full release.

OMOP-CDM solves this by mapping every source code into the **OHDSI
Standardised Vocabulary**, which is a unified concept space with stable
`concept_id`s and version-stamped releases (Athena). The mapping table
itself becomes a versioned artefact.

## Valuesets

A **valueset** is "the codes that count as X for this purpose". Examples:

- "All SNOMED codes that count as Type 2 Diabetes Mellitus."
- "All LOINC codes that count as a serum HbA1c measurement."
- "All RxNorm codes that count as a metformin prescription."

Valuesets are usually authored in [VSAC](https://vsac.nlm.nih.gov/), the
NLM's Value Set Authority Center, or in an OHDSI concept-set expression.
The eMERGE Network's [phenotype library](https://emerge-network.org/)
publishes peer-reviewed valuesets for hundreds of phenotypes.

**Do not roll your own valueset for production research.** Use a published
one and cite it. A hand-rolled valueset is the cohort-research equivalent
of an unaudited dependency.

## Code system traps

### Trap: leading zeros

ICD-10-CM `E11.9` is "Type 2 diabetes mellitus without complications".
Some exports strip the decimal point: `E119`. Both forms appear in the
wild. Normalise at the ingest boundary, document the rule, and add an
expectation that catches the un-normalised form.

### Trap: deprecation vs. inactivation

SNOMED CT regularly *retires* concepts. A retired concept still has the
same `code` but is no longer a valid term for new records. Conditions
recorded against it pre-retirement remain valid; conditions recorded after
should use the successor concept indicated by the `historical association`
relationship.

### Trap: post-coordination

SNOMED CT supports **post-coordinated expressions**:

`182840001 |Drug suspension| : 411116001 |Has dose form| = 385055001 |Tablet|`

These are not single codes; they're expressions assembled at recording
time. Most EHRs don't emit them; some pathology systems do. Your ingest
should fail loudly when it sees an expression unless you've decided to
support them, because silently truncating to the head concept changes
meaning.

### Trap: ICD-10 is not ICD-10-CM

ICD-10 is the WHO version. ICD-10-CM is the US clinical-modification.
They share many codes; they are not identical. Your country's variant
(ICD-10-CA, ICD-10-AM, ICD-10-GM) is different again.

## Cross-mapping

When you have to map between vocabularies (SNOMED ↔ ICD-10-CM,
RxNorm ↔ NDC), there is rarely a 1:1 relationship. Most concept
relationships are:

- 1:1 — easy.
- 1:N — one source code maps to several targets.
- N:1 — several source codes map to one target.
- N:N — common; e.g., a SNOMED finding may map to multiple ICD-10-CM codes
  none of which are exact.

UMLS Metathesaurus and the OHDSI vocabulary are the standard sources for
these maps. Don't generate them with an LLM.

## Where to next

You're done with the core mental models. Next, either:

- [Foundations sub-section](foundations/index.md) — Python, SQL,
  statistics, biology primers. Skip what you already know.
- [Modalities / index](../modalities/index.md) — the per-modality chapters.
- [Standards / index](../standards/index.md) — the formal exchange and
  storage specs.
