# Org-level data engineering

> The shape of teams and processes that make biomedical data
> engineering work at scale. Technically the easiest chapter; politically
> the hardest.

## Team archetypes

- **Centralised data platform team.** Owns the platform; consumed by
  research / clinical teams. Bus-factor risk; bottleneck risk;
  predictability and consistency win.
- **Embedded data engineers.** One DE per research lab / clinical
  service. Local responsiveness; global drift between standards.
- **Hub-and-spoke.** A small platform team plus embedded DEs in major
  consumers. The most common shape at academic medical centres.
- **Data product teams.** A team owns one data product (e.g., "the EHR
  research warehouse") end-to-end. Modern; high accountability;
  requires organisational maturity.

The right shape depends on the organisation's stage. A 50-person
medical centre is fine with one embedded DE. A 5,000-person health
system needs a hub-and-spoke.

## The platform / product split

Even in a centralised model, separate:

- **The platform** — Kafka, the warehouse, the lakehouse, the
  orchestrator, the catalog, the security perimeter. Owned by the
  platform team.
- **The data products** — specific datasets (cohort gold, registry
  feeds, ML feature store). Owned by the producing team, hosted on
  the platform.

The platform team's job is to make data products easy to build, not to
build them all.

## Service-level agreements with users

A platform team without SLAs to its internal users becomes a black
box. Useful SLAs:

- **Onboarding new pipeline.** "We will provision X within 5 business
  days of approved request."
- **Incident response.** "Sev1 mitigation within 1 hour; Sev2 within 4."
- **Catalog metadata freshness.** "Catalog lineage updated within 1
  hour of pipeline completion."

## Governance roles

- **Data steward.** A subject-matter expert who owns the semantics of
  a dataset (e.g., "the cohort lab values"). Not the engineer.
- **Data custodian.** The platform / engineering owner.
- **Data sponsor / business owner.** A senior leader accountable for
  the dataset's existence (a PI; a clinical service chief).
- **Privacy officer.** Cross-cutting role; HIPAA Privacy Officer is
  legally required for covered entities.
- **Security officer.** Cross-cutting; HIPAA Security Officer is
  legally required.

In small orgs, one person plays multiple roles. In a multi-thousand-
person AMC, they're separate.

## Documenting the platform

A 10-page "Platform Bible" at any biomedical org is a high-leverage
artefact. Sections:

- Mission and scope.
- Layers and zones (PHI / de-identified / public).
- Onboarding a new pipeline (concrete steps + links).
- SLAs and SLOs.
- Approved tools and patterns; deprecated tools.
- Privacy and security guardrails.
- Reference architecture diagrams.

Update quarterly. Treat as load-bearing documentation, not a wiki page.

## Funding model

A biomedical platform's costs come from grants, departments, or
mixed. Three patterns:

- **Centrally funded.** The medical centre pays; users see no cost.
  Encourages use but produces no accountability.
- **Showback.** Users see costs but don't pay. Best of both worlds
  if it works.
- **Chargeback.** Users actually pay. Real accountability; creates
  friction and "I'll just spin up my own".

Most academic settings end up at showback with the option of
chargeback for cost-heavy projects.

## Cross-team data sharing inside one org

The technical patterns are easy; the political patterns are harder.

- **Default-deny sharing.** A team can't read another team's data
  without explicit grant.
- **DUA-like internal agreements.** Even within one organisation,
  documented purpose and scope of access. Not legally binding; useful
  for governance hygiene.
- **Joint analytic agreements.** When two PIs want to combine cohorts,
  a 1-page internal agreement clarifies what's allowed.

## Hiring and growing biomedical data engineers

The hiring market has very few people who know all of: regular
data engineering, clinical workflow, HIPAA / GDPR, vocabularies, and
HPC / cloud. Most candidates are strong in 2-3 of these.

The realistic hiring shape:

- Hire for data engineering depth + curiosity about biomedical
  context, *or*
- Hire for biomedical context + commitment to learn data engineering.

The first archetype gets productive faster; the second hits the
ceiling more slowly but produces deeper experts.

Investing in onboarding documentation (and a handbook like this one)
is one of the highest-ROI uses of senior time.

## Where to next

[Interview prep](interviewing.md) — the last chapter in the advanced
section.
