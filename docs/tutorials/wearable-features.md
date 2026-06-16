# Wearable feature engineering

> Accelerometer → activity features → small ML model. The
> engineering shape for digital-health data.

## Data

Two options:

- **UK Biobank wrist accelerometer.** ~100k participants, 7-day
  continuous tri-axial accelerometry at 100 Hz. Application required.
- **PhysioNet PPGSynth or similar synthetic / open dataset** for
  practice without credentialing.

## Step 1 — raw signal

A raw accelerometer record is a 100 Hz tri-axial time series:

```
time, x, y, z
0.00, 0.012, -0.987, 0.143
0.01, 0.011, -0.985, 0.144
...
```

For one 7-day record at 100 Hz: ~60M rows. Manage with Parquet +
Polars / DuckDB; pandas will struggle.

## Step 2 — non-wear detection

Use the [van Hees algorithm](https://doi.org/10.1371/journal.pone.0061691)
or the GGIR equivalent: detect long stretches of low signal variance
characteristic of a device on a table.

```python
import polars as pl

def detect_nonwear(df: pl.DataFrame, window_min: int = 60) -> pl.DataFrame:
    """Flag 60-minute windows with very low variance in all three axes."""
    return (
        df.with_columns(
            (pl.col("x").rolling_std(6000).fill_null(0) < 0.01).alias("low_x"),
            (pl.col("y").rolling_std(6000).fill_null(0) < 0.01).alias("low_y"),
            (pl.col("z").rolling_std(6000).fill_null(0) < 0.01).alias("low_z"),
        )
        .with_columns(
            (pl.col("low_x") & pl.col("low_y") & pl.col("low_z")).alias("nonwear")
        )
    )
```

Non-wear time must be modeled as missing, not zero activity.

## Step 3 — Euclidean Norm Minus One (ENMO)

The standard summary signal:

```
ENMO_t = max(0, sqrt(x_t^2 + y_t^2 + z_t^2) - 1)
```

Subtracting 1 removes gravity; the max-0 floors at zero (since
short-term sub-1g readings represent only noise in this context).

```python
df = df.with_columns(
    pl.max_horizontal(
        ((pl.col("x")**2 + pl.col("y")**2 + pl.col("z")**2).sqrt() - 1),
        pl.lit(0.0),
    ).alias("enmo")
)
```

## Step 4 — features

Per-day:

- Total ENMO (a proxy for total physical activity).
- Time in moderate-to-vigorous physical activity (MVPA): minutes
  with ENMO > 100 mg.
- Time in sedentary: minutes with ENMO < 30 mg.
- Sleep estimate via algorithm (cosinor, van Hees sleep algorithm).
- Number of bouts ≥ 10 min of MVPA.

```python
def daily_features(df: pl.DataFrame) -> pl.DataFrame:
    return (
        df.group_by_dynamic("time", every="1d")
        .agg(
            pl.col("enmo").sum().alias("total_enmo"),
            (pl.col("enmo") > 0.1).sum().alias("mvpa_minutes"),
            (pl.col("enmo") < 0.03).sum().alias("sedentary_minutes"),
            pl.col("nonwear").sum().alias("nonwear_minutes"),
        )
    )
```

## Step 5 — circadian rhythm

Fit a 24-hour cosinor to the per-minute ENMO:

```python
import numpy as np

t_minutes = df["time"].dt.hour() * 60 + df["time"].dt.minute()
omega = 2 * np.pi / (24 * 60)

# Linear regression: ENMO ~ mesor + amplitude*cos(omega*t - acrophase)
X = np.column_stack([np.ones_like(t_minutes), np.cos(omega * t_minutes), np.sin(omega * t_minutes)])
beta, *_ = np.linalg.lstsq(X, df["enmo"].to_numpy(), rcond=None)
mesor, c, s = beta
amplitude = np.hypot(c, s)
acrophase_min = (np.arctan2(s, c) / omega) % (24*60)
```

The cosinor parameters (mesor, amplitude, acrophase) are themselves
features.

## Step 6 — small ML model

Pair the features with a phenotype (e.g., a cohort label of cardiovascular
event in next 5 years from the linked EHR). Site-aware train / test
split. Logistic regression or boosting.

```python
import polars as pl
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

features = ...  # daily features, aggregated per person
y = ...        # phenotype label

model = LogisticRegression(max_iter=1000)
model.fit(features.loc[train_idx], y[train_idx])
print(roc_auc_score(y[test_idx], model.predict_proba(features.loc[test_idx])[:, 1]))
```

## What you should and shouldn't conclude

A research-grade wearable activity model can predict cardiovascular
risk; the literature confirms this
([Strain et al. 2020](https://doi.org/10.1093/eurheartj/ehaa468)).

But:

- Consumer-grade activity measures are *not* validated for clinical
  prediction. They're calibrated for behavioural feedback.
- A model trained on UK Biobank wrist data does not generalise to
  Apple Watch, Fitbit, or smartphone-IMU data without recalibration.
- Wear-time / non-wear handling dominates the noise floor of any
  result.

## Where to next

[Capstone](capstone.md) — putting it all together.
