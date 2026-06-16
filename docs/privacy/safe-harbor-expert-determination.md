# Safe Harbor vs Expert Determination

> The two routes to HIPAA-de-identified data. Knowing which one your
> dataset took determines what you can do with it.

## The two paths

HIPAA §164.514(b) gives two routes:

- **(b)(1) Expert Determination.** A qualified statistical /
  scientific expert determines that the risk that the information could
  be used, alone or in combination with other reasonably available
  information, to identify an individual is "very small". The expert
  documents the analysis and methods.
- **(b)(2) Safe Harbor.** 18 specified identifiers are removed, *and*
  the covered entity has no actual knowledge that the remaining
  information could identify an individual.

Once data has gone through either path, it's no longer PHI; HIPAA's
restrictions no longer apply. State laws and ethical obligations may
still apply.

## The Safe Harbor 18

Per [§164.514(b)(2)(i)](https://www.ecfr.gov/current/title-45/section-164.514#p-164.514(b)(2)(i))
— the identifiers that must be removed:

| # | Identifier |
|---|------------|
| A | Names |
| B | All geographic subdivisions smaller than a state (street, city, county, precinct, ZIP) — except first 3 digits of ZIP if the geographic unit so formed contains > 20,000 people |
| C | All elements of dates (except year) directly related to an individual, including dates of birth, admission, discharge, death; and all ages over 89 must be aggregated to 90+ |
| D | Telephone numbers |
| E | Fax numbers |
| F | Email addresses |
| G | Social security numbers |
| H | Medical record numbers |
| I | Health plan beneficiary numbers |
| J | Account numbers |
| K | Certificate / license numbers |
| L | Vehicle identifiers (including plates) |
| M | Device identifiers and serial numbers |
| N | URLs |
| O | IP addresses |
| P | Biometric identifiers (finger / voice prints) |
| Q | Full-face photos and comparable images |
| R | Any other unique identifying number, characteristic, or code (catch-all) |

Plus the "no actual knowledge" clause — if you know that the remaining
combination is identifying, the data is not Safe-Harbor-de-identified
even though all 18 are removed.

## Implementing Safe Harbor

For tabular EHR data, Safe Harbor is implementable as a strict
column-and-row transform:

- Drop or null: A, D-O, R columns by name + R columns by allow-list.
- Generalise: B to ZIP3 (verifying the ZIP3 has > 20k residents per
  Census).
- Truncate: C to year; cap age at 90+.
- Mask: Q (faces) at the pixel level for any imaging.
- P, biometrics: drop, full-stop.

The result is a deterministically de-identified dataset.

## Implementing Expert Determination

Used when Safe Harbor would destroy research utility. For example:

- You need dates to month, not year, for a temporal analysis.
- You need ZIP5 for a geocoded study.
- You need full age including 90+.
- You're releasing imaging without defacing.

An expert (typically a biostatistician with documented qualifications)
quantifies the re-identification risk under a defined attack model and
documents the analysis. Methods include:

- k-anonymity / l-diversity / t-closeness on quasi-identifiers.
- Differential-privacy noise calibrated to a target risk.
- Generalisation hierarchies with risk simulations.

HHS provides general guidance
([Guidance Regarding Methods for De-identification](https://www.hhs.gov/hipaa/for-professionals/privacy/special-topics/de-identification/index.html))
but doesn't specify exact thresholds. The community convention is
"unique probability ≤ 0.05 under prosecutor / journalist / marketer
attack models".

## What "very small" means

Litigation and OCR guidance haven't fixed a number. Common defensible
practice:

- k ≥ 5 for the typical-population dataset.
- k ≥ 10 for sensitive sub-populations or rare-disease cohorts.
- Demonstration that the residual unique probability is below the
  agreed threshold under the defined attack model.

A single-expert determination is auditable; you should keep the report
and the analysis code for as long as the dataset exists.

## Choosing between paths

- **Safe Harbor.** Faster, deterministic, no statistician required.
  Destroys research utility for many epidemiological and ML studies.
- **Expert Determination.** Slower, preserves utility, defensible by
  the expert's analysis. The standard for major research data releases
  (UK Biobank, All of Us, N3C).

A research warehouse often hosts *both* — a Safe Harbor "broad-release"
view and an Expert-Determination "research-release" view, each with its
own access policy.

## The "no actual knowledge" trap

Even after stripping the 18 identifiers, if you know the remaining
data is re-identifying, it is *not* Safe-Harbor-de-identified. The
classic example: a rare-disease cohort of 5 patients with ZIP3 and age
year is uniquely identifying even with all named identifiers removed.

Your data steward must document a positive determination that no
"actual knowledge" exists — including consideration of small cell
counts in cross-tabulations.

## After de-identification

A de-identified dataset is no longer PHI. But:

- The covered entity's contracts (DUAs, research protocols) may still
  apply restrictions.
- State laws (CMIA, MHMDA) may still apply.
- The IRB approval may still apply.
- Common-sense ethical obligations apply (don't try to re-identify;
  don't publish if it can be).

"Not PHI" is not the same as "anything goes".

## Where to next

[Data Use Agreements](duas.md) — the contracts that often apply
*after* de-identification.
