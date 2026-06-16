# LOINC, SNOMED CT, RxNorm

> The three controlled vocabularies you'll meet most often in US
> biomedical data, deeper than the [terminologies primer](../fundamentals/terminologies.md).

## LOINC — Logical Observation Identifiers Names and Codes

[LOINC](https://loinc.org/) (Logical Observation Identifiers Names and
Codes) is the standard vocabulary for *what was measured*: lab tests,
clinical assessments, imaging studies, survey instruments. Maintained
by the [Regenstrief Institute](https://www.regenstrief.org/).

A LOINC code is a 6-figure identifier (e.g., `4548-4` for "Hemoglobin
A1c/Hemoglobin.total in Blood"). Each code has a six-axis name:

- **Component** — what's being measured (Hemoglobin A1c).
- **Property** — kind of property (mass concentration, substance
  concentration, ratio).
- **Time aspect** — instantaneous, 24-hour, etc.
- **System** — specimen / source (blood, urine, CSF).
- **Scale** — quantitative, ordinal, nominal.
- **Method** (optional) — how it was measured.

A "Hemoglobin A1c" alone is not a LOINC concept; it has to specify the
specimen and the property type.

**Important.** A clinical "HbA1c" can map to *several* LOINC codes
depending on whether the assay reports as % (NGSP) or mmol/mol (IFCC).
A naïve cohort filter on one code misses results recorded against the
other.

### LOINC sub-domains

- **Lab.** ~95% of LOINC usage.
- **Clinical (Document Ontology).** Note types, section headers.
- **Imaging Procedures.** Radiology / cardiology procedure codes.
- **Survey instruments.** PHQ-9, PROMIS, MoCA.

## SNOMED CT

[SNOMED CT](https://www.snomed.org/) (Systematized Nomenclature of
Medicine — Clinical Terms) is the comprehensive clinical terminology —
~360k active concepts covering diseases, findings, procedures, body
sites, organisms, substances, devices, social context.

Owned by SNOMED International (formerly IHTSDO). Licensing in
participating countries is covered nationally; the US Edition is freely
available via the NLM UMLS.

### Structure

SNOMED CT is a *poly-hierarchy*: concepts can have multiple parents and
multiple children. A concept like "Type 2 diabetes mellitus"
(`44054006`) is a child of "Diabetes mellitus" (`73211009`), which is a
child of "Disorder of endocrine system" (`362969004`). Many concepts
have multiple parents (e.g., a foot ulcer in diabetes is a child of
both "diabetes complication" and "foot ulcer").

The `concept_ancestor` table in OMOP is essentially a precomputed
transitive closure of this hierarchy.

### Post-coordination

SNOMED CT supports composition:

`182840001 |Drug suspension| : 411116001 |Has dose form| = 385055001 |Tablet|`

Composed expressions are valid SNOMED CT but most EHRs don't emit them
and most consumers can't parse them.

### International vs. national editions

SNOMED CT International is the common core. National editions (US, UK,
Australian, Spanish) add national content (e.g., US insurance-related
concepts, UK NHS-specific terms). Cross-border data may use different
editions of the same concept ID space.

### SNOMED CT version cycle

Six-monthly international releases. The US Edition tracks within ~3
months. The semantic content can change — concepts retire, new concepts
appear, hierarchy gets restructured. Always carry the SNOMED version
stamp.

## RxNorm

[RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/) is the NLM's
standardised vocabulary for US drugs.

The key insight: RxNorm has *layers* of granularity.

- **SCD** (Semantic Clinical Drug) — generic name + strength + dose
  form. *"Metformin 500 MG Oral Tablet."*
- **SBD** (Semantic Branded Drug) — adds brand name.
  *"Metformin 500 MG Oral Tablet [Glucophage]."*
- **IN** (Ingredient) — *"Metformin."*
- **GPCK / BPCK** — pack-form products.

A clinical event like "patient was prescribed metformin" can land at any
of these layers depending on the source system. Mapping to the right
layer is the central RxNorm engineering problem.

### NDC ↔ RxNorm

NDC (National Drug Code) identifies a *specific packaged product*
(11 digits: labeller-product-package). NDC → RxNorm maps NDCs into the
RxNorm hierarchy. Pharmacy claims arrive as NDC; EHR prescriptions
arrive as RxNorm SCD; reconciling them needs the NDC ↔ RxNorm cross-map.

RxNorm releases monthly; the cross-mapping table is current as of release
date and may not cover every NDC for very-recent products.

## Cross-vocabulary mapping

When you need a SNOMED → ICD-10-CM mapping, or LOINC ↔ HbA1c-as-text,
or RxNorm → ATC, the gold sources are:

- **UMLS Metathesaurus** (NLM). A unified concept space spanning
  ~200 vocabularies. Heavyweight but authoritative.
- **OHDSI Vocabulary** (Athena). Aligned with OMOP-CDM, easier to use
  for cohort work.
- **Map sets within the vocabularies themselves.** SNOMED CT ships a
  SNOMED → ICD-10-CM rule-based map (the "ICD-10-CM Map").
- **VSAC** for published valuesets.

**Do not generate cross-mappings with an LLM.** A 99%-accurate clinical
mapping is a clinical safety hazard.

## Common traps

- **LOINC ambiguity.** "Glucose" maps to dozens of LOINC codes (fasting,
  random, post-prandial, capillary, venous, mass concentration, substance
  concentration). Cohort definitions need the right cluster, not "glucose".
- **SNOMED retirement.** Codes don't disappear, they're marked inactive
  with a successor. EHRs may continue to emit retired codes for a while.
- **RxNorm at the wrong granularity.** A study filtering on the brand
  (SBD) misses generics; filtering on the ingredient (IN) over-includes
  forms / routes that may not be relevant (topical metformin, etc.).
- **NDC re-use.** NDCs are reused across products over time. NDC alone
  is not a stable concept identifier without a date.

## Where to next

You've now finished the standards section. Continue to
[Data engineering / Foundations](../data-engineering/foundations.md) for
the engineering layer.
