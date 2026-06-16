# Identifiers & linkage

Every patient-level analysis is a chain of joins. Every join is held
together by an identifier. Every identifier has a scope, a lifetime, and
a custodian. Mix them up and your cohort will silently be wrong.

## The standard biomedical identifiers

| Identifier            | Scope                          | Lifetime              | Issued by |
|-----------------------|--------------------------------|-----------------------|-----------|
| MRN                   | One hospital / health system   | Patient's life at that system | The hospital |
| Enterprise patient ID | A multi-site health system     | As long as the system exists | The system |
| Visit / encounter ID  | One encounter                  | The encounter         | EHR |
| Order / accession #   | One ordered service            | The order             | EHR / LIS / RIS |
| FHIR `Patient.id`     | One FHIR server                | The server's lifetime | FHIR server |
| OMOP `person_id`      | One OMOP instance              | The instance's lifetime | ETL |
| `subject_id` (MIMIC)  | One MIMIC release              | The release           | MIT-LCP |
| dbGaP `study_subject_id` | One dbGaP study             | The study             | NIH |
| ORCID                 | One researcher (global)        | Forever               | ORCID Inc. |
| RRID                  | One research resource          | Forever               | SciCrunch |

**Lesson 1.** A patient can have a different ID in every system they touch.
At an academic medical centre, one patient typically has: an MRN, an
enterprise ID, a research-warehouse ID, a tumour-registry ID, a
clinical-trial subject number per trial, and a FHIR `Patient.id`. Joining
data across systems requires either a probabilistic linkage or a curated
crosswalk.

**Lesson 2.** Identifiers issued for one purpose are not safe to use for
another. A `person_id` from MIMIC is *not* a patient identifier in the
HIPAA sense — it has been deliberately disconnected from the source MRN.
Using it to call a hospital and find the patient would be re-identification.

## Natural vs. surrogate keys

A **natural key** is an identifier that carries semantic meaning — an MRN,
an SSN, an email. A **surrogate key** is an opaque value with no meaning
(a UUID, an auto-incrementing integer).

For analytic stores you almost always want **surrogate keys as primary
keys**, with the natural keys held as attributes. Reasons:

- Natural keys can be reissued (a deceased patient's MRN may be reassigned).
- Natural keys can be corrected (a typo discovered three years later).
- Natural keys can be redacted under HIPAA Safe Harbor.
- Natural keys can have multiple values (alias names, prior MRNs after a
  merge).

OMOP-CDM follows this convention: `person.person_id` is a surrogate; the
source MRN, if you keep it at all, lives in `person.person_source_value`.
The [data modeling chapter](../data-engineering/advanced/data-modeling.md)
expands the pattern.

## Record linkage

When you have to link records *across* systems and there is no shared key,
you do **record linkage**. Two flavours:

- **Deterministic** — exact or rule-based match on a chosen tuple
  (first name + last name + date of birth + ZIP3). Fast, brittle.
- **Probabilistic** — assign each field a match weight derived from
  agreement / disagreement probabilities and pick a decision threshold.
  The canonical paper is Fellegi & Sunter (1969),
  *"A Theory for Record Linkage"*,
  [10.1080/01621459.1969.10501049](https://doi.org/10.1080/01621459.1969.10501049).

Open-source implementations: [Splink](https://moj-analytical-services.github.io/splink/),
[recordlinkage](https://recordlinkage.readthedocs.io/), [zingg](https://www.zingg.ai/).

The output of linkage is a **crosswalk** — a table mapping IDs between
systems, with a match score. The crosswalk is itself PHI in most
jurisdictions; it inherits the strictest of the two source datasets'
permissions.

!!! warning "Linkage and re-identification"
    A linkage that joins a "de-identified" research dataset back to a
    named clinical dataset is re-identification, regardless of what your
    IRB approval says. Whether you're allowed to do it depends on whether
    re-identification was authorised in the data flow, not on whether
    the join is technically possible. See
    [Safe Harbor vs Expert Determination](../privacy/safe-harbor-expert-determination.md).

## Identifier hygiene checklist

When ingesting a new dataset:

- [ ] What is the unit of identification? (Patient? Encounter? Sample?
      Row?)
- [ ] Is the identifier stable across releases? (Many are not — UK
      Biobank participant IDs are stable, but withdrawn participants
      vanish entirely between releases.)
- [ ] Is the identifier monotonic? (Auto-increment? UUID?)
- [ ] Can two rows with the same ID exist? (In FHIR, yes, across versions
      — `Patient/123/_history/2`.)
- [ ] What's the canonical capitalisation, leading-zero rule, length?
- [ ] Is there a documented crosswalk to any sibling system?

The [data quality chapter](../data-engineering/advanced/data-quality.md)
has an Expectation pattern for identifier hygiene that catches most of
the ingestion bugs.

## Where to next

[Units, encodings & dates](units.md) — the next-most-common source of
silent join bugs.
