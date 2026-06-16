# HIPAA

> The Health Insurance Portability and Accountability Act, 1996, and
> its evolving rule set. The US framework for health-data privacy
> and security.

## What HIPAA actually is

HIPAA is a 1996 statute; the operational requirements live in HHS
regulations under [45 CFR Parts 160 and 164](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C).

The four rules you'll hear about:

- **Privacy Rule** ([45 CFR Part 164 Subpart E](https://www.ecfr.gov/current/title-45/part-164/subpart-E)).
  When PHI can be used and disclosed.
- **Security Rule** ([45 CFR Part 164 Subpart C](https://www.ecfr.gov/current/title-45/part-164/subpart-C)).
  Required administrative, physical, and technical safeguards.
- **Breach Notification Rule** ([45 CFR Part 164 Subpart D](https://www.ecfr.gov/current/title-45/part-164/subpart-D)).
  What to do when PHI is impermissibly used or disclosed.
- **Enforcement Rule** ([45 CFR Part 160 Subparts C, D, E](https://www.ecfr.gov/current/title-45/part-160)).
  How HHS investigates and penalises.

## Who HIPAA applies to

- **Covered Entities** — health plans, healthcare clearinghouses, and
  most healthcare providers that transmit electronic health information.
  Hospitals, clinics, insurers.
- **Business Associates** — service providers that create / receive /
  maintain / transmit PHI on behalf of a covered entity. Cloud vendors,
  analytics platforms, transcription services. They need a *Business
  Associate Agreement* (BAA) with the covered entity.
- **Researchers** in covered entities (subject to limited additional
  rules under the Common Rule).

A research-only entity (a startup with no clinical operations and no
contracts with covered entities) is *not* itself a covered entity. It
becomes a business associate if it receives PHI from a covered entity.

## PHI — Protected Health Information

PHI is individually identifiable health information held or transmitted
by a covered entity / business associate. The "individually identifiable"
test pulls in *any* data point that could identify the person, alone or
combined with other accessible data.

The [§164.514(b)(2) Safe Harbor list of 18 identifiers](https://www.ecfr.gov/current/title-45/section-164.514#p-164.514(b)(2))
is the operational definition you'll work against. Covered in
[Safe Harbor vs Expert Determination](safe-harbor-expert-determination.md).

## Permitted uses and disclosures

PHI may be used / disclosed:

- **For treatment, payment, and healthcare operations (TPO)** without
  authorisation.
- **For research**, with one of:
  - Authorisation from the patient.
  - IRB or Privacy Board waiver under [§164.512(i)](https://www.ecfr.gov/current/title-45/section-164.512#p-164.512(i)).
  - A Data Use Agreement for a Limited Data Set.
  - Fully de-identified data (no PHI; no HIPAA jurisdiction).
- **For public health, law enforcement, and judicial proceedings**
  under specific narrow conditions.
- **Other uses** — patient authorisation required.

A data engineer running a research warehouse is almost always operating
under either the IRB-waiver path, the LDS / DUA path, or the
de-identified path. Knowing which path applies to your dataset is
prerequisite to engineering it.

## The Security Rule, briefly

[§164.308–§164.312](https://www.ecfr.gov/current/title-45/part-164/subpart-C)
lays out:

- **Administrative safeguards** — security management process,
  workforce security, access management, training, contingency planning.
- **Physical safeguards** — facility access controls, workstation
  security, device and media controls.
- **Technical safeguards** — access control, audit controls (the
  audit-logging chapter expands), integrity, person / entity
  authentication, transmission security.

Each safeguard has "required" and "addressable" implementation
specifications. "Addressable" means "you must consider it; if you don't
implement it, document why and what you did instead". Not "optional".

## Penalties

Tiered per [§160.404](https://www.ecfr.gov/current/title-45/section-160.404).
As of 2024, the tiers run from ~$140 per violation (good-faith unaware)
to ~$70,000+ per violation (wilful neglect, uncorrected), capped at
~$2M per identical-violation per year.

In practice the headline penalties for engineered failures are
~$1M-$16M (e.g., Anthem 2020 settled at $16M; Premera 2020 at $6.85M;
Erie County Medical Center 2024 at $3.5M).

## Practical implications for engineering

- Every PHI-handling system needs documented administrative, physical,
  and technical safeguards. Most cloud providers' SOC 2 / HITRUST
  reports map to these.
- Every cloud / SaaS vendor that processes PHI needs a BAA. Without a
  BAA, you cannot legally send them PHI.
- Audit logging is required ([§164.312(b)](https://www.ecfr.gov/current/title-45/section-164.312#p-164.312(b))).
  See [Audit logging](audit-logging.md).
- Breach detection and notification is required. See
  [Breach response](breach-response.md).
- A minimum-necessary standard applies ([§164.502(b)](https://www.ecfr.gov/current/title-45/section-164.502#p-164.502(b))) —
  send only what's needed for the purpose.

## State law

State laws can be stricter than HIPAA (California's [CMIA](https://oag.ca.gov/privacy/medical),
the Texas Medical Records Privacy Act, the [Washington My Health My Data
Act](https://app.leg.wa.gov/RCW/default.aspx?cite=19.373) for health data
outside HIPAA's scope). The Privacy Rule preemption is *minimum*, not
ceiling — stricter state law prevails.

## Where to next

[GDPR & cross-border transfer](gdpr.md) — for the world outside the US.
