# GDPR & cross-border transfer

> The EU General Data Protection Regulation, in force since May 2018.
> Stricter than HIPAA on several dimensions, especially health data.

## What GDPR is

[Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
governs the processing of personal data of EU and EEA residents,
*wherever the processor sits*. A US biobank receiving EU patients' data
is subject to GDPR for that data.

## Core concepts

- **Personal data** — any information relating to an identified or
  identifiable natural person.
- **Data subject** — the person the data is about.
- **Controller** — decides why and how personal data is processed.
- **Processor** — processes on behalf of a controller. Cloud vendors,
  CROs, analytics platforms.
- **Special-category data** (Article 9) — including health data, genetic
  data, biometric data. Processing prohibited *unless* a specific
  Article 9(2) condition applies (consent, scientific research with
  safeguards, public interest in health, etc.).

## Lawful bases

For ordinary personal data (Article 6), one of: consent, contract, legal
obligation, vital interests, public task, legitimate interests.

For special-category health data (Article 9), additionally one of:

- Explicit consent.
- Public interest in public health ([Art 9(2)(i)](https://gdpr-info.eu/art-9-gdpr/)).
- Scientific research ([Art 9(2)(j)](https://gdpr-info.eu/art-9-gdpr/), with
  appropriate safeguards under Article 89).
- Medical diagnosis or treatment ([Art 9(2)(h)](https://gdpr-info.eu/art-9-gdpr/)).
- Substantial public interest.

US researchers commonly use the scientific-research basis with
member-state implementing law.

## Data-subject rights

GDPR gives data subjects rights HIPAA doesn't quite reach:

- **Access** — request a copy of their personal data.
- **Rectification** — correction of inaccurate data.
- **Erasure ("right to be forgotten")** — Article 17, with research
  exemptions.
- **Restriction of processing.**
- **Data portability** — Article 20.
- **Objection** — including to direct marketing.
- **Rights related to automated decision-making and profiling** —
  Article 22.

The "right to erasure" complicates research warehouses. Member-state
research exemptions soften it, but you must document them in the
research protocol and implement the technical mechanism to erase a
subject's data if the exemption doesn't cover the case.

## Cross-border transfer

GDPR Chapter V restricts transfer of personal data outside the EU /
EEA. Permitted mechanisms:

- **Adequacy decision** — Commission has determined the destination
  country offers equivalent protection (e.g., UK post-Brexit,
  Switzerland, Japan, Canada-for-commercial, EU-US Data Privacy
  Framework).
- **Standard Contractual Clauses (SCCs)** — Article 46. Default for
  most US transfers.
- **Binding Corporate Rules (BCRs)** — for intra-group transfers in
  multinationals.
- **Derogations** — Article 49. Narrow; explicit consent or specific
  public interest.

The [Schrems II ruling](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A62018CJ0311)
(2020) invalidated the previous EU-US Privacy Shield over US surveillance
concerns; the [EU-US Data Privacy Framework](https://commission.europa.eu/document/fa09cbad-dd7d-4684-ae60-be03fcb0fddf_en)
(2023) replaces it but is itself under legal challenge.

Practically: a US-based research warehouse that ingests EU health data
needs SCCs + a Transfer Impact Assessment + supplementary measures
(encryption, pseudonymisation in transit, access restrictions).

## Pseudonymisation vs. anonymisation

- **Anonymous** — data subject is no longer identifiable, irreversibly.
  Outside GDPR.
- **Pseudonymous** — direct identifiers replaced with a key; subject
  can be re-identified with the key. Still personal data, still under
  GDPR; reduces risk.

[ENISA's Pseudonymisation Guidelines](https://www.enisa.europa.eu/publications/data-pseudonymisation-advanced-techniques-use-cases)
are the standard technical reference.

## Comparison: HIPAA vs. GDPR

| Concern | HIPAA | GDPR |
|---------|-------|------|
| Scope | US health entities | Any processor of EU residents' data |
| Concept | Protected Health Information | Personal data (everything); Special category (incl. health) |
| Consent default | TPO without consent | Lawful basis required |
| Right to erasure | No general right | Yes, with research exemptions |
| Right to access | Yes (data subject can request chart) | Yes (broader) |
| Breach notice | Within 60 days of discovery | Within 72 hours of discovery |
| Penalties (max) | ~$2M/year/violation type | 4% of global annual turnover or €20M |

The "GDPR is stricter" claim is roughly true but the comparison is
domain-by-domain.

## Practical implications for engineering

- An EU-resident data subject's rows must be locatable and deletable;
  your platform must support this.
- Cross-border transfer requires legal review; default-no without
  controls.
- Pseudonymisation is a recommended Article 32 safeguard; design for it.
- Records of processing activities (Article 30) must exist; your
  catalog is the engineering layer for this.

## Where to next

[De-identification techniques](deidentification.md) — the techniques
that satisfy "appropriate safeguards" under both frameworks.
