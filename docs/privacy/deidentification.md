# De-identification techniques

> The technical operations that turn identifiable data into research-
> shareable data. The state of the art still leaves real residual risk.

## What "de-identified" means, regulation-by-regulation

- **HIPAA Safe Harbor** ([§164.514(b)(2)](https://www.ecfr.gov/current/title-45/section-164.514#p-164.514(b)(2))) —
  18 specified identifiers removed and the covered entity has no actual
  knowledge that the remaining data could identify the subject.
- **HIPAA Expert Determination** ([§164.514(b)(1)](https://www.ecfr.gov/current/title-45/section-164.514#p-164.514(b)(1))) —
  qualified statistician determines the risk of re-identification is
  "very small".
- **GDPR anonymous** — irreversibly de-identified. A high bar, in
  practice almost never met for rich health data.
- **GDPR pseudonymous** — direct identifiers replaced with a key.
  Still personal data, but lower risk.

The next chapter covers
[Safe Harbor vs Expert Determination](safe-harbor-expert-determination.md)
in depth.

## Operations on tabular data

### 1. Direct-identifier removal

Drop or null out columns: name, MRN, SSN, address, phone, email, full
date of birth, etc. The HIPAA Safe Harbor list is the operational
baseline.

```python
DROP_COLUMNS = {
    "first_name", "last_name", "ssn", "mrn", "phone", "email",
    "address_line1", "address_line2", "zip5",
}
df = df.drop(columns=DROP_COLUMNS, errors="raise")
```

A data contract that asserts no PHI column reaches a de-identified
output is the right enforcement.

### 2. Generalisation

Replace specific values with broader categories.

- Age 73 → "70-79".
- ZIP 02115 → "021" (first three digits, per Safe Harbor).
- Date 2024-06-15 → year only ("2024") or year+season.

### 3. Date shifting

Each subject's dates shifted by a random offset (e.g., −90 to +90 days).
Relative dates within the subject are preserved; absolute dates lose
their identifying power.

```python
import random
shift = {pid: random.randint(-90, 90) for pid in person_ids}
df["event_date"] = df.apply(
    lambda r: r["event_date"] + pd.Timedelta(days=shift[r["person_id"]]),
    axis=1,
)
```

The shifts must be reproducible (seed) if you need to re-run, and
the shift dictionary itself is sensitive (it's effectively a key).

### 4. Pseudonymisation of identifiers

Replace MRN with a derived ID. The derivation must not be reversible
without the salt:

```python
import hashlib, hmac
def pseudo(mrn, salt):
    return hmac.new(salt, mrn.encode(), hashlib.sha256).hexdigest()[:16]
```

The salt is the secret. Storing it alongside the data destroys the
protection.

### 5. K-anonymity, l-diversity, t-closeness

Statistical de-identification: arrange the dataset so that every
combination of quasi-identifiers (age, ZIP, sex) appears in at least
*k* records. Refinements (l-diversity, t-closeness) protect against
inference about sensitive attributes within a group.

Tools: [ARX](https://arx.deidentifier.org/), [sdcMicro](https://sdctools.github.io/sdcMicro/),
[Anonymizer](https://github.com/microsoft/anonymizer-py).

### 6. Differential privacy

A formal guarantee — the output reveals approximately the same
information whether any one individual is included or not. Quantified
by epsilon (lower = stronger).

Implementations: [Tumult Analytics](https://tmlt.dev/),
[OpenDP](https://opendp.org/), [Google DP library](https://github.com/google/differential-privacy),
[PipelineDP](https://pipelinedp.io/).

The US Census 2020 used differential privacy for the first time at
scale. The OpenSAFELY platform combines DP with secure enclaves for
COVID-era UK research.

## Operations on text

Clinical notes are PHI-rich free text. De-identifying them is harder
than tabular.

The standard pipeline:

1. **Tokenise.** Sentence and word boundaries.
2. **NER for PHI.** Run a model trained to find Person, Date,
   Location, MRN, etc.
3. **Replace.** Substitute with type-tagged placeholders
   (`[PERSON]`, `[DATE_SHIFTED]`) or with synthetic substitutes
   (`John Smith` → `Robert Jones`).

Tools: [Microsoft Presidio](https://microsoft.github.io/presidio/),
[Philter](https://github.com/BCHSI/philter-ucsf),
[i2b2 de-id](https://www.i2b2.org/NLP/DataSets/), the
[NLM Scrubber](https://lhncbc.nlm.nih.gov/scrubber).

For comparable performance benchmarks:
[Stubbs et al. 2017 (i2b2 challenge)](https://doi.org/10.1016/j.jbi.2017.05.012),
[Kovačević et al. 2024 (LLMs for de-id)](https://doi.org/10.1038/s41746-024-01001-2).

LLMs are now used both for de-identification *and* as a residual-risk
check — never the only line of defence; always combined with rule-based
checks and human spot-review.

## Operations on imaging

- **DICOM tags.** Use the DICOM PS3.15 Annex E profile. See
  [Standards / DICOM](../standards/dicom.md).
- **Burned-in pixel PHI.** Run an OCR step over the image and inpaint
  detected regions. Aryanto et al. 2015,
  [10.1007/s10278-015-9805-5](https://doi.org/10.1007/s10278-015-9805-5).
- **Facial features.** Brain MRI faces can be recognised; defacing
  algorithms (`pydeface`, `mridefacer`) blur the face region without
  destroying brain content.

## Operations on genomic data

Germline genome sequence is not de-identifiable by any practical
technique. Family relatives can be inferred from a few hundred SNPs
(Gymrek et al. 2013,
[10.1126/science.1229566](https://doi.org/10.1126/science.1229566)).

The realistic path is controlled access (dbGaP, AnVIL, EGA),
pseudonymisation of subject IDs, and DUA-based governance — not technical
anonymisation.

## Residual risk

Even after defensible de-identification, residual risk exists:

- A patient with a rare disease, a rare ZIP3, and a rare ethnicity may be
  uniquely identifiable.
- An adversary with auxiliary data (voter rolls, LinkedIn) may re-identify.
- A small longitudinal cohort with thousands of measurements per person
  is harder to anonymise than a one-shot cross-section.

A Privacy Impact Assessment names the residual risks and the
mitigations.

## Where to next

[Safe Harbor vs Expert Determination](safe-harbor-expert-determination.md) —
the formal HIPAA paths.
