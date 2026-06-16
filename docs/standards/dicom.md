# DICOM

> Digital Imaging and Communications in Medicine. The universal medical-
> imaging standard. Born 1985, still indispensable in 2026.

## What DICOM is

[DICOM](https://www.dicomstandard.org/current) is two things:

- A **file format** for medical images and their metadata.
- A **network protocol** (DIMSE — DICOM Message Service Element) for
  transmitting them between systems.

It is the lingua franca of clinical imaging — every scanner, every PACS,
every modality workstation speaks DICOM.

## The DICOM data model

A DICOM information object is a sequence of *Data Elements*, each with:

- **Tag** — a `(group, element)` pair, e.g., `(0010,0010)` for
  Patient's Name.
- **Value Representation (VR)** — a 2-letter code for the data type
  (`PN`, `DA`, `IS`, `DS`, `SQ`, `OW`, …).
- **Length.**
- **Value.**

A handful of tags carry most of the meaning:

| Tag | Name | VR |
|-----|------|-----|
| `(0008,0018)` | SOP Instance UID | UI |
| `(0008,0050)` | Accession Number | SH |
| `(0008,0060)` | Modality | CS |
| `(0008,0070)` | Manufacturer | LO |
| `(0010,0010)` | Patient's Name | PN |
| `(0010,0020)` | Patient ID | LO |
| `(0010,0030)` | Patient's Birth Date | DA |
| `(0020,000D)` | Study Instance UID | UI |
| `(0020,000E)` | Series Instance UID | UI |
| `(0028,0010)` | Rows | US |
| `(0028,0011)` | Columns | US |
| `(0028,0030)` | Pixel Spacing | DS |
| `(7FE0,0010)` | Pixel Data | OW/OB |

A typical clinical CT chest comprises ~400 DICOM files, all sharing one
Study Instance UID, one Series Instance UID, with one SOP Instance UID
each.

## The Information Object hierarchy

```
Patient
└── Study
    └── Series
        └── Instance (= one DICOM file = one image / slice / frame)
```

A *study* is one imaging session. A *series* is one acquisition (one
sequence, one phase). An *instance* is one file.

## Transfer syntaxes

DICOM files can be:

- Uncompressed.
- Compressed lossless (JPEG-LS, RLE).
- Compressed lossy (JPEG, JPEG-2000) — rare in production radiology.
- Encapsulated MPEG (for ultrasound, endoscopy video).

Each compression is identified by a *Transfer Syntax UID*. Tools that
read DICOM must declare which syntaxes they accept. `pydicom` reads
most; `gdcm` or `dcmtk` cover the rest.

## DICOM over the network: DIMSE

Classic DICOM uses DIMSE — a TCP-based protocol with verbs like
`C-STORE`, `C-FIND`, `C-MOVE`, `C-GET`. Two systems negotiate
*Application Entity (AE) titles* on connection and exchange messages.
PACS, modalities, and worklist servers all speak DIMSE.

DIMSE is from 1993. It still runs production hospitals.

## DICOMweb

[DICOMweb](https://www.dicomstandard.org/dicomweb) is the modern REST
API:

- `QIDO-RS` — Query (find studies / series / instances).
- `WADO-RS` — Retrieve.
- `STOW-RS` — Store.

Resource URLs look like:

```
GET /studies/1.2.3/series/4.5.6/instances/7.8.9
```

DICOMweb is the right transport for cloud-native imaging. Google Cloud
Healthcare API, AWS HealthImaging, and Microsoft DICOM service all
expose DICOMweb.

## DICOM and de-identification

DICOM's Annex E ("Application Level Confidentiality Profiles",
`PS3.15 Annex E`) defines a deterministic de-identification profile.
It specifies, per tag, whether to:

- **D** Replace with dummy.
- **Z** Zero-length.
- **X** Remove.
- **K** Keep.
- **C** Clean (e.g., from free text).
- **U** Replace with a new UID.

Tools that implement the profile: [`pydicom + deid`](https://pydicom.github.io/deid/),
[`dicom-anonymizer`](https://github.com/KitwareMedical/dicom-anonymizer),
the CTP DICOM anonymiser.

The hard problem is *burned-in PHI* — patient name baked into the pixel
data on ultrasound captures, screen-shot reports, dose-reports. Pixel-
level OCR and inpainting are required; see Aryanto et al. (2015),
[10.1007/s10278-015-9805-5](https://doi.org/10.1007/s10278-015-9805-5).

## Common traps

- **The same Study UID, twice.** Some pre-PACS workflows re-emit the
  same UID from different sources. Idempotent ingestion needs the
  `(SOP Instance UID, source)` tuple, not the SOP UID alone.
- **Private tags.** `(0009,…)`, `(0011,…)`, `(0029,…)` etc. hold
  vendor-specific data, including (sometimes) the raw k-space header.
  Strip naïvely and you lose research signal; keep naïvely and you may
  leak PHI.
- **Pixel Spacing vs. Imager Pixel Spacing.** The former is at the
  patient; the latter is at the detector. They are not the same on
  CR / DX.
- **Multi-frame images.** Some modalities pack many frames in one
  file. Generic per-file loops miscount slices.
- **Encoding.** Patient Name (`PN`) is supposed to be ISO_IR 100 or
  similar; in practice you'll see Windows-1252, UTF-8, and Shift-JIS in
  the wild.

## Tooling

| Tool | Use |
|------|-----|
| [pydicom](https://pydicom.github.io/) | Python read/write |
| [dcmtk](https://dicom.offis.de/dcmtk) | C++ toolkit; the standard CLI utilities |
| [gdcm](https://gdcm.sourceforge.net/) | C++ toolkit + Python bindings |
| [`dcm2niix`](https://github.com/rordenlab/dcm2niix) | DICOM → NIfTI conversion |
| [Orthanc](https://www.orthanc-server.com/) | Lightweight open-source DICOM server |
| [DCM4CHEE](https://dcm4che.atlassian.net/wiki/spaces/ee2/overview) | Production-grade Java DICOM server / PACS |
| [OHIF Viewer](https://ohif.org/) | Web-based viewer |

## Where to next

[BIDS](bids.md) — the research-imaging layout standard built on top of
NIfTI (often via DICOM → NIfTI conversion).
