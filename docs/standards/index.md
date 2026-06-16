# Standards & interoperability

> The formal exchange and storage specifications that biomedical data
> moves through. Knowing which standard is which — and which version of
> which — is half the job.

## Why standards matter

Without standards, every cross-system join becomes an integration
project. With standards, ~80% of the integration is solved, and you can
focus on the remaining hard 20% (terminology mapping, identifier
resolution, semantics of "encounter").

The trade-off: every standard is a committee artefact. They're verbose,
they accumulate, and they have version skew. Reading the spec is part of
the job.

## The chapters

- **[HL7v2 messaging](hl7v2.md)** — the protocol still carrying most
  real-time clinical data inside hospitals in 2026.
- **[FHIR (R4 / R5)](fhir.md)** — the modern HL7 standard. The
  USCDI / ONC Cures-Act target.
- **[OMOP-CDM & OHDSI](omop.md)** — the dominant relational CDM for
  observational research.
- **[DICOM](dicom.md)** — the universal medical-imaging standard. Old,
  complex, still indispensable.
- **[BIDS](bids.md)** — the research-imaging directory-layout standard.
- **[GA4GH](ga4gh.md)** — Phenopackets, htsget, DRS, Service Info, and
  the genomic data-sharing standards.
- **[LOINC, SNOMED, RxNorm](loinc-snomed-rxnorm.md)** — the
  controlled-vocabulary deep-dive on the three you'll meet most often.

## How to read

Read the chapter for whichever standard your project uses *first*; skim
the rest for vocabulary. The FHIR and OMOP chapters complement each
other — many production stacks use FHIR as the exchange layer and OMOP
as the storage layer.
