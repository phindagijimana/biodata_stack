# Secure enclaves & TREs

> The architecture that has replaced "we ship you the data" for most
> serious biomedical research in 2026. The researcher comes to the
> data, not the other way round.

## What a TRE is

A **Trusted Research Environment** (TRE) — also called a Safe Haven,
Data Safe Haven, or Secure Research Enclave — is a managed analytic
environment that hosts sensitive data and provides controlled
researcher access. The pattern:

- Data is loaded into the TRE under DUA.
- Approved researchers access via a virtual desktop or remote API.
- All compute happens inside the TRE.
- Only aggregate / approved outputs leave (via "egress review" —
  human-approved disclosure-control checks).

Examples: [OpenSAFELY](https://www.opensafely.org/), the
[NHS England Secure Data Environment](https://digital.nhs.uk/services/secure-data-environment-service),
[ONS Secure Research Service](https://www.ons.gov.uk/aboutus/whatwedo/statistics/requestingstatistics/approvedresearcherscheme),
[N3C Enclave](https://covid.cd2h.org/N3C/),
[UK Biobank Research Analysis Platform](https://www.ukbiobank.ac.uk/enable-your-research/research-analysis-platform),
[All of Us Researcher Workbench](https://www.researchallofus.org/),
[Terra](https://terra.bio/), [AnVIL](https://anvilproject.org/), the
[NIH STRIDES Initiative](https://datascience.nih.gov/strides) clouds.

## Why TREs win

For the data provider:

- Data never leaves the secure perimeter.
- Audit logs cover every query, every researcher, every output.
- Egress review prevents accidental disclosure.
- Standardised access pathway replaces N bespoke DUAs.

For the researcher:

- Pre-cleaned, harmonised data (often OMOP-CDM, often FHIR-shaped).
- Standardised tools (Jupyter, RStudio, Spark).
- No local PHI handling burden.

For the patient / public:

- Stronger guarantees that their data won't end up on a researcher's
  laptop.

## The "Five Safes" framework

Used by ONS, UK biobanks, Canadian StatCan, others. Mnemonic:

- **Safe People.** Authenticated, trained, accountable researchers.
- **Safe Projects.** Projects with legitimate research purpose.
- **Safe Settings.** Secure environment (the TRE itself).
- **Safe Data.** Data minimised to what the project needs.
- **Safe Outputs.** Egress-reviewed before release.

A TRE implements all five.

## Architectural shape

```mermaid
flowchart LR
    A[Approved researcher] --> VD[Virtual desktop / JupyterHub]
    VD --> DB[Internal data layer<br/>OMOP / Parquet / Iceberg]
    VD --> ER[Egress review]
    ER --> R[Released output<br/>aggregate, audited]
    AL[Audit log] <-- every action --> VD
```

Properties:

- **Internal compute and storage** — no internet access from
  researcher VMs.
- **Federated identity** — IdP integrates with ORCID, eRA Commons, or
  institutional SAML.
- **Audit-grade logging** of every researcher action — query, file
  read, file write, output download request.
- **Egress reviewer queue** — human approval before output leaves.
- **Standardised tools** — Jupyter, RStudio, Posit Connect, Spark.

## Confidential computing

A newer technical primitive: **confidential computing** runs
computation inside a hardware-attested encrypted enclave, so that even
the cloud provider can't see the data or the code in use.

- AMD SEV-SNP.
- Intel TDX.
- AWS Nitro Enclaves.
- Azure Confidential VMs.
- GCP Confidential VMs.

For high-sensitivity genomic data, confidential computing offers an
extra defence: not only does the data not leave the TRE, but also a
compromised host OS can't read the in-memory data.

Adoption is growing slowly. The performance overhead is small (~5-10%).
The challenge is software ecosystem maturity.

## Federated learning

A complementary approach: instead of moving the data, move the model.
Each participating site trains on its local data; only model updates
(gradients, weights) are shared.

- [NVIDIA FLARE](https://nvflare.readthedocs.io/) — open-source
  federated learning framework.
- [Owkin Connect](https://owkin.com/owkin-connect) — federated analyses
  on hospital data.
- [Sherpa.ai](https://www.sherpa.ai/) — federated ML.
- The [MELLODDY consortium](https://www.melloddy.eu/) — federated
  pharma collaboration.

Federated learning is not a silver bullet — model updates can leak
information about training data (membership inference; gradient
inversion). Combine with differential privacy and secure aggregation
for real guarantees.

## Engineering implications

A team building or operating a TRE:

- Identity + entitlements + audit are non-negotiable; build them first.
- Egress-review workflow is a tooling project of its own.
- Standardised tools reduce support burden; bespoke environments
  multiply incidents.
- Researchers will *not* be patient with friction; latency,
  reproducibility, and ergonomic Python / R support determine adoption.

A team participating in a federated-analysis network:

- Standardised data model (usually OMOP-CDM) at every site.
- Code-on-data flow: scripts ship in, results ship out.
- Disclosure-control review at every site.
- Coordinated, central authentication.

## Where to next

[Audit logging](audit-logging.md) — the substrate of every TRE.
