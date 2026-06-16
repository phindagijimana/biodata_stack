# Epidemiology — primer

> The "how do we tell whether this exposure causes this outcome" vocabulary
> that every observational EHR study uses, whether or not the authors
> trained as epidemiologists.

## Three study designs

- **Cohort.** Pick a group, follow them forward, record exposure and
  outcome. The pattern most EHR studies emulate.
- **Case-control.** Pick people with the outcome (cases) and people
  without (controls); look back at exposures. Useful for rare outcomes.
- **Cross-sectional.** Snapshot at one time; estimate prevalence and
  associations. Cannot establish temporal sequence; can't claim causation.

The mapping from "study design" to "EHR query":

- A cohort study is a `person`-keyed window over `condition_occurrence`,
  `drug_exposure`, `measurement` from an index date forward.
- A case-control is a *nested* design inside the same warehouse.
- A cross-sectional is a single `WHERE date_between(...)` query.

## Incidence vs. prevalence

- **Prevalence** — proportion of people with the condition *right now*.
  Affected by both how often new cases appear and how long they last.
- **Incidence** — rate of new cases per unit person-time.

Two diseases with the same prevalence can have wildly different
incidences (a chronic condition: high prevalence, low incidence;
short-lived infection: low prevalence, high incidence). Confusing them
muddles every downstream conclusion.

## Cohort entry: index date, washout, look-back

A clean cohort definition pins down four times per person:

- **Index date** — t = 0. The "event" that defines cohort entry
  (diagnosis, prescription, surgery, randomisation).
- **Look-back** — the window *before* index used to characterise the
  patient and apply inclusion / exclusion criteria.
- **Washout** — a sub-window of look-back where the outcome must be
  *absent*, to define an incident (new) cohort vs. prevalent.
- **Follow-up** — the window *after* index where the outcome is counted,
  bounded by event, death, loss-to-follow-up, or end of data.

A diagram on paper for these four windows, with every cohort criterion
annotated to the window it applies to, eliminates ~80% of phenotyping
arguments.

## Biases you will produce, then have to remove

- **Selection bias.** Who got into the cohort depends on the outcome.
  Common when extracting "patients with X" from an EHR — people who left
  the health system are silently excluded.
- **Information bias.** Exposure or outcome is mis-measured. EHR coding
  is famously noisy.
- **Confounding by indication.** People are prescribed a drug because of
  some underlying state that also affects the outcome. The headline
  source of false positives in pharmacoepidemiology.
- **Immortal-time bias.** See the
  [statistics primer](statistics.md).
- **Loss to follow-up / informative censoring.** People who leave the
  cohort differ from people who stay.

## STROBE, RECORD, RECORD-PE

When you write up an observational study, the reporting standards are:

- [STROBE](https://www.strobe-statement.org/) — generic observational
  studies. Checklist of 22 items.
- [RECORD](https://www.record-statement.org/) — extension for routinely
  collected health data.
- [RECORD-PE](https://www.record-statement.org/recordpe.html) — extension
  for pharmacoepidemiology.

Use the relevant checklist as your methods-section outline. The reviewers
will.

## Target trial emulation

Recent observational EHR research is increasingly framed as **target
trial emulation**: design the randomised trial you wish you could run,
then approximate it with observational data. Hernán & Robins formalise the
approach in
[*Causal Inference: What If*](https://miguelhernan.org/whatifbook)
(free online).

Two practical wins:

- Forces you to specify the index date *before* looking at outcomes.
- Forces you to specify what the comparison group is, eliminating
  most "compared to what" hand-waving.

## What you should be able to do after this primer

- Distinguish incidence and prevalence in a paper.
- Draw the four windows (look-back, washout, follow-up) on paper for a
  proposed study.
- Identify which of the named biases each design choice protects against.
- Open the STROBE checklist and tick items as you write a methods section.

## Where to next

[Clinical workflow primer](clinical-workflow.md) — the operational layer
under all of this.
