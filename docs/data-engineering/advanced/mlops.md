# MLOps overlap

> Where data engineering meets ML serving. The pipelines that train,
> evaluate, deploy, and monitor clinical models live half in the DE
> world and half in the ML world.

## The MLOps lifecycle

```mermaid
flowchart LR
    A[Feature engineering] --> B[Train]
    B --> C[Eval]
    C --> D[Register]
    D --> E[Deploy]
    E --> F[Monitor]
    F --> A
```

Each step has artefacts a DE platform produces or consumes:

- **Feature engineering** — DE territory. Aggregations, joins, derived
  features over patient histories.
- **Train** — ML territory. Data engineer's job is to deliver the
  training data as a reproducible, versioned dataset.
- **Eval** — joint. Held-out test set, calibration plots, fairness
  metrics. Data engineer ensures the splits are right (site-aware, no
  patient overlap, no future leakage).
- **Register** — joint. The model + metadata + training data version
  are pinned together.
- **Deploy** — increasingly DE-adjacent. Serving infrastructure, feature
  store, version routing.
- **Monitor** — DE territory. Input drift, output drift, calibration
  drift.

## Feature stores

A feature store is a system that:

- Computes features once.
- Serves them for both training (offline, batch) and inference (online,
  low-latency) in a way that guarantees the two are computed identically.
- Versions features and tracks freshness.

[Feast](https://feast.dev/), [Tecton](https://www.tecton.ai/),
[Hopsworks](https://www.hopsworks.ai/), [Featureform](https://featureform.com/),
and Databricks / Snowflake-native feature stores all implement this.

For clinical ML, training-serving skew is the biggest source of silent
failure: a feature computed differently at training time vs. inference
time. A feature store eliminates this by *definition*.

## Model registry

A registry tracks:

- Model artefact (weights, code).
- Metadata (training data version, training run ID, metrics).
- Stage (dev / staging / production / archived).
- Approver / approval timestamp.

[MLflow](https://mlflow.org/), [Weights & Biases](https://wandb.ai/site),
[Databricks MLflow](https://www.databricks.com/product/managed-mlflow),
[Vertex AI Model Registry](https://cloud.google.com/vertex-ai/docs/model-registry/introduction),
SageMaker.

For regulated clinical models, the registry doubles as the audit trail:
"which model version was running on date D, against which data."

## Monitoring

For an in-production clinical model, you monitor:

- **Input drift.** Distribution of inputs vs. training distribution.
  KL, PSI, Wasserstein.
- **Output drift.** Distribution of predictions.
- **Calibration.** Are predicted probabilities still well-calibrated?
- **Performance.** With labels, the AUROC / AUPRC / Brier; without
  labels, proxies.
- **Fairness.** Per-subgroup performance.

Drift detection tools: [Evidently AI](https://www.evidentlyai.com/),
[Arize](https://arize.com/), [WhyLabs](https://whylabs.ai/),
[Fiddler](https://www.fiddler.ai/).

For clinical models, you also need:

- **Subgroup analyses.** By race, sex, age, site. Required by the
  [EHDS / EU AI Act / FDA SaMD](https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-and-machine-learning-software-medical-device).
- **Calibration monitoring as a clinical safety signal.** Mis-calibration
  in clinical models harms patients.

## Versioning everything for ML

For an ML run to be reproducible later, version:

- Training data (dataset version, snapshot, hash).
- Feature definitions (feature store, version).
- Code (git SHA).
- Hyperparameters (config file).
- Random seeds.
- Library versions (lock file).
- Hardware (GPU type and count).
- Model artefact (checksum).

The manifest pattern from [Concepts in depth](../concepts.md) applies
directly.

## The regulatory layer

For models intended to influence clinical decisions:

- **FDA SaMD pathway** in the US (510(k), De Novo, PMA).
- **CE / MDR Class IIa or IIb** in the EU.
- **TGA, PMDA, NMPA, Health Canada** for other jurisdictions.
- **EU AI Act high-risk classification** (effective 2026-2027).

Each requires more than a CI pipeline — it requires a Quality Management
System (ISO 13485) and a Software Lifecycle (IEC 62304). The ML / DE
infrastructure is a small part of that. See
[Privacy / IRB & ethics](../../privacy/irb-ethics.md) for the research
ethics angle and the
[evaluation pitfalls chapter](../../ai/evaluation.md) for what makes a
defensible evaluation.

## Where to next

[Disaster recovery](disaster-recovery.md) — when things go very wrong.
