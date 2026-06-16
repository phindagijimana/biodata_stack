# Statistics — primer

> For engineers and ML folks who can write a t-test but couldn't pass a
> biostatistics qualifier. The vocabulary the clinical statisticians on
> your project will use.

## Three statistical cultures

The clinical-research world has three overlapping statistical traditions
and they use the same words differently.

- **Frequentist** — *p*-values, confidence intervals, Type I/II error,
  power. The default in regulated research and most published trials.
- **Bayesian** — posterior distributions, credible intervals, prior /
  likelihood. Growing in adaptive trials and rare-disease.
- **ML / predictive** — accuracy, AUC, calibration, generalisation. The
  default in CS-trained ML labs; gets traction in clinical settings only
  once it learns to speak the other two.

If you're a "calibration plot" person walking into a "p < 0.05" room,
expect mutual incomprehension at first. Read [Steyerberg's
*Clinical Prediction Models*](https://doi.org/10.1007/978-3-030-16399-0)
for a Rosetta stone.

## Effect measures you'll see in clinical data

| Measure | Used for | Example sentence |
|---------|----------|------------------|
| Risk ratio (RR) | Cumulative risk over a period | "RR of MI at 5 years was 1.4 (95% CI 1.2-1.6)." |
| Odds ratio (OR) | Cross-sectional / case-control | "OR for diabetes given obesity was 2.1." |
| Hazard ratio (HR) | Time-to-event analysis | "HR for death on the new drug was 0.78." |
| Absolute risk difference | Public-health framing | "5 fewer events per 1,000 patient-years." |
| Number needed to treat (NNT) | Clinical framing | "NNT to prevent one MI was 23." |

OR ≠ RR. They diverge as the outcome becomes common. Confusing the two is
the most common methodological error in observational EHR studies.

## Survival analysis vocabulary

You will read these terms in every cohort study.

- **Time-to-event** — time from index date until either event or censoring.
- **Censoring** — the event hasn't happened *yet* at the end of follow-up,
  not that it never happens.
- **Kaplan-Meier curve** — the standard survival visualization. Read
  Kaplan & Meier (1958),
  [10.1080/01621459.1958.10501452](https://doi.org/10.1080/01621459.1958.10501452).
- **Cox proportional-hazards model** — the standard regression for
  time-to-event with covariates. Cox (1972),
  [10.1111/j.2517-6161.1972.tb00899.x](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x).
- **Competing risks** — when one outcome (e.g., death from another cause)
  prevents the outcome of interest. Standard Cox is wrong here; use
  Fine-Gray.
- **Immortal time bias** — the cohort entry definition makes a patient
  artificially "immortal" for part of follow-up. Catches every team at
  least once. See Suissa (2008),
  [10.1093/aje/kwm324](https://doi.org/10.1093/aje/kwm324).

## Causal-inference vocabulary

Modern observational EHR studies lean heavily on causal-inference language.

- **Counterfactual / potential outcome** — the outcome that would have
  happened under treatment vs. control for the same patient.
- **Confounding** — a variable that affects both treatment assignment and
  outcome.
- **Propensity score** — modelled probability of treatment given
  covariates. Used for matching, weighting (IPTW), or stratification.
- **Target trial emulation** — frame an observational analysis as the
  randomised trial you would have run. [Hernán & Robins, *Causal
  Inference: What If*](https://miguelhernan.org/whatifbook), 2020 — free.

## What you should be able to do after this primer

- Distinguish risk ratio, odds ratio, hazard ratio in writing.
- Read a Kaplan-Meier curve.
- Identify censoring in a dataset description.
- Spot an immortal-time-bias trap in a cohort definition.

The [AI / evaluation pitfalls chapter](../../ai/evaluation.md) leans on all
of this.

## Where to next

[Probability](probability.md), [Linear algebra](linear-algebra.md), or
straight to the [biology primer](biology.md) — depending on what you skip.
