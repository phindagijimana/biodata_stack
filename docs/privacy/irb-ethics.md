# IRB & ethics review

> The human-subjects review system. Distinct from privacy law,
> overlapping in scope.

## The Common Rule

[45 CFR Part 46](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-A/part-46)
is the federal regulation governing research with human subjects in the
US (the "Common Rule"). The 2018 revisions are now in force.

It requires:

- **IRB review** for most human-subjects research.
- **Informed consent** unless waived.
- **Special protections** for vulnerable populations (children,
  pregnant women, prisoners).
- **Reporting** of unanticipated problems / serious adverse events.

Outside the US, equivalent frameworks: the EU Clinical Trials Regulation,
ICH-GCP E6(R3), the
[Declaration of Helsinki](https://www.wma.net/policies-post/wma-declaration-of-helsinki-ethical-principles-for-medical-research-involving-human-subjects/),
and national research ethics committees.

## What counts as "research with human subjects"

The 2018 Common Rule changes shifted some secondary-use research out of
IRB jurisdiction. The current shape:

- **Research** — systematic investigation designed to develop or
  contribute to generalizable knowledge.
- **Human subject** — a living individual about whom an investigator
  obtains (i) data through interaction or intervention, or (ii)
  identifiable private information.

If the data is *not* identifiable (the de-identification chapter), the
work may be *not human-subjects research* under the Common Rule. A
secondary analysis on a Safe Harbor de-identified dataset may not need
IRB review at all.

A data engineer cannot make this determination; the institution's IRB
office does, often via a quick "not human-subjects research"
determination letter.

## Categories of IRB review

Once the IRB has jurisdiction:

- **Exempt review** — minimal risk, narrow categories. Documented but
  doesn't go to a full board.
- **Expedited review** — minimal risk, broader categories. Reviewed by
  the chair or designated member, not the full board.
- **Full board** — non-exempt, non-expedited. Convened committee
  reviews.

Most secondary-use research on existing biomedical data lands in
Exempt or Expedited.

## Informed consent

For prospective research:

- **Elements of consent** ([§46.116](https://www.ecfr.gov/current/title-45/section-46.116))
  — purpose, procedures, risks, benefits, alternatives, voluntariness.
- **Broad consent** ([§46.116(d)](https://www.ecfr.gov/current/title-45/section-46.116#p-46.116(d)))
  — consent for future, unspecified secondary research. New since 2018;
  not yet widely operationalised.
- **Waiver of consent** ([§46.116(f)](https://www.ecfr.gov/current/title-45/section-46.116#p-46.116(f)))
  — IRB-approved when consent is impracticable and risk is minimal.

For secondary research on existing EHR data, waivers are common; for
biospecimen-based research, broad consent or specific consent is more
common.

## HIPAA and the Common Rule together

A single research study often invokes both:

- HIPAA: governs disclosure of PHI from the covered entity to the
  researcher. Authorisation, IRB waiver, LDS/DUA, or de-identified.
- Common Rule: governs the research with human subjects. IRB review,
  consent or waiver.

The same IRB usually issues both determinations (a "HIPAA + Common
Rule Privacy Board waiver" or equivalent).

## Engineering implications

- Every dataset in a research warehouse should be linkable to an IRB
  approval reference. The catalog is again the engineering layer.
- A change in scope (new study, new use of existing dataset) requires a
  new IRB approval *or* a documented exemption.
- Audit logs may be subject to IRB review at study close-out.
- Withdrawal of consent: the engineering pathway to delete a subject's
  data must exist and be exercisable.

## Ethics committees outside the US

| Region | Body |
|--------|------|
| EU | National research ethics committees per member state |
| UK | NHS Research Ethics Committees (RECs) coordinated by [HRA](https://www.hra.nhs.uk/) |
| Canada | REBs under [TCPS 2](https://ethics.gc.ca/eng/policy-politique_tcps2-eptc2_2022.html) |
| Australia | HRECs under [NHMRC](https://www.nhmrc.gov.au/) |
| Africa | National RECs; AAS / EDCTP frameworks |
| Asia | Country-specific |

If your project spans jurisdictions, the lowest common denominator of
the various ethics requirements applies.

## Beyond the regulations

Some considerations the law doesn't fully encode but ethics does:

- **Indigenous data sovereignty.** [CARE Principles](https://www.gida-global.org/care)
  and the [OCAP Principles](https://fnigc.ca/ocap-training/) (First
  Nations Information Governance Centre).
- **Community consent.** Some research requires consent at the
  community level, not just individual.
- **Benefit sharing.** [Nagoya Protocol](https://www.cbd.int/abs/) for
  genetic resources.
- **Algorithmic fairness.** A model trained on biased data can produce
  ethically problematic outputs even when every regulation is followed.

## Where to next

[Secure enclaves & TREs](enclaves-tres.md) — the architecture that
implements many of these obligations.
