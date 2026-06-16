# Evaluation pitfalls

> The failure modes that separate a defensible clinical model from a
> published-but-broken one. The single most important chapter in this
> section.

## Why this is hard

A generic ML model that's "wrong on average" annoys users. A clinical
ML model that's "wrong on average" can be a public-health event.
Evaluation in biomedicine therefore carries a heavier burden than in
most ML applications.

The journal landscape has settled on a few mandatory reporting
standards:

- [**TRIPOD+AI**](https://www.equator-network.org/reporting-guidelines/tripod-statement/)
  (Collins et al. 2024,
  [10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378))
  — transparent reporting of prediction models including AI.
- [**STARD-AI**](https://www.equator-network.org/reporting-guidelines/stard/)
  — diagnostic accuracy studies.
- [**CONSORT-AI**](https://www.equator-network.org/reporting-guidelines/consort-ai/)
  — clinical trials of AI interventions.
- [**SPIRIT-AI**](https://www.equator-network.org/reporting-guidelines/spirit-ai/)
  — AI trial protocols.

Use the checklist that applies to your work. Reviewers will.

## The classic eight pitfalls

### 1. Train-test leakage

Splitting at the wrong granularity. Patient-level data split at the
*row* level so the same patient lands in train and test. The model
learns the patient, not the disease.

The cure: split at the patient level, never lower. For trial data,
split at the trial level if you care about generalisation across
trials.

### 2. Site / scanner leakage

Train on multiple sites; split randomly; test set has rows from every
training site; model learns site idiosyncrasies. Apparent AUROC of
0.95 collapses at the next hospital.

The cure: held-out external sites. See site-aware split in the
[tabular EHR chapter](tabular-ehr.md).

### 3. Label leakage

A feature contains information that wouldn't be available at prediction
time. The classic: a "discharge disposition" feature in a predict-
mortality model — discharge disposition is set *after* the outcome
is known.

The cure: explicitly model the prediction time. Every feature must be
available before the prediction time, and you must enforce this in
code.

### 4. Selection bias

Cohort selected on a criterion that's correlated with the outcome. A
"patients with HbA1c measured" cohort selects for patients with
suspected diabetes — much higher rates than the general population.
The model predicts diabetes "perfectly" but only because the cohort
was already enriched.

The cure: define cohort with criteria that are independent of the
outcome; or report performance against a population-representative
denominator.

### 5. Survivor bias

A retrospective cohort starting at "diagnosis" misses patients who
died before being seen. Apparent mortality rates lower than population.

The cure: target-trial emulation framing.
[Causal Inference: What If](https://miguelhernan.org/whatifbook).

### 6. Immortal-time bias

Cohort definition makes part of follow-up "immortal" by construction.
A "patients on drug X for ≥ 30 days" cohort has 30 days of guaranteed
survival baked in.

Suissa (2008),
[10.1093/aje/kwm324](https://doi.org/10.1093/aje/kwm324).

The cure: clock starts at index, not at "criteria met".

### 7. Calibration ignored

The model discriminates (AUROC) but is mis-calibrated. Predictions of
30% actually correspond to 70% observed rate. Clinically dangerous.

The cure: reliability diagrams, ECE, Brier score, Hosmer-Lemeshow.
TRIPOD-AI requires calibration reporting.

### 8. Subgroup performance not reported

Average performance hides subgroup harms. The
[Obermeyer paper](https://doi.org/10.1126/science.aax2342) on
algorithmic racial bias is the canonical example.

The cure: report performance per race, sex, age, site, payer.
Investigate disparities; document mitigations or limits.

## Three deeper pitfalls

### 9. Outcome shift

A model trained on 2018-2020 data deployed in 2025 may face a different
disease prevalence, treatment landscape, or coding convention. SARS-
CoV-2 changed many clinical baselines mid-pipeline.

The cure: continuous monitoring (see
[MLOps overlap](../data-engineering/advanced/mlops.md)), and a
predetermined-change-control plan if regulated.

### 10. Optimistic test-set re-use

Pick the model on the test set; report the test-set performance.
That number is no longer an out-of-sample estimate.

The cure: a held-out lockbox set that is touched once, at the end.

### 11. Hyperparameter overfitting

The "test set" was used to tune hyperparameters. Same pitfall as 10.

The cure: a separate validation set for tuning, a separate test set
for reporting. For small data: nested cross-validation.

## Decision-theoretic evaluation

Beyond AUROC and calibration: the model's effect on a decision.

- **Decision curve analysis** (Vickers & Elkin 2006,
  [10.1177/0272989X06295361](https://doi.org/10.1177/0272989X06295361))
  — net benefit across treatment-threshold probabilities.
- **Number-needed-to-screen / NNT** — clinical actionability.
- **Calibration in the large + calibration slope** — joint reporting.

For a model intended to influence treatment, decision-curve analysis
is increasingly the expected evaluation. AUROC of 0.85 alone does not
justify a deployment.

## Failure modes specific to LLMs in clinical text

- **Plausible hallucination.** A confident wrong answer indistinguishable
  from a confident right one.
- **Training-data contamination.** USMLE-style benchmark questions in
  the training data; benchmark scores no longer measure generalisation.
- **Prompt sensitivity.** Same question, slightly different phrasing,
  different answer.
- **Tool-use brittleness.** Retrieval-augmented systems fail in
  retrievers without the LLM noticing.

For evaluation:

- Manual clinical review on a held-out, prospectively-curated test
  set.
- Multiple raters with adjudication.
- Document training-data contamination explicitly.
- Report inter-rater agreement.

## Open the box

A defensible clinical-model paper / report includes:

- Architecture, hyperparameters, training data version.
- Training data lineage to the source FHIR / OMOP records (so
  reviewers can verify).
- Splits (with site / patient breakdown).
- AUROC, AUPRC, calibration, Brier, decision-curve.
- Subgroup performance.
- External validation result.
- Failure-mode analysis.
- Comparison to current standard of care.
- Statement of who can / can't use the model and under what conditions.

Without all of these, the model is research, not infrastructure.

## Where to next

You've finished the AI/ML section. Continue to
[Computing](../computing/index.md) for the infrastructure layer
underneath, or [Tutorials](../tutorials/index.md) for runnable
end-to-end walk-throughs.
