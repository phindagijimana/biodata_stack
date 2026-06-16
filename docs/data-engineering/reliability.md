# Reliability & operations

> The pipeline runs once. The pipeline runs every day. The pipeline runs
> at 03:00 on a Sunday when the on-call is asleep. Reliability work is
> what makes the second and third bullets boring.

## SLOs

A **Service Level Objective** is a measurable target on a user-facing
property of your pipeline. Two kinds matter most for biomedical data:

- **Freshness** — "the cohort gold table is at most 24 hours behind
  source data, 99% of weeks."
- **Correctness** — "the cohort attrition row counts at every stage
  agree with the previous run to within 1%, 99% of weeks."

Pick the SLO with the consumer. Don't pick an SLO with no consumer; it
will be wrong.

Once defined, instrument it. A Grafana panel showing freshness over
time turns "is the pipeline healthy?" from a Slack question into a
dashboard answer.

## Runbooks

A runbook is a markdown page per known failure mode. It says, in
imperative present tense:

> *"`silver_condition` build fails with `vocabulary version mismatch`*
> *— see this Slack thread for the upstream announcement; bump the*
> *`OHDSI_VOCAB_VERSION` var in `dbt_project.yml`; re-run."*

A runbook should contain:

- The symptom (log message, alert text).
- The immediate mitigation (the line you copy-paste).
- The root cause one-paragraph.
- The fix (if there is one beyond the mitigation).
- A link to any post-incident notes.

Runbooks are owned by the team that operates the pipeline, not the team
that wrote it. They live next to the pipeline code, in markdown, in git.

## On-call

For a research pipeline running 9–5: maybe no on-call. For an
operational pipeline a clinical service depends on: yes, on-call.

Sane on-call hygiene:

- Rotation of ≥ 4 people; nobody on for more than a week.
- A single page channel per pipeline; mirror to a Slack channel for
  context.
- Time-budget pages weekly. A team that's paged 20× per week is on a
  reliability bankruptcy track; reduce alert noise or fix root causes.
- Every paging event has a postmortem (see
  [Incident management](advanced/incident-management.md)).

## Alerting that doesn't burn people out

Three rules:

1. **Alert on symptoms, not on causes.** "Cohort gold is more than 25
   hours stale" is a symptom. "Spark job exited with code 137" is a
   cause; useful in a log, terrible as a page.
2. **Two alert tiers.** Page only for *user-impacting* events. Email
   / Slack for everything else.
3. **Maintenance windows are explicit.** Suppress alerts during planned
   maintenance — but never indefinitely. A perpetually-suppressed alert
   is broken instrumentation.

## Retries done right

Covered briefly in [Concepts in depth](concepts.md); the operational
view:

- Exponential backoff + jitter on every external call.
- Idempotency at the task boundary, *not* at the operation boundary.
  A task that re-runs end-to-end is fine; an operation (HTTP POST) that
  retries blindly may duplicate rows.
- Distinguish transient vs. terminal failures. Don't retry a schema
  violation; do retry a 503.
- Cap retries; surface retry-count as a metric; alert on rising trend.

## Capacity planning

A pipeline that ran fine on 100k patients may break at 1M. Three sources
of breakage:

- **Memory.** A single-node `pandas.read_parquet(all)` works at 100k and
  OOMs at 1M.
- **Filesystem inodes / object-store list latency.** Bronze with one file
  per resource per export day grows fast; some object stores throttle
  large directory listings.
- **Quota.** Snowflake credits, BigQuery slots, S3 PUT limits per
  prefix.

A useful pattern: synthetically scale a fixture to 10× and 100×
production volume in CI. Catches most of these before they go live.

## Disaster recovery

A research warehouse with a single Snowflake account is not a backup
strategy. At minimum:

- Bronze in object storage with versioning and lifecycle archive to
  Glacier / Coldline.
- Silver / Gold replayable from bronze (this is the discipline the
  medallion architecture buys you).
- Periodic restore drills — actually do them, not just plan them.
- A documented RPO (recovery point objective) and RTO (recovery time
  objective).

See [Disaster recovery](advanced/disaster-recovery.md).

## Where to next

[Performance & scale](performance.md) — when the bottleneck stops being
"does it run" and becomes "does it finish".
