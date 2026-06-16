# Wearables & digital health

> Streamed physiologic and behavioural data from devices a patient
> carries or wears.

## Producers

- **Consumer wearables.** Apple Watch, Fitbit (now Google), Garmin, Oura,
  Whoop, Withings. Each vendor exposes data through its own SDK / API.
- **Research-grade wearables.** Empatica E4 / EmbracePlus,
  ActiGraph, AX3 (UK Biobank accelerometer), Verily Study Watch,
  ROAM Wave.
- **Implanted devices.** CGMs (Dexcom, Libre), pacemakers, insulin
  pumps. Often closed-source telemetry through the manufacturer's cloud.
- **Smartphone passive sensing.** GPS, accelerometer, screen events,
  voice samples; ResearchKit (iOS) and ResearchStack (Android).
- **Patient-reported outcomes (PROs).** Survey data via REDCap, app
  questionnaires, IVR.

## Formats

There is no single dominant exchange format. You'll see:

- **ISO/IEEE 11073** (PHD) — device-to-system point-of-care exchange.
  Common in medical-device contexts.
- **FHIR R4 Observation** — common target for normalising research
  pipelines (Open mHealth → FHIR).
- **Open mHealth schemas** — JSON schemas for common signals (steps,
  heart rate, sleep). [openmhealth.org](https://www.openmhealth.org/).
- **Vendor JSON / Parquet** — per-vendor. Apple HealthKit, Fitbit Web
  API, Withings Health Cloud, etc.
- **EDF / EDF+** — physiologic time series (ECG, EEG, polysomnography).
- **WFDB** — PhysioNet's waveform format.

A common pipeline is "vendor JSON → Open mHealth → FHIR Observation →
analytic store".

## Volume and access pattern

Volume depends entirely on signal frequency:

- Step counts, sleep stages — KB/day per subject.
- Heart rate at 1 Hz — ~10 MB/day per subject.
- 3-axis accelerometer at 100 Hz — ~50 MB/day per subject. UK
  Biobank's wrist accelerometer sub-study is ~1 TB total
  for ~100k participants over a week each.
- Continuous ECG — 10 MB/hour at 250 Hz.

Access pattern is streaming-into-cold-store. Most analyses operate on
*derived* features (daily step totals, sleep stages, RHR), not raw
samples; the raw waveform stays archived. The engineering decision is
whether you store raw at all — it's expensive and many studies don't
need it.

## Identifiers and joins

- **Participant ID** in your study.
- **Device ID / serial number** — important; a participant may swap
  devices, and devices have firmware versions that affect signal
  characteristics.
- **Account ID** at the vendor — a participant may share a vendor
  account with a family member; their data will appear under one ID.
- **Timezone.** Wearables travel with the user. The same heart-rate
  reading can have a different local time on consecutive days.

## Common traps

- **Wear time vs. clock time.** A participant wearing a device 12 h/day
  produces 50% missing data — but you have to *detect* non-wear from
  signal characteristics, not assume "no data = no event".
- **Algorithm versions.** Fitbit silently updated its sleep-staging
  algorithm in 2017 and again in 2020. Time series across that boundary
  are not directly comparable. Same problem with Apple Watch HRV.
- **Aggregation level.** The same vendor API returns "step count per
  day" *or* "step count per minute" *or* "raw acceleration". They are
  derived from each other but the derivations are not invertible. Decide
  what you need before pulling.
- **Selection bias.** Wearable users are not the population. Younger,
  higher-SES, fitness-motivated. Generalising a "wearables show…"
  finding to the general population is a paper-killer.
- **Battery and connectivity gaps.** Hours-long gaps are normal and have
  to be modelled as missing (and possibly informatively missing), not
  imputed.

## Trial-grade vs. consumer-grade

Don't conflate them. Trial-grade devices are FDA-cleared (Class II in
many cases), have published validation studies against gold standards,
and provide raw data. Consumer-grade devices are designed to be
gym-jewellery — accurate enough to motivate behaviour, not always
accurate enough for clinical research.

The 2019 Apple Heart Study (Perez et al.,
[10.1056/NEJMoa1901183](https://doi.org/10.1056/NEJMoa1901183)) is a
template for how to design a consumer-wearable trial that survives
peer review.

## Where to next

[Digital pathology](pathology.md) — a different kind of high-volume
modality. Or [Clinical trials](trials.md) — the regulated study design
that wearables increasingly feed.
