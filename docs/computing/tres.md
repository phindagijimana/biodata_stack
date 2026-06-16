# Trusted research environments

> The architectural pattern, from a computing perspective. The
> regulatory / privacy view is in
> [Privacy / Secure enclaves & TREs](../privacy/enclaves-tres.md).

## What you actually build

A TRE on top of a cloud account or an on-prem stack typically has:

- **Identity layer.** SAML / OIDC, MFA, federated identity from
  collaborator institutions.
- **Entitlements service.** Per-user attributes — approved studies,
  DUA tags, training certificates. Often a separate datastore.
- **VM provisioning.** Self-service virtual desktops or JupyterHub
  instances. No internet egress from researcher VMs.
- **Data plane.** Object storage + warehouse with column-level
  policies that gate access by entitlement.
- **Egress review.** Workflow that approves output before it leaves.
- **Audit collection.** Every action, queryable, retained.

## Open-source platforms

| Platform | Origin | Focus |
|----------|--------|-------|
| [OpenSAFELY](https://www.opensafely.org/) | Bennett Inst. | Code-on-data analytic platform for NHS data |
| [Terra](https://terra.bio/) | Broad + Verily | Genomics + clinical workbenches on GCP |
| [AnVIL](https://anvilproject.org/) | NHGRI | Genomic data analysis on Terra |
| [Seqr](https://seqr.broadinstitute.org/) | Broad | Rare-disease variant analysis |
| [N3C Enclave](https://covid.cd2h.org/N3C/) | NCATS | COVID-era national analytic platform |
| [Aridhia DRE](https://www.aridhia.com/) | Commercial | Multi-tenant managed TRE |
| [Microsoft Azure TRE](https://microsoft.github.io/AzureTRE/) | Microsoft | Reference Azure-based TRE |
| [DNAnexus / Seven Bridges](https://www.dnanexus.com/) | Commercial | Managed genomics platform |

For a new build in 2026, start from Azure TRE or the OpenSAFELY model
rather than from scratch. Each ships months of compliance work.

## JupyterHub as the researcher front door

The dominant pattern: a JupyterHub deployment with per-user namespaces,
managed kernels, and curated libraries. Researchers log in, get a
notebook server with pre-mounted data, and work without leaving the
TRE.

Add-ons that matter:

- [Open OnDemand](https://openondemand.org/) — gateway for HPC + TRE.
- [Apache Guacamole](https://guacamole.apache.org/) — browser-based
  remote desktop.
- [Posit Workbench / Connect](https://posit.co/products/enterprise/workbench/)
  — for R-heavy environments.

## Hardening checklist

For each researcher VM:

- No outbound internet (no `pip install` from PyPI; serve from internal
  mirror).
- No clipboard / file egress (or: egress goes through review queue).
- No screenshot / printing (depends on threat model; rare).
- Audit logging of every command, every file access.
- Auto-shutdown after idle period.
- Image refreshed on every start (researcher state in object storage,
  not on the VM).

The trade-off is friction. Researchers with too much friction will
find workarounds (port the data out via a USB drive, screen-record,
take a phone photo of the screen). The best TREs minimise friction
within the security envelope.

## Internal package mirrors

Researchers need PyPI / CRAN / Bioconductor / conda. The TRE provides
a vetted mirror:

- PyPI mirror: [devpi](https://www.devpi.net/), [pypi-mirror](https://pypi.org/project/python-pypi-mirror/),
  or a generic proxy.
- CRAN: [Posit Package Manager](https://posit.co/products/enterprise/package-manager/)
  or [drat](https://eddelbuettel.github.io/drat/).
- conda: [conda-mirror](https://github.com/maxpoint/conda-mirror) or
  Anaconda Business.

Allow-listed packages; vulnerability-scanned; versioned.

## Egress review

The workflow:

1. Researcher prepares a file or figure they want to export.
2. Submits to the egress queue with a description.
3. A reviewer (often a clinician + a statistician) reviews:
   - Is this aggregate, not individual-level?
   - Are small cell counts suppressed (k ≥ 5 or similar)?
   - No PHI in figure axes / titles?
   - Does this match the approved study output type?
4. Approve → file released to researcher's external location.
5. Audit trail.

The OpenSAFELY platform automates many of these checks ("workflows are
the code that produces the output; the output is reproducible from the
code"). For free-form outputs, human review is still required.

## Engineering complexity

A TRE is a year-scale build for a small team. The hard parts:

- Identity / entitlement integration with N collaborator institutions.
- Performance — researchers want responsive notebooks, not 10-second
  startup.
- Cost — TREs are expensive per active user; budget accordingly.
- Researcher onboarding — training, certification tracking, account
  provisioning.

The pay-off is large: a TRE turns "we need to ship you the data" into
"please come to the data", which transforms the legal, ethical, and
operational story.

## Where to next

[Dependency management](dependencies.md) — the practice of building
reproducible environments inside (or outside) a TRE.
