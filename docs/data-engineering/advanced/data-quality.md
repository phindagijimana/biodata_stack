# Data quality

> The practice of catching bad data before it reaches users. In
> biomedicine, a missed data-quality bug is the difference between a
> retracted paper and a defended one.

## Categories of bug

A data bug is one of:

- **Missing.** Rows that should exist don't. A FHIR Bulk Export silently
  truncated at the API gateway.
- **Extra.** Rows that shouldn't exist do. Fan-out from a buggy join.
- **Wrong.** Values are present but incorrect. Unit conversion error;
  vocabulary mis-map.
- **Stale.** Values are correct as-of an earlier time; not refreshed.
- **Mis-typed.** A date column has a string; an integer has a UUID.
- **Mis-coded.** A SNOMED code appears with `system =
  http://hl7.org/fhir/sid/icd-10-cm`.
- **Identifier drift.** Two rows for the same patient with different
  IDs after a record-linkage rerun.

A data-quality regime that catches all seven categories is the senior
goal.

## The OHDSI DataQualityDashboard

For OMOP-CDM specifically, the
[DataQualityDashboard](https://ohdsi.github.io/DataQualityDashboard/)
runs ~3,000 automated checks across the Kahn framework
(Conformance, Completeness, Plausibility × Verification, Validation).
Run it nightly; failing checks are paging events.

If your pipeline produces OMOP-CDM, you should not be inventing your
own data-quality checks before running the DQD; it's the calibrated
baseline.

## Great Expectations / Soda Core / pandera / dbt-expectations

For non-OMOP shape data:

| Tool | Strength |
|------|----------|
| [Great Expectations](https://greatexpectations.io/) | Mature, integrated with notebooks, data-docs |
| [Soda Core / Soda Cloud](https://soda.io/oss) | Lightweight, SQL-native |
| [pandera](https://pandera.readthedocs.io/) | Pythonic, type-checked, ergonomic |
| [dbt-expectations](https://github.com/calogica/dbt-expectations) | Lives next to the dbt model |
| [elementary](https://www.elementary-data.com/) | Monitoring on top of dbt |

All express the same pattern: declarative expectations on a dataset,
checked on every run, with failures actionable.

## What expectations to write

A senior baseline per table:

- **Schema.** Column existence, type, nullability.
- **Row count.** Within X% of last run; non-zero.
- **Uniqueness.** Primary-key columns are unique.
- **Referential integrity.** Foreign keys resolve.
- **Allowed values.** Categorical columns draw from a controlled
  vocabulary.
- **Range.** Numeric columns lie within plausible clinical ranges.
- **Freshness.** `last_updated >= now() - X hours`.

A biomedical baseline adds:

- **PHI allow-list.** No PHI columns appear in non-PHI zones.
- **Vocabulary version match.** Coded fields match the pinned vocab
  release.
- **Distribution drift.** The proportion of "concept_id = 0" hasn't
  jumped.
- **Patient-count stability.** Total distinct persons changed by < X%.

## The Kahn framework

[Kahn et al. (2016)](https://doi.org/10.13063/2327-9214.1244) define
three dimensions × two contexts:

- **Conformance** — data conforms to schema, standards, vocabularies.
- **Completeness** — required data is present.
- **Plausibility** — data is clinically reasonable.

Each is evaluated at the **Verification** level (against documented
rules) and the **Validation** level (against an external benchmark or
expert review).

The OHDSI DQD is structured against this framework, as is the EHDEN /
DARWIN EU framework. If your project doesn't structure DQ this way,
adopt the framework — it makes conversations with epidemiology
colleagues easier.

## Anomaly detection

For continuous monitoring, simple statistical alarms catch most drift:

- Row count outside ±3σ of the past 30 days.
- Null rate per column outside ±3σ.
- Distribution divergence (KL or population-stability index) above a
  threshold.

[Anomalo](https://www.anomalo.com/), [Monte Carlo](https://www.montecarlodata.com/),
[Bigeye](https://www.bigeye.com/), [Datafold](https://www.datafold.com/),
elementary, re_data implement variants.

## Severity tiers

Not every DQ failure should page. Tier them:

- **P0 / Block** — PHI leak, total row-count collapse, schema breakage.
  Halt the pipeline; alert on-call immediately.
- **P1 / Quarantine** — A measurable drift in distribution. Continue,
  flag in dashboard, notify owner async.
- **P2 / Note** — Cosmetic / informational. Logged.

A pipeline that pages on every P2 trains the team to ignore pages.

## Quarantine vs. drop

When a row fails an expectation:

- **Drop** — silently lose it. Almost never correct in biomedicine.
- **Reject loudly** — fail the whole run. Correct for P0.
- **Quarantine** — write to a side table with the reason; continue
  with the rest. Correct for P1 / P2.

A `_quarantine` table parallel to every silver table is a useful
pattern. The quarantine table itself has expectations: row count
should be low and the same reasons should not dominate week-over-week.

## Where to next

[Catalogs & lineage](catalogs.md) — the system that makes data quality
investigable across many pipelines.
