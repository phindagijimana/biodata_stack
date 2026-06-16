# Imaging — DICOM, NIfTI, BIDS

> Radiology and research imaging. We give you the engineering shape here
> and link to [NeuroStack](https://phindagijimana.github.io/neuro_stack/)
> for the per-modality scientific depth (MRI sequences, registration,
> segmentation, etc.).

## Producers

- **Scanners.** MRI, CT, PET, SPECT, ultrasound, X-ray, mammography.
  Output DICOM directly.
- **PACS.** Picture Archiving and Communication System. The clinical
  archive a scanner pushes to.
- **Research imaging cores.** Same scanners, but with a research
  protocol; output usually copied off PACS into a research store.
- **Modality workstations.** Reconstruction nodes (e.g., for CT spectral
  or MRI parallel-imaging) sit between scanner and PACS and may modify
  pixel data.

## Formats

| Format | Purpose | Lives where |
|--------|---------|-------------|
| **DICOM** | Universal clinical interchange + storage | PACS, modality storage, GE/Siemens consoles |
| **NIfTI** (`.nii`, `.nii.gz`) | Research neuroimaging analysis | Research filesystem |
| **NRRD** | Research analysis (3D Slicer, ITK) | Research |
| **MINC** | Research analysis (Montreal Neuro) | Research |
| **OME-TIFF / OME-NGFF (Zarr)** | Microscopy and digital pathology | Microscopy archives |
| **BIDS** | Directory *layout* on top of NIfTI / JSON sidecars | Research filesystem |

DICOM is the clinical standard; everything else is research convenience.
A typical research pipeline starts with `dcm2niix` to convert DICOM into
NIfTI + JSON sidecar metadata.

A DICOM file is a stack of tags (group, element, value-representation,
value). The tags follow the
[DICOM Standard](https://www.dicomstandard.org/current). Pixel data lives
under tag `(7FE0,0010)`. Every clinically meaningful piece of metadata
(patient name, study UID, series UID, modality, pixel spacing, slice
location, …) has a tag.

## Volume and access pattern

- **CT chest** — ~300 MB per exam, ~512×512×400 voxels.
- **MRI brain** — ~100 MB to 5 GB per session depending on sequences.
- **Whole-body PET/CT** — ~1 GB per exam.
- **fMRI** — 4D (x, y, z, time). 1 GB per run, multiple runs per session.
- **DWI** — 4D with ~30–100 directions. ~500 MB per session.

The compute pattern is heavy, batched, and per-subject: 1–6 hours of
preprocessing per session on a single node. This is the realm of HPC
schedulers (Slurm, SGE) and container-packaged pipelines (BIDS Apps).
See [Computing / HPC](../computing/hpc-slurm.md) and
[Containers](../computing/containers.md).

## Identifiers and joins

DICOM uses three UIDs:

- **Study Instance UID** — one imaging session for one patient.
- **Series Instance UID** — one acquisition within a study (one
  sequence).
- **SOP Instance UID** — one image / slice / frame within a series.

The clinical patient identifier (`PatientID`, `(0010,0020)`) is typically
the MRN. The `AccessionNumber` (`(0008,0050)`) links the imaging order
back to the EHR.

The [DICOM standard](https://www.dicomstandard.org/current) defines a
**De-identification Profile** (`PS3.15 Annex E`) that gives a deterministic
way to scrub patient identifiers from the DICOM header before research
use. Tools: `dcm2niix`, `gdcm`, `pydicom` + `deid`,
[`dicom-deid`](https://github.com/pydicom/deid).

## BIDS — Brain Imaging Data Structure

[BIDS](https://bids.neuroimaging.io/) is a *directory-layout* standard
on top of NIfTI + JSON sidecars. It looks like:

```
dataset/
├── dataset_description.json
├── participants.tsv
└── sub-01/
    ├── anat/
    │   └── sub-01_T1w.nii.gz
    ├── func/
    │   └── sub-01_task-rest_bold.nii.gz
    └── dwi/
        └── sub-01_dwi.nii.gz
```

BIDS gives you machine-readable participants, deterministic file paths,
and an enormous ecosystem of validated pipelines ("BIDS Apps") that
accept a BIDS dataset as input. See [Standards / BIDS](../standards/bids.md)
and, for neuroimaging-specific BIDS usage, the
[NeuroStack BIDS toolkit](https://phindagijimana.github.io/neuro_stack/bids/).

## Common traps

- **Anonymisation is not de-identification.** Removing the patient name
  leaves date-of-birth, study date, institution, and embedded
  burned-in-pixel PHI. The
  [TCIA submission and de-identification overview](https://wiki.cancerimagingarchive.net/display/Public/Submission+and+De-identification+Overview)
  is a good checklist.
- **Slice direction matters.** `LAS` vs. `RAS` vs. `LPS` orientation
  conventions disagree about which way the X / Y axes point. A
  mis-oriented brain quietly fails registration. NeuroStack's
  [coordinate-systems chapter](https://phindagijimana.github.io/neuro_stack/fundamentals/coordinate-systems/)
  is the definitive write-up.
- **PACS exports lose metadata.** Some PACS export tools strip private
  tags (`(0029,…)` Siemens MR header) that contain scan parameters
  research pipelines need. Always verify with `dcm2niix -b y` and inspect
  the JSON sidecar.
- **fMRI is not 3D.** It's 4D, and the time axis matters.
  Slice-timing, motion, and physiologic regressors all need to be
  registered to the time series.

## Where to next

- For neuroimaging depth — sequences, registration, segmentation,
  diffusion, fMRI analysis — see
  [NeuroStack](https://phindagijimana.github.io/neuro_stack/).
- For pathology, the very different but adjacent world of whole-slide
  imaging, see [Digital pathology](pathology.md).
- For the engineering layer — pipelines, idempotency, observability —
  start at [Data engineering / Foundations](../data-engineering/foundations.md).
