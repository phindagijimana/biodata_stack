# MIMIC-IV cohort extraction

> Build an ICU sepsis cohort from MIMIC-IV and fit a baseline
> mortality model.

## Prerequisites

- MIMIC-IV access: PhysioNet credentialing + CITI training + DUA
  signed. The 100-patient demo at
  <https://physionet.org/content/mimic-iv-demo/> is public if you
  haven't credentialed yet.
- A PostgreSQL instance (or DuckDB, since MIMIC publishes Parquet).
- Working through this handbook's
  [Getting started](../getting-started/index.md).

## Step 1 — load MIMIC into DuckDB

The MIMIC-IV demo ships as CSV; load it into DuckDB:

```python
import duckdb
con = duckdb.connect("mimic.duckdb")
con.execute("""
  CREATE SCHEMA IF NOT EXISTS mimic;
  CREATE TABLE mimic.patients   AS FROM 'demo/hosp/patients.csv.gz';
  CREATE TABLE mimic.admissions AS FROM 'demo/hosp/admissions.csv.gz';
  CREATE TABLE mimic.icustays   AS FROM 'demo/icu/icustays.csv.gz';
  CREATE TABLE mimic.diagnoses  AS FROM 'demo/hosp/diagnoses_icd.csv.gz';
  CREATE TABLE mimic.labevents  AS FROM 'demo/hosp/labevents.csv.gz';
  CREATE TABLE mimic.chartevents AS FROM 'demo/icu/chartevents.csv.gz';
""")
```

## Step 2 — Sepsis-3 cohort

Apply [Sepsis-3](https://doi.org/10.1001/jama.2016.0287) (suspected
infection + SOFA score ≥ 2):

```sql
WITH suspected_infection AS (
  -- Antibiotic + culture order within 24h
  SELECT subject_id, hadm_id, MIN(charttime) AS si_time
  FROM ...
  GROUP BY subject_id, hadm_id
),

sofa_jumps AS (
  -- SOFA increase ≥ 2 in window [si_time - 48h, si_time + 24h]
  SELECT subject_id, hadm_id
  FROM ...
),

sepsis_cohort AS (
  SELECT si.* FROM suspected_infection si
  JOIN sofa_jumps sj USING (subject_id, hadm_id)
)
SELECT * FROM sepsis_cohort;
```

Full implementation: [MIMIC-Code repo](https://github.com/MIT-LCP/mimic-code)
maintains the canonical SQL. Copy from there; don't roll your own
SOFA — it has subtle scoring rules.

## Step 3 — features

For each cohort member, extract baseline features:

- Demographics (age at index, sex).
- Comorbidities (Charlson index from diagnoses table).
- First 24h vital signs aggregates (min, max, mean for HR, MAP, RR,
  SpO2, temp).
- First 24h lab aggregates (lactate, creatinine, bilirubin, platelets,
  white count).

```python
import pandas as pd

baseline = pd.read_sql(
    "SELECT * FROM cohort_first24h_features",
    con,
)
```

## Step 4 — outcome

In-hospital mortality:

```sql
SELECT c.subject_id, c.hadm_id,
       CASE WHEN p.deathtime IS NOT NULL THEN 1 ELSE 0 END AS death
FROM sepsis_cohort c
LEFT JOIN mimic.admissions p USING (subject_id, hadm_id);
```

## Step 5 — split, model, evaluate

```python
from sklearn.model_selection import GroupShuffleSplit
import xgboost as xgb
from sklearn.metrics import roc_auc_score, brier_score_loss

# Split by subject so a patient never appears in both train and test
splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
train_idx, test_idx = next(splitter.split(X, y, groups=baseline["subject_id"]))

model = xgb.XGBClassifier(n_estimators=300, max_depth=4, learning_rate=0.05)
model.fit(X[train_idx], y[train_idx])

pred = model.predict_proba(X[test_idx])[:, 1]
print(f"AUROC: {roc_auc_score(y[test_idx], pred):.3f}")
print(f"Brier: {brier_score_loss(y[test_idx], pred):.3f}")
```

## Step 6 — calibration

```python
from sklearn.calibration import calibration_curve
import matplotlib.pyplot as plt

prob_true, prob_pred = calibration_curve(y[test_idx], pred, n_bins=10)
fig, ax = plt.subplots(figsize=(4, 4))
ax.plot([0, 1], [0, 1], "--", color="gray")
ax.plot(prob_pred, prob_true, marker="o")
ax.set_xlabel("Predicted probability")
ax.set_ylabel("Observed frequency")
ax.set_title("Calibration — sepsis mortality")
fig.tight_layout()
fig.savefig("outputs/calibration.png", dpi=120)
```

## Step 7 — subgroup analysis

```python
for subgroup_col, subgroup_name in [("gender", "sex"), ("age_bucket", "age")]:
    for g in baseline.iloc[test_idx][subgroup_col].unique():
        mask = baseline.iloc[test_idx][subgroup_col] == g
        if mask.sum() < 10:
            continue
        auc = roc_auc_score(y[test_idx][mask], pred[mask])
        print(f"{subgroup_name}={g}: n={mask.sum()}, AUROC={auc:.3f}")
```

Subgroup disparities are common; the
[evaluation pitfalls chapter](../ai/evaluation.md) covers what to do
about them.

## What you should not conclude

A 100-patient demo is far too small for any clinical claim. The
exercise is engineering — the cohort logic, the SQL, the leak-free
split — not the epidemiology. Re-running on full MIMIC-IV
(~70k stays) gives meaningful numbers.

## Where to next

[Synthea FHIR → OMOP pipeline](synthea-pipeline.md) — the
ETL-engineering counterpart.
