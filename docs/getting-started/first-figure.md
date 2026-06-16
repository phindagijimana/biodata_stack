# 4. Your first cohort figure

The pipeline produced two tidy Parquet tables. Now we'll use them to answer
a small question: **what fraction of patients in each 10-year age bucket
carry a diabetes diagnosis?**

## Read the tables

```python
import pyarrow.parquet as pq
import pandas as pd

person = pq.read_table("outputs/synthea-tiny/person.parquet").to_pandas()
condition = pq.read_table("outputs/synthea-tiny/condition.parquet").to_pandas()

print(person.head())
print(condition.head())
```

`person` has one row per person: `person_id`, `gender`, `birth_date`.
`condition` has one row per recorded condition occurrence: `person_id`,
`code_system`, `code`, `code_display`, `onset_date`.

## Define the cohort

```python
DIABETES_SNOMED = {
    "44054006",   # Diabetes mellitus type 2
    "73211009",   # Diabetes mellitus
    "359642000",  # Diabetes mellitus type 1
}

diabetic_ids = set(
    condition.loc[
        (condition["code_system"] == "http://snomed.info/sct")
        & condition["code"].isin(DIABETES_SNOMED),
        "person_id",
    ]
)
```

Three lessons in three lines:

1. **Always pair `code` with `code_system`.** A SNOMED `73211009` and an
   ICD-10-CM `73211009` are not the same concept. (ICD-10-CM doesn't even
   issue codes in that form; the point is, never assume.)
2. **Cohort definitions are sets of codes.** Diabetes is not one code, it's
   a code list. In a real cohort study you'd use a curated valueset from
   [VSAC](https://vsac.nlm.nih.gov/) or an OHDSI concept set, not a
   hand-rolled three-entry set.
3. **Phenotype != billing code.** A patient with a *Condition* recorded
   could still be a false positive (coding error, ruled-out diagnosis).
   See the [eMERGE phenotype library](https://emerge-network.org/) for what
   a real phenotype definition looks like.

## Bucket by age

```python
person["birth_date"] = pd.to_datetime(person["birth_date"])
person["age"] = (pd.Timestamp("2025-01-01") - person["birth_date"]).dt.days // 365
person["age_bucket"] = (person["age"] // 10 * 10).astype("Int64")
person["has_diabetes"] = person["person_id"].isin(diabetic_ids)

summary = (
    person.groupby("age_bucket")
    .agg(n=("person_id", "count"), n_diabetes=("has_diabetes", "sum"))
    .assign(prevalence=lambda d: d["n_diabetes"] / d["n"])
    .reset_index()
)
print(summary)
```

## Plot it

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6, 3.5))
ax.bar(summary["age_bucket"].astype(str), summary["prevalence"])
ax.set_xlabel("Age bucket")
ax.set_ylabel("Diabetes prevalence")
ax.set_title("Synthea tiny — diabetes prevalence by age bucket")
fig.tight_layout()
fig.savefig("outputs/synthea-tiny/prevalence.png", dpi=120)
```

## What you should not conclude

You should *not* read off "diabetes prevalence rises with age" from this
figure. Synthea is a synthetic generator with built-in prevalence priors,
and your sample is 10 patients. The exercise is about the *pipeline*, not
the epidemiology.

A real prevalence estimate needs, at minimum:

- A defensible cohort definition (valueset + index date + inclusion /
  exclusion criteria).
- A defensible denominator (who counts as "at risk").
- Confidence intervals.
- A pre-registered analysis plan or a sensitivity analysis.
- Honest accounting for missingness and censoring.

That's [tabular EHR models](../ai/tabular-ehr.md) and
[evaluation pitfalls](../ai/evaluation.md).

## Where to next

You've now done the whole loop: raw bundles → tidy tables → cohort
selection → figure. From here:

- For depth on each engineering step, start at
  [Data engineering / Foundations](../data-engineering/foundations.md).
- For depth on the data shapes, start at
  [Modalities / EHR & claims](../modalities/ehr.md) and
  [Standards / FHIR](../standards/fhir.md).
- For a curated sequence, pick a [reading path](../paths/index.md).
