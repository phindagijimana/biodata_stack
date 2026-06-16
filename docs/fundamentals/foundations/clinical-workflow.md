# Clinical workflow — primer

> The shape of the system that produces the data you'll engineer. If
> you've never spent time in a clinic, this is the chapter that turns
> "weird data quirks" into "obvious consequences of how care actually
> happens".

## Where data comes from

A patient encounter, simplified:

1. **Schedule.** Front-desk creates an appointment. *Schedule
   resources, not yet a visit.*
2. **Check-in.** Patient arrives; demographics confirmed; insurance
   verified. *First encounter row created.*
3. **Rooming.** Vitals taken by an MA / nurse. *First clinical
   observations.*
4. **Provider visit.** History, exam, plan. *Notes, problem-list
   updates, new diagnoses.*
5. **Orders.** Labs, imaging, prescriptions, referrals. *Order
   resources fan out to lab and pharmacy systems.*
6. **Results.** Lab values, imaging reports come back. *Many minutes to
   days later.*
7. **Billing.** Charge codes (CPT, HCPCS) and diagnosis codes (ICD-10-CM)
   submitted to payer. *Hours to days later.*

Every numbered step writes to the EHR, often via a different module, often
with its own time stamp. The "encounter" you see in OMOP `visit_occurrence`
is the union of all of this — but the timestamps don't all align, the
diagnoses recorded at step 4 may not match those submitted at step 7, and
some steps happen after the patient has left the building.

## Roles you'll see in the data

- **Patient.** The subject.
- **Provider / clinician.** Physician, NP, PA, dentist, optometrist —
  anyone clinically licensed to make decisions.
- **MA / nurse / RN.** Roomed, took vitals, administered meds.
- **Coder.** Translates the encounter into billing codes. Often days
  later; often *outside* the EHR.
- **Pharmacy.** Validates and dispenses prescriptions.
- **Lab tech / radiologist.** Performs and reports the diagnostic.
- **Patient access / billing.** Handles insurance and authorisation.

Each role writes to different parts of the EHR. Authorship metadata is
often present (`Provenance` in FHIR, `provider_id` in OMOP) but is often
the *modifying user*, not the *clinically responsible* one. Don't assume.

## Settings of care

- **Outpatient / ambulatory.** A clinic visit.
- **Emergency department (ED).** Often the busiest data source in a
  health system.
- **Inpatient / hospital admission.** Days to weeks of orders, notes,
  vitals.
- **ICU.** Inpatient with continuous physiologic monitoring (waveform
  data); the densest data per patient.
- **Home health / SNF.** Outside the hospital; data flow is patchy.
- **Telehealth.** Video encounter; vitals patient-reported; orders flow
  the same as outpatient.
- **Surgery.** Block of high-acuity data inside an inpatient stay.

MIMIC-IV is ICU. eICU-CRD is ICU. MIMIC-IV-ED is ED. UK Biobank is mostly
healthy outpatients plus claims links. *The setting of the data drives
what you can study* — you cannot do outpatient research with MIMIC, and
you cannot do ICU research with UK Biobank.

## The chart structure

A modern EHR chart has sections like:

- **Problem list.** Active conditions. Curated by clinicians, not coders.
  Source of truth for "does this patient have X" *if* it's kept tidy.
- **Medication list.** Current medications. Same caveat.
- **Allergies / intolerances.**
- **Notes.** Free-text. Holds the actual clinical reasoning. Half the
  signal in the chart lives here.
- **Orders.** Pending and completed.
- **Results.** Labs, imaging, pathology.
- **Encounters / visit history.**
- **Demographics / social / family history.**

A naïve query against `condition_occurrence` misses everything in
notes. NLP on notes (see [AI / Foundation models](../../ai/foundation-models.md))
is a strict requirement for many phenotypes.

## Encounter vs. claim

In US data, you typically have *both*:

- **Encounter.** What the EHR recorded happened.
- **Claim.** What was submitted to the payor for reimbursement.

They overlap but are not the same. Claims tend to be more complete for
billable events (and capture cross-system care, where encounter data
won't), but they are filtered through "what was reimbursable". Many
research studies use *both* — encounter data for clinical depth, claims
data for longitudinal completeness.

## What you should be able to do after this primer

- Name the seven steps of a typical clinical encounter.
- Distinguish problem-list, encounter, and claims-based ascertainment of
  the same condition.
- Recognise why a single patient may have three timestamps for the same
  "diagnosis".
- Identify the care setting (outpatient / ED / inpatient / ICU / surgery)
  of a dataset from its column dictionary.

## Where to next

You're done with the foundations sub-section. Continue to
[Modalities](../../modalities/index.md) or
[Standards](../../standards/index.md).
