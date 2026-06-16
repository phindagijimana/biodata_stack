# Privacy, security, regulatory

> The legal and ethical framework around biomedical data. Engineering
> mistakes in this area produce regulator inquiries, civil penalties,
> and loss of public trust — not just a paged on-call.

## How to read this section

The chapters are organised from "the law" to "how to implement the
law":

- **[HIPAA](hipaa.md)** — the US framework. Most of biomedical
  data engineering in the US is HIPAA-shaped.
- **[GDPR & cross-border transfer](gdpr.md)** — the EU framework. Even
  US-only teams need a working understanding for cross-border
  collaborations.
- **[De-identification techniques](deidentification.md)** — the
  technical operations that turn PHI into research-shareable data.
- **[Safe Harbor vs Expert Determination](safe-harbor-expert-determination.md)** —
  the two paths to HIPAA-de-identified data.
- **[Data Use Agreements](duas.md)** — the contracts that govern
  cross-organisation data flow.
- **[IRB & ethics review](irb-ethics.md)** — research ethics, informed
  consent, secondary use, ethical review committees.
- **[Secure enclaves & TREs](enclaves-tres.md)** — the architecture that
  makes "data stays put, analysis comes to it" possible.
- **[Audit logging](audit-logging.md)** — the regulated tamper-evident
  records of who did what with whose data.
- **[Breach response](breach-response.md)** — the playbook when
  something goes wrong.

## What this section is not

This is not legal advice. The author is not your lawyer. The chapters
give you the framework an engineer needs to talk to a privacy officer
and the privacy officer's lawyers without wasting their time — not the
basis to decide a regulated question.

When in doubt, ask your privacy officer. When the privacy officer is in
doubt, the privacy officer asks counsel. There is no shortcut.

## Calibration sources

These chapters cite:

- The Code of Federal Regulations 45 CFR Parts 160 & 164 (HIPAA).
- Regulation (EU) 2016/679 (GDPR).
- 45 CFR Part 46 (Common Rule).
- ICH-GCP E6(R3).
- NIH Genomic Data Sharing Policy.
- ENISA Pseudonymisation Guidelines.
- HHS OCR guidance and resolution agreements.
- Specific peer-reviewed work on de-identification and re-identification.

Every regulatory claim is footnoted with the section number. Every
technical claim has a peer-reviewed citation.
