# GA4GH — Phenopackets, htsget, DRS

> Standards from the Global Alliance for Genomics and Health.
> The genomic-data-sharing analogue of FHIR — a family of specs that lets
> sites federate, retrieve, and link clinical+genomic data without moving
> the whole archive.

## What GA4GH is

The [Global Alliance for Genomics and Health](https://www.ga4gh.org/) is
a non-profit alliance that publishes a family of open standards for
genomic data sharing. Founded 2013. Most major academic genomics
consortia, large cloud providers, and biobanks adopt at least some
GA4GH specs.

The key specs (as of 2026):

| Spec | What it does |
|------|--------------|
| **Phenopackets** | FHIR-aligned schema for phenotype + clinical context |
| **htsget** | Streaming, byte-range access to BAM / CRAM / VCF |
| **DRS** (Data Repository Service) | Object retrieval over object IDs |
| **TES** (Task Execution Service) | Run a task on a remote workflow runner |
| **WES** (Workflow Execution Service) | Run a workflow on a remote workflow runner |
| **TRS** (Tool Registry Service) | Discover container-packaged tools and workflows |
| **Passport / Visas** | Researcher-identity attribute exchange |
| **Beacon v2** | Variant-presence query (does this variant exist in your data?) |
| **VRS** (Variation Representation Spec) | Canonical, content-addressed representation of variants |

## Phenopackets v2

[Phenopackets](https://phenopacket-schema.readthedocs.io/) (Jacobsen
et al. 2022, [10.1038/s41587-022-01357-4](https://doi.org/10.1038/s41587-022-01357-4))
is a JSON / protobuf schema for the phenotypic profile of a patient or
research subject — sex, age, observed phenotypes (HPO codes), disease
diagnoses (Mondo / OMIM), measurements, treatments, biosamples,
variants.

It's the format the [Matchmaker Exchange](https://www.matchmakerexchange.org/),
[CAFE Variome](https://www.cafevariome.org/), and the EU's
[EJP RD](https://www.ejprarediseases.org/) infrastructure uses for
case-matching in rare-disease.

A minimal phenopacket excerpt:

```json
{
  "id": "case-001",
  "subject": {"id": "subject-001", "sex": "FEMALE", "timeAtLastEncounter": {"age": {"iso8601duration": "P14Y"}}},
  "phenotypicFeatures": [
    {"type": {"id": "HP:0001263", "label": "Global developmental delay"}},
    {"type": {"id": "HP:0001250", "label": "Seizure"}}
  ],
  "diseases": [
    {"term": {"id": "MONDO:0019502", "label": "Dravet syndrome"}}
  ],
  "interpretations": [...]
}
```

## htsget

[htsget](https://samtools.github.io/hts-specs/htsget.html) is a small
HTTP protocol for streaming a sub-region of an aligned-read or variant
file *without* downloading the whole file. You ask:

```
GET /reads/sample1?referenceName=chr17&start=43000000&end=43200000
```

And get back a list of byte-range URLs that, when stitched together,
form a complete BAM for that region.

This is the standard way large biobanks (UK Biobank, AnVIL) let
researchers query terabyte-scale alignments without ever moving the
underlying files.

## DRS — Data Repository Service

[DRS](https://github.com/ga4gh/data-repository-service-schemas) is a
content-addressed object-retrieval API. You give it an opaque object ID;
it returns one or more *access URLs* that may be presigned S3 / GCS URLs
or vendor-specific URIs.

DRS is how [Terra](https://terra.bio/), [AnVIL](https://anvilproject.org/),
and the NIH Cloud Resources expose data to portable workflows. A
`drs://` URI in a WDL workflow is resolved at run time to whichever
cloud's S3 bucket actually holds the file.

## Beacon v2

[Beacon](https://docs.genomebeacons.org/) is the "does anyone have this
variant?" protocol. A clinician with a candidate variant queries
participating biobanks:

```
GET /g_variants?referenceName=17&start=7676153&referenceBases=G&alternateBases=A
```

And gets back yes/no (Beacon v1) or aggregate counts and pheno­type
summaries (Beacon v2). The privacy model is carefully thought through —
naïve count responses can leak individual identity
(Shringarpure & Bustamante 2015,
[10.1016/j.ajhg.2015.09.023](https://doi.org/10.1016/j.ajhg.2015.09.023))
— so Beacon v2 supports access tiers and noise injection.

## VRS — Variation Representation Specification

[VRS](https://vrs.ga4gh.org/) provides a canonical, content-addressed
representation of variants. A variant gets a stable `ga4gh:` identifier
that's a hash of the normalised representation. Two pipelines that
identify the same variant produce the same VRS ID, no matter the
upstream VCF formatting.

This is the genomics analogue of a "concept ID" — it gives you a stable
key to join annotations, frequencies, and clinical interpretations.

## Passports & Visas

GA4GH Passports / Visas (built on OIDC) carry attestations about a
researcher — their employer, their training certificates, their data-
access approvals — so a DRS server can authorise without each repository
needing its own user database. Used by AnVIL, EGA, and federated
European research infrastructures.

## Common traps

- **Phenopackets v1 vs v2.** v2 (2022) is structurally different from
  v1. Many older tools emit v1.
- **htsget reference confusion.** A region query against `chr17` is
  not the same as `17` is not the same as `NC_000017.11`. Reference
  naming conventions are an entire sub-problem.
- **DRS does not deliver data.** It delivers *URLs* to data. Your
  client still needs cloud credentials to use them.
- **Beacon false negatives.** A "no" from a Beacon means *this Beacon
  doesn't have it*, not "this variant is absent from the population".

## Where to next

[LOINC, SNOMED, RxNorm](loinc-snomed-rxnorm.md) — the controlled-
vocabulary deep-dive that ties the standards layer together.
