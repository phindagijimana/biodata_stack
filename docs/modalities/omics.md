# Multi-omics & single-cell

> Bulk RNA-seq, single-cell, proteomics, metabolomics. The "molecular
> phenotype" layer that sits between genome and clinical observation.

## Producers

- **Bulk RNA-seq.** Same Illumina sequencers, prepped with mRNA capture
  or rRNA depletion. Output: per-gene counts after STAR / Salmon / kallisto.
- **Single-cell RNA-seq (scRNA-seq).** 10x Chromium is dominant in
  production; Smart-seq2/3 for full-length.
- **Single-cell ATAC-seq, single-cell multi-omics.** 10x Multiome,
  CITE-seq, SPLiT-seq variants.
- **Spatial transcriptomics.** 10x Visium / Visium HD, Stereo-seq,
  MERSCOPE, CosMx, Xenium.
- **Proteomics.** Mass spec (Orbitrap, timsTOF), or affinity panels
  (Olink, SomaScan).
- **Metabolomics.** LC-MS, GC-MS, NMR.

## Formats and tooling

| Modality | Canonical format | Canonical Python tool |
|----------|------------------|------------------------|
| Bulk RNA-seq counts | CSV / Parquet (gene × sample) | pandas, edgeR/DESeq2 (R) |
| scRNA-seq | h5ad (AnnData) | [scanpy](https://scanpy.readthedocs.io/) |
| scRNA-seq (R-native) | SingleCellExperiment / Seurat | Bioconductor |
| scATAC / multiome | h5ad + ArchR / SnapATAC2 | [muon](https://muon.readthedocs.io/) for multi-modal |
| Spatial | h5ad with spatial slots | [squidpy](https://squidpy.readthedocs.io/) |
| Mass-spec proteomics | mzML, mzXML | [pyteomics](https://pyteomics.readthedocs.io/) |
| Metabolomics | mzML | [pyteomics](https://pyteomics.readthedocs.io/), MetaboLights |
| Multi-omics integration | MuData (h5mu) | muon |

[AnnData](https://anndata.readthedocs.io/) (Wolf et al. 2018,
[10.1186/s13059-017-1382-0](https://doi.org/10.1186/s13059-017-1382-0))
deserves special attention. It's a Python-native container for an
annotated data matrix `(obs × var)` with linked observation metadata
(`obs`), variable metadata (`var`), embeddings (`obsm`), pairwise
distances (`obsp`), and unstructured (`uns`). All single-cell Python
tooling reads and writes it.

## Volume and access pattern

| Dataset | Scale | Compute |
|---------|-------|---------|
| Single 10x Chromium run | ~10k cells × 30k genes, sparse | Laptop |
| Tabula Sapiens | ~500k cells × 60k genes | Workstation / small cluster |
| Human Cell Atlas | ~10M+ cells | Cluster / cloud |
| Visium spatial | ~5k spots × 30k genes per slide | Laptop / workstation |
| Stereo-seq spatial | ~10⁸ spots per slide | Cluster / cloud |
| 10k-sample bulk RNA-seq | ~30 GB raw FASTQ × 10k | Cloud / cluster |

Sparse matrices matter. A 1M-cell × 30k-gene dense float32 matrix is
120 GB; the equivalent sparse matrix is ~5 GB. Always store sparse
where possible (`scipy.sparse`, `dask`, the on-disk `h5ad` sparse layout).

## Identifiers and joins

- **Sample ID** in metadata sheets.
- **Cell barcode** for single-cell. Unique within a sample, not across
  samples — always prefix with sample ID.
- **Gene ID.** Ensembl gene IDs (`ENSG…`) are stable; HGNC gene symbols
  (`TP53`) are not (they get renamed; Excel still mangles them).
- **Sample → patient.** Lives in the experiment metadata, not in the
  matrix. Forgetting to carry it through is a perennial join bug.

## Common traps

- **Excel + gene symbols.** Symbols like `SEPT1`, `MARCH1`, `DEC1` autocon­vert
  to dates in Excel. ~20% of public supplementary spreadsheets have at
  least one (Ziemann et al. 2016,
  [10.1186/s13059-016-1044-7](https://doi.org/10.1186/s13059-016-1044-7)).
  HGNC renamed many of these symbols in 2020 specifically to mitigate
  the bug. Use Ensembl IDs in pipelines.
- **Batch effects.** Different sequencing runs, different days, different
  reagent lots produce systematic offsets in expression. PCA on the raw
  matrix will separate by batch before it separates by biology if you
  don't correct.
- **Cell-type label leakage.** "Cells were annotated using marker genes,
  then we tested whether those marker genes were differentially
  expressed." A circular argument that often appears in early-stage
  papers.
- **Doublets.** In droplet single-cell, a non-trivial fraction of barcodes
  represent two cells. Run
  [`scrublet`](https://github.com/swolock/scrublet) or
  [`DoubletFinder`](https://github.com/chris-mcginnis-ucsf/DoubletFinder)
  before downstream analysis.
- **Spatial != single-cell.** Most "spatial transcriptomics" platforms
  measure spots that contain multiple cells. The cell-type composition
  has to be *deconvolved* (cell2location, RCTD, Tangram), not assumed.

## Public references you'll meet

- [GTEx](https://gtexportal.org/) — bulk RNA-seq across human tissues.
- [TCGA](https://www.cancer.gov/ccg/research/genome-sequencing/tcga) —
  cancer multi-omics.
- [Human Cell Atlas / HCA](https://www.humancellatlas.org/) — single-cell
  reference atlases.
- [CELLxGENE Discover](https://cellxgene.cziscience.com/) — public
  scRNA-seq browser.
- [MetaboLights](https://www.ebi.ac.uk/metabolights/) — metabolomics.
- [PRIDE](https://www.ebi.ac.uk/pride/) — proteomics.

## Where to next

[EHR & claims](ehr.md) — the structured clinical layer that the omics
phenotypes get linked to.
