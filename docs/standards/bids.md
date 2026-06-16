# BIDS

> Brain Imaging Data Structure. A directory-layout standard for
> research neuroimaging that has spread to EEG, MEG, iEEG, PET,
> microscopy, and qMRI.

## What BIDS is

[BIDS](https://bids.neuroimaging.io/) is a *filesystem convention*, not
a binary format. It says how to name and place files so that pipelines
can find them with zero configuration.

Original paper: Gorgolewski et al. 2016,
[10.1038/sdata.2016.44](https://doi.org/10.1038/sdata.2016.44).

A BIDS dataset looks like:

```
dataset/
├── dataset_description.json
├── participants.tsv
├── participants.json
├── README
├── CHANGES
└── sub-001/
    ├── anat/
    │   ├── sub-001_T1w.nii.gz
    │   └── sub-001_T1w.json
    ├── func/
    │   ├── sub-001_task-rest_bold.nii.gz
    │   ├── sub-001_task-rest_bold.json
    │   └── sub-001_task-rest_events.tsv
    └── dwi/
        ├── sub-001_dwi.nii.gz
        ├── sub-001_dwi.bvec
        ├── sub-001_dwi.bval
        └── sub-001_dwi.json
```

Key properties:

- **Naming convention.** Filenames carry meaning:
  `sub-001_ses-baseline_task-rest_run-01_bold.nii.gz`.
- **Sidecar JSON.** Every imaging file is accompanied by a JSON with
  acquisition metadata (echo time, repetition time, slice timing,
  manufacturer).
- **Single source of truth for participants.** `participants.tsv` holds
  per-subject demographic info.
- **Derivatives.** Pipeline outputs live in `derivatives/<pipeline>/`,
  with their own `dataset_description.json` listing the source dataset.

## What BIDS gets you

1. **Zero-config pipelines.** A "BIDS App" is a container with a fixed
   CLI:

   ```bash
   docker run -v $dataset:/data:ro -v $out:/out \
       bids/fmriprep:24.0.0 /data /out participant
   ```

   No JSON config; the app inspects the BIDS layout.

2. **Cross-dataset reuse.** Any pipeline that runs on one BIDS dataset
   runs on another with a different study, different scanner, different
   site.

3. **Quality control.** [bids-validator](https://bids-standard.github.io/bids-validator/)
   checks structural and semantic correctness in your CI.

4. **Provenance through derivatives.** Each derivatives folder records
   its source dataset by name and version.

## BIDS-supported modalities

BIDS started with structural and fMRI. As of BIDS-1.10 (2025) it covers:

- T1w/T2w/FLAIR/PDw structural MRI.
- fMRI (BOLD, perfusion).
- DWI (diffusion).
- qMRI (quantitative MRI: T1 maps, MT, MWF).
- EEG, MEG, iEEG.
- PET.
- Microscopy.
- ASL (arterial spin labelling).
- NIRS.

Each has a BEP (BIDS Extension Proposal) that defines the per-modality
sidecar fields.

## BIDS Apps

A [BIDS App](https://bids-apps.neuroimaging.io/) is a container with a
standardised CLI:

```
docker run <image> <bids_dir> <output_dir> <analysis_level> [options]
```

Where `<analysis_level>` is `participant`, `participant1` (per-subject),
or `group`. Major BIDS Apps:

| App | What it does |
|-----|--------------|
| [fMRIPrep](https://fmriprep.org/) | Robust task / resting fMRI preprocessing |
| [sMRIPrep](https://www.nipreps.org/smriprep/) | T1w preprocessing alone |
| [QSIPrep](https://qsiprep.readthedocs.io/) | Diffusion preprocessing |
| [MRIQC](https://mriqc.readthedocs.io/) | Image-quality metrics |
| [HippUnfold](https://hippunfold.readthedocs.io/) | Hippocampal subfield segmentation |
| [XCP-D](https://xcp-d.readthedocs.io/) | Post-fMRIPrep noise-regression / connectivity |
| [NiBabies](https://nibabies.readthedocs.io/) | Infant analogue of fMRIPrep |

For neuroimaging-specific depth on BIDS — validation, DICOM → BIDS
conversion, derivatives layout, DataLad versioning — see
[NeuroStack's BIDS toolkit chapter](https://phindagijimana.github.io/neuro_stack/bids/).

## Common traps

- **DICOM → BIDS conversion ambiguity.** Different MRI sequences
  produce DICOM with similar SeriesDescription strings. `dcm2niix +
  heudiconv` or `dcm2bids` need a heuristic to disambiguate, and
  scanner-specific heuristics drift over time.
- **`run-01` numbering across sessions.** Two scans in two sessions
  are different runs, not a sequence. Mis-numbering breaks
  task-modeling pipelines.
- **Subject IDs that look like dates.** `sub-20240101` parses as
  something it isn't.
- **`participants.tsv` desync.** A new subject lands in `sub-007/` but
  not in `participants.tsv`; downstream group analyses silently exclude
  them.
- **Skipping the validator.** Running a BIDS App against an
  almost-BIDS dataset silently produces invalid outputs.

## Where to next

[GA4GH](ga4gh.md) — the analogous standards for genomic and clinical
data sharing.
