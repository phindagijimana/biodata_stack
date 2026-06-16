# Breach response

> The playbook when something goes wrong. The first 72 hours
> determine whether you're managing an incident or a public crisis.

## What counts as a breach

Under HIPAA, a *breach* is "the acquisition, access, use, or disclosure
of PHI in a manner not permitted under the Privacy Rule which
compromises the security or privacy of the PHI"
([§164.402](https://www.ecfr.gov/current/title-45/section-164.402)).

A "compromised" presumption applies unless the covered entity can
demonstrate a low probability of compromise via a 4-factor risk
assessment:

1. Nature and extent of PHI involved.
2. Unauthorised person who used / received.
3. Whether PHI was actually acquired or viewed.
4. Extent of mitigation.

Under GDPR, a *personal data breach* is "a breach of security leading
to the accidental or unlawful destruction, loss, alteration,
unauthorised disclosure of, or access to, personal data"
([Art 4(12)](https://gdpr-info.eu/art-4-gdpr/)).

## Notification deadlines

| Framework | Who | When |
|-----------|-----|------|
| HIPAA (≥ 500 individuals) | Affected individuals, HHS, media | Without unreasonable delay, no later than 60 days from discovery |
| HIPAA (< 500 individuals) | Affected individuals; annual HHS report | 60 days; annual report by March 1 |
| GDPR | Supervisory authority | Within 72 hours of becoming aware |
| GDPR (high risk) | Data subjects | Without undue delay |
| State breach laws (US) | Variable | Often more aggressive than HIPAA |

Note "discovery" / "aware". The clock starts when the entity *should*
have known, not when they decide they know.

## The first 72 hours

### Hour 0-2: detect and decide

- Someone notices anomalous access / a leaked dataset / a phishing
  click / a contractor laptop reported lost.
- Open an incident at Sev1.
- Open the incident channel; loop in privacy officer, security
  officer, on-call engineering lead.
- Pause anything that may make the situation worse (e.g., suspend the
  compromised account, isolate the system).

### Hour 2-12: scope

- Engineering: pull audit logs; determine what was accessed and by whom.
- Privacy / legal: assess whether the access was permitted; whether
  the data is PHI; whether notification thresholds may apply.
- Identify affected individuals — count, demographics, jurisdictions.
- Begin to estimate scope and severity.

### Hour 12-72: contain and notify

- Contain — block residual access, rotate credentials, revoke tokens.
- Internal escalation to leadership.
- Legal: prepare notifications consistent with all applicable
  jurisdictions. GDPR's 72-hour clock is the binding one if EU data is
  involved.
- Communications: draft to affected individuals; press statement if
  scope warrants.
- Engage outside counsel and forensic specialists if needed.

## What to capture during

Every hour, record:

- What is known.
- What is unknown.
- What is being done.
- Who is doing it.
- What was decided and by whom.

This document — the incident timeline — is the artefact that legal,
regulators, and your future self need.

## The 4-factor risk assessment (HIPAA)

For each potentially breached PHI element, document:

| Factor | Question | Engineering inputs |
|--------|----------|--------------------|
| 1. Nature | What identifiers + sensitive content? | Schema; row counts |
| 2. Recipient | Who got it? | Audit log; identity context |
| 3. Acquisition | Was it actually read? | Access logs; download logs |
| 4. Mitigation | What was done to reduce harm? | Containment actions; recovery |

If the assessment supports "low probability of compromise", you may
not be required to notify (per HIPAA's risk-assessment provision); the
documentation is the basis of that decision.

GDPR doesn't have the same exception structure — the threshold for
authority notification is much lower.

## After: the postmortem

The technical postmortem (see
[Incident management](../data-engineering/advanced/incident-management.md))
focuses on engineering root cause. The privacy / compliance
postmortem additionally covers:

- Was the legal-notification deadline met?
- Were affected individuals notified appropriately?
- Were business associates / processors notified?
- What policy or training changes follow?
- What evidence is retained for regulator review?

HHS / OCR resolution agreements (publicly searchable) are the case-law
view of "what does OCR expect". Reading three recent settlements
calibrates the bar.

## Vendor / business-associate breaches

If a business associate's environment was breached:

- They notify the covered entity per the BAA.
- The covered entity is the notifier of record to individuals / HHS.
- The BAA defines who pays for the notification costs.

This is why your BAA is one of the most important contracts you sign.

## Tabletop exercises

Practise. Pick a fictional but realistic scenario:

- "An engineer accidentally pushed a Parquet with PHI to a public S3
  bucket for 4 hours."
- "A laptop with un-encrypted PHI was reported stolen."
- "An auditor noticed an unsanctioned data extract by a recently-
  terminated employee."

Walk the room through the first 72 hours. Run quarterly. Tabletop
participants always discover undocumented gaps.

## Where to next

That concludes the Privacy section. Continue to
[AI / ML](../ai/index.md) — building defensible models on the data
infrastructure you now know how to engineer.
