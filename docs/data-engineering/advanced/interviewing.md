# Interview prep

> Preparing for a senior biomedical data-engineering interview. The
> shape is "generic senior DE plus regulatory and clinical context".

## The five interview rounds you'll see

1. **Coding.** A 45-minute Python / SQL screening. Standard generic
   data-engineering coding.
2. **SQL deep-dive.** Window functions, CTEs, EXPLAIN reading, query
   tuning. Often with a clinical dataset example (MIMIC-IV, Synthea).
3. **System design.** A 60-minute prompt: "design a system that ingests
   FHIR for a research warehouse" or "design a real-time sepsis
   alerting platform". You drive.
4. **Behavioural.** Past projects, conflicts, decisions, postmortems.
5. **Domain.** "What is FHIR / OMOP / HIPAA / DUA / IRB?" Often by
   someone clinical; the goal is to see whether you can talk to
   stakeholders.

## Coding round

Standard advice applies — practise on LeetCode-like sets,
[interview-cake](https://www.interviewcake.com/), the dbt / pandas /
PySpark mini-problem set on a notebook is a useful warm-up.

Biomedical companies sometimes substitute a take-home: a small dataset
(de-identified or synthetic), a question to answer. Treat it as a
portfolio piece — clean code, tests, README.

## SQL deep-dive

Practise:

- Window functions over a clinical time-series ("most recent HbA1c per
  person").
- Hierarchy walks ("all descendants of T2DM").
- Date arithmetic over visits and observations.
- Reading an `EXPLAIN` and explaining what would be faster.
- Bonus: writing one in pandas / Polars / Spark for comparison.

The interviewer often runs your queries against a real warehouse and
wants to see you correct mistakes interactively.

## System design

A good system-design answer covers, in roughly this order:

1. **Clarify requirements.** What's the source? What scale? What
   latency? Who consumes? What regulated zone?
2. **Sketch the high level.** Bronze / silver / gold. Where the lake
   is, where the warehouse is.
3. **Pick a few tools.** Justify each (not "best", but "fits these
   requirements").
4. **Walk a happy path.** Trace a record from source to consumer.
5. **Stress-test.** What if the source 10×s? What about a schema change?
   What about PHI?
6. **Operations.** Monitoring, on-call, runbook posture.
7. **Compliance.** HIPAA, GDPR, audit, IAM.

Most candidates skip steps 5-7. Step 7 is what makes a biomedical
candidate stand out: a generic senior DE talks scale; a senior
biomedical DE talks scale *and* compliance and audit.

## Behavioural

Have three stories ready:

- A pipeline incident you owned end-to-end. What broke, how you
  mitigated, what changed afterward.
- A trade-off you made with a stakeholder (a clinician asked for X,
  you delivered Y because of Z, here's how the conversation went).
- A decision you regret. (Recovering candor.)

The STAR (Situation, Task, Action, Result) framing works fine; just
practise so you're not 8 minutes into the Situation.

## Domain

You'll get questions like:

- "Explain HIPAA Safe Harbor."
- "Difference between FHIR and OMOP."
- "What's a DUA?"
- "What's the eMERGE Network?"
- "What's a phenotype?"
- "What's the difference between an encounter and a claim?"

Don't bluff. "I haven't worked with X but here's what I think it is"
plus a follow-up question lands better than fabrication. A clinician
interviewer can tell within two questions whether your knowledge is
load-bearing or memorised.

## What to ask the interviewer

You will get the "do you have questions for us" 15 minutes. Useful
ones:

- "Walk me through one recent incident and how it was handled."
- "What's the on-call rotation and how often is the on-call paged?"
- "How are data contracts handled between teams?"
- "What's the org's position on PHI in development environments?"
- "Tell me about the most-painful tech debt."

These reveal more about the team than the standard "what's the culture
like".

## Salary calibration

Biomedical / health-tech roles generally pay less than FAANG generic DE
roles. The gap is real and largely driven by the higher proportion of
non-profit and academic employers. Industry health-tech (pharma,
device, payor analytics, well-funded startups) closes most of the gap.

Calibration sources: [levels.fyi](https://www.levels.fyi/),
[BuiltIn](https://builtin.com/salaries) reports, public salary data
from US health systems (state university systems publish).

## A final note

The senior biomedical DE bar is genuinely high — you're expected to be
strong on engineering *and* fluent with regulation *and* respectful of
clinical context. Few candidates hit all three. Don't fake the parts
you don't have; show curiosity and a learning trajectory. Most hiring
managers in this space remember being on the other side of the table.

## Where to next

You're done with the advanced section. Continue to
[Privacy, security, regulatory](../../privacy/index.md) for the regulated-
data layer that makes biomedicine its own thing.
