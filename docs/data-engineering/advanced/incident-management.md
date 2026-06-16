# Incident management

> An incident is in progress. The hours that follow determine whether
> it's a minor blip in the postmortem or a regulator inquiry.

## Define an incident

An *incident* is "something is wrong and we need to coordinate". You
don't need an SLO breach; a near-miss can be a Sev3.

Three signals to start one:

- A user-facing thing is broken.
- A safety-related thing is at risk.
- A regulatory obligation may be at risk.

The earlier you call it, the cheaper it is to coordinate.

## Severity levels

A simple four-tier scheme:

- **Sev1 — major.** User-facing outage, PHI exposure, alerting failure
  affecting clinical decisions. Page on-call; escalate to leadership;
  customer comms required.
- **Sev2 — high.** Partial degradation, no PHI exposure, no safety
  impact, but customers / users notice. On-call works it.
- **Sev3 — medium.** Internal-only, no users impacted yet. Owner team
  fixes async.
- **Sev4 — low.** Near-miss; document, don't page.

The exact thresholds matter less than the team's shared understanding.

## Roles during an incident

Even small incidents benefit from named roles (Google SRE-book pattern):

- **Incident commander (IC).** Owns coordination, makes decisions, runs
  the call. Doesn't fix.
- **Operations lead.** The hands-on engineer doing the work.
- **Communications lead.** Writes the status updates, talks to users.
- **Scribe.** Writes down the timeline, decisions, hypotheses, actions.

For a small team, one person plays multiple roles, but *naming* them
keeps the work from dropping.

## The first 10 minutes

1. Acknowledge the page.
2. Open an incident channel (`#incident-2026-06-16-cohort-stale` or
   similar) and post a one-line statement of the problem.
3. State the current severity. Re-state if it changes.
4. Open the incident doc. Start the timeline.
5. Loop in the relevant team owners.
6. Make a first mitigation attempt if obvious; otherwise, investigate.

## Mitigate, then fix

Mitigation ≠ fix. Mitigation gets the user back working; the fix
addresses root cause.

Order: mitigation first. A pipeline rolled back to last night's
working build is mitigated; the broken commit can be diagnosed
calmly.

## Communicating during an incident

- Status updates every 30 minutes, even when "no change". Silence is
  worse than admitting nothing's changed.
- Plain language. "We're investigating slow query performance" beats
  "we're seeing elevated p99 latency".
- Affected scope honestly. Don't downplay; users will notice.
- For PHI / safety incidents, legal and compliance are looped in
  early. They have notification deadlines that start ticking from
  discovery (HIPAA breach notification rule:
  [45 CFR 164.404](https://www.ecfr.gov/current/title-45/section-164.404),
  60 days without unreasonable delay).

## Postmortem

After resolution, within 5 business days:

- A blameless postmortem (Google SRE book pattern). Focus on systems,
  not people.
- Timeline of what happened, when, who knew.
- Root cause (or hypothesis).
- Action items: owners, deadlines, tracked.
- Follow-up: review action-item completion within 30 days.

A postmortem that doesn't lead to action is theatre.

## Postmortem template

```
# Incident YYYY-MM-DD <slug>

**Severity:** Sev2
**Duration:** 45 minutes
**Impact:** Cohort gold staleness exceeded SLO for ~30 minutes. No PHI exposure.

## Timeline
- 14:02 — Page fired on cohort gold staleness > 24h
- 14:04 — On-call acknowledged
- 14:07 — Investigation: silver_condition build failed
- 14:18 — Root cause: vocabulary version mismatch from upstream release
- 14:23 — Mitigation: pinned to previous vocabulary version
- 14:47 — Resolved: SLO panel green

## What went well
- Alert fired promptly.
- Runbook covered the symptom.

## What went badly
- We hadn't been notified about the upstream vocabulary release.
- The runbook said "see ticket #123" which didn't exist anymore.

## Action items
- [ ] (alice, 1 week) Subscribe data-platform team to OHDSI release announcements.
- [ ] (bob, 1 week) Refresh runbook; remove stale ticket reference.
- [ ] (carol, 1 month) Add a vocabulary-version check at build time that
      surfaces the mismatch with a clear error message.
```

## The HIPAA Breach Notification Rule

A specific clock starts when you discover a PHI breach affecting more
than 500 people: 60 days to notify HHS, affected individuals, and (often)
the media. Smaller breaches go in an annual report. See
[Privacy / Breach response](../../privacy/breach-response.md).

This isn't an engineering decision; it's a legal one. Loop in legal
and compliance at the first hint a PHI incident is in progress.

## Where to next

[Versioning everything](versioning.md) — the practice that keeps
yesterday's incident from happening again tomorrow.
