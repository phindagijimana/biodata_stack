# Tabular EHR models

> Risk scores, readmission prediction, sepsis early-warning, mortality.
> The most common shape of clinical ML in production.

## The standard problem

> Given a patient's structured EHR history up to time t, predict
> probability of outcome Y in the next Δt.

Concrete examples:

- 30-day readmission after a hospital discharge.
- In-hospital sepsis within the next 6 hours
  (e.g., [SEPSIS-3](https://doi.org/10.1001/jama.2016.0287)).
- 1-year mortality after a diagnosis.
- 5-year MACE (Major Adverse Cardiovascular Events).
- Acute kidney injury within 48 hours
  ([Tomašev et al. 2019](https://doi.org/10.1038/s41586-019-1390-1)).

## Data shape

A *patient-time* slice. For each (person, prediction time), build a
feature vector summarising history up to that time and a binary or
time-to-event label.

Building patient-time slices well is mostly SQL — window functions
over OMOP `condition_occurrence`, `drug_exposure`, `measurement`,
`observation_period`.

A typical feature set has dozens of static features (demographics,
chronic conditions) and hundreds of time-windowed features (drug
counts in last 90d, last 5 HbA1c values, slope of eGFR).

## Models that work

For most clinical tabular problems:

- **Gradient boosting** ([XGBoost](https://xgboost.readthedocs.io/),
  [LightGBM](https://lightgbm.readthedocs.io/),
  [CatBoost](https://catboost.ai/)) — the default. Strong, calibratable,
  interpretable.
- **Penalised logistic regression** — for low-data settings, or when
  interpretability is paramount.
- **Survival models** — Cox proportional hazards, [Random Survival
  Forests](https://www.randomforestsrc.org/), DeepSurv. For time-to-event
  outcomes.
- **Deep tabular models** — TabNet, FT-Transformer, NODE. Sometimes
  beat boosting; usually don't. The literature has settled around
  "tree boosting is competitive at most tabular scales"
  ([Grinsztajn et al. 2022](https://doi.org/10.48550/arXiv.2207.08815)).

For sequential clinical data (irregular time series):

- Self-attention / transformer architectures (BERT-style on token
  sequences of clinical events). Examples:
  [BEHRT](https://doi.org/10.1038/s41598-020-62922-y),
  [Med-BERT](https://doi.org/10.1038/s41746-021-00455-y),
  [TransformEHR](https://doi.org/10.1038/s41746-023-00879-8).
- RNNs / LSTMs for low-resource regimes.

## Calibration

A model that predicts 30% risk should be correct 30% of the time across
patients it predicts 30% for. *Discrimination* (AUROC) does not imply
*calibration*. A well-discriminating but poorly-calibrated model
mis-allocates clinical resources.

Tools: reliability diagrams, expected calibration error (ECE),
Brier score. Platt scaling and isotonic regression are post-hoc
recalibration methods.

For clinical models, calibration is often more important than the
ROC headline. The
[TRIPOD+AI guidelines](https://www.equator-network.org/reporting-guidelines/tripod-statement/)
(Collins et al. 2024,
[10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378))
make calibration reporting mandatory.

## Site / split strategy

For a multi-site dataset, *never* split by patient alone — split by
site, by patient within site, and validate cross-site.

```
site A: train (70% of patients) + validate (30%)
site B: train (70%) + validate (30%)
site C: held out entirely — external validation
```

A model that does well within site but degrades at site C is the
norm, not the exception. Reporting only the in-site result and
calling it "validated" is a paper-killer in 2026 review.

## Static external validation

The [TRIPOD-AI](https://www.tripod-statement.org/) update requires
external validation on a temporally and/or geographically distinct
dataset. The acid test is "if I deploy this model elsewhere, does it
still work".

Most published clinical-prediction models fail external validation
([Collins et al. 2015](https://doi.org/10.7326/M14-0698) on TRIPOD's
original survey; updated work continues to find the same pattern).

## Fairness

Subgroup performance differences in clinical prediction models can
encode and amplify disparities. The 2019 paper
[Obermeyer et al., *Science*](https://doi.org/10.1126/science.aax2342)
on algorithmic racial bias in a healthcare risk-prediction model is
the case study every practitioner should read.

Required diagnostics:

- Per-race, per-sex, per-age performance (AUROC + calibration).
- Per-site performance.
- Per-payer performance, where relevant (proxy for healthcare access).

A model that performs well on average but poorly for one subgroup may
still be the right deployment — *if* the failure mode is documented
and clinically acceptable. The default assumption should not be that
average performance is enough.

## Causality vs. prediction

A predictive model is not a causal model. "Patients on metformin live
longer" is a predictive statement; "metformin causes longer life"
requires confounding adjustment, target-trial framing, sensitivity
analysis.

For a deployment that influences treatment decisions, you cannot rely
on a purely predictive model — you have to address treatment-by-
indication confounding. [Causal Inference: What If](https://miguelhernan.org/whatifbook).

## Deployment

Deploying a clinical model adds:

- Integration with the EHR (FHIR Subscription / SubscriptionTopic,
  CDS Hooks).
- Versioning, registry, monitoring — see
  [MLOps overlap](../data-engineering/advanced/mlops.md).
- Regulatory pathway if it influences clinical decisions (FDA SaMD,
  EU MDR, EU AI Act high-risk).
- Clinical-validation study, not just statistical validation.
- Implementation science — workflow integration, alert fatigue,
  override patterns.

A model that's never integrated into clinical workflow is a science
project, not a clinical tool.

## Where to next

[Evaluation pitfalls](evaluation.md) — the failure modes that
specifically bite clinical models.
