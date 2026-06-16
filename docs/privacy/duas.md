# Data Use Agreements

> The contracts that govern how a dataset moves between organisations
> and what the receiver can do with it. DUAs are paperwork; the
> engineering implications are everything you build around them.

## What a DUA is

A **Data Use Agreement** is a contract between the provider of a
dataset (the disclosing party) and the recipient. The DUA specifies:

- **Permitted uses.** What the recipient can do with the data.
- **Restricted uses.** What they can't.
- **Security obligations.** How the data must be stored, accessed,
  audited.
- **Retention.** How long the recipient may retain it.
- **Sub-licensing.** Whether the recipient may share with collaborators.
- **Publication.** What can be published; review rights.
- **Termination.** What happens at end of project — destruction
  certificate, return, archival.
- **Liability and indemnification.**
- **Governing law and jurisdiction.**

For HIPAA Limited Data Sets, the DUA is required ([§164.514(e)](https://www.ecfr.gov/current/title-45/section-164.514#p-164.514(e))).
For de-identified data, a DUA is contractual choice, not statutory
requirement — but most data providers still want one.

## DUAs you'll meet

| Source | Typical DUA |
|--------|-------------|
| Single-institution research | Custom, drafted by the institution's legal office |
| MIMIC-IV (PhysioNet) | Click-through DUA + credentialing |
| dbGaP studies | DAR (Data Access Request) approved by an NIH DAC |
| UK Biobank | Approved Application + extensive use agreement |
| All of Us | DUA + workbench-only access |
| TCGA | dbGaP DAR for controlled-access tiers |
| N3C | DUA + workbench-only access |
| Commercial (Optum, MarketScan, Merative) | Licensed; vendor's terms |
| Synthea / synthetic | None typically required |

The trend in the last decade is from "we send you the data" to "you
come to the data" — see [Secure enclaves & TREs](enclaves-tres.md).

## Engineering implications

Once a dataset arrives under DUA, your platform must:

- **Tag the dataset** with the DUA reference (in the catalog).
- **Enforce permitted uses** technically — only the approved set of
  pipelines / users can read.
- **Enforce retention** — automatic deletion at DUA expiry.
- **Enforce sub-licensing restrictions** — block cross-team sharing
  inside your org if the DUA forbids.
- **Produce audit logs** that prove compliance if the disclosing party
  requests them.
- **Produce a destruction certificate** at end of project.

The catalog is the engineering layer for this. A column or a tag like
`dua_id = "Mayo-Cardio-2024-15"` plus a downstream policy that says
"this DUA's data may only be read by users with the
`Mayo-Cardio-2024-15` group attribute" gives you machine-enforced DUA
compliance.

## Federated DUAs

A multi-site research network needs a DUA per site:

- N sites × M receivers = N×M agreements.
- Master agreements (e.g., the [FedRAMP-style master DUA
  templates](https://www.cancer.gov/research/researcher-resources/dua))
  reduce the legal overhead.
- The [eIRB / sIRB single-IRB model](https://grants.nih.gov/policy/clinical-trials/single-irb-policy-multi-site-research.htm)
  is the analog for ethics review.

## What DUAs typically forbid

A non-exhaustive list of common restrictions:

- Attempting to re-identify subjects.
- Cross-linking to other datasets without explicit permission.
- Publication of individual-level data.
- Sharing outside the approved team.
- Use for commercial purposes (in research-only DUAs).
- Indefinite retention.
- Storage outside specified jurisdictions / cloud regions.

A pipeline that crosses any of these silently is a contract violation
*and* often a regulatory event.

## Internal DUAs

Even within a single organisation, internal DUA-like agreements clarify
cross-team data flow. Not legally binding; useful for governance hygiene.

A useful template:

- Source dataset and source team.
- Receiving project and team.
- Purpose.
- Allowed columns / aggregations.
- Retention.
- Onward-sharing policy.

## DUA lifecycle in the catalog

Workflow:

1. Researcher requests dataset access.
2. DUA drafted; approved by both legal offices.
3. DUA signed.
4. Engineering provisions access (group membership, tag in catalog).
5. Dataset ingested under the DUA tag.
6. Periodic audit (annual) demonstrates compliance.
7. At project end, destruction certificate issued; access revoked.

A platform that automates steps 4-7 around the catalog turns DUA
compliance from spreadsheet pain into rote operation.

## Where to next

[IRB & ethics review](irb-ethics.md) — the human-subjects review layer
that often sits alongside the DUA.
