# Biology — primer for software engineers

> Enough biology to read the genomics and omics chapters without panicking.

## The central dogma

DNA → RNA → protein.

- **DNA** — double-stranded, stable, archived in nuclei (eukaryotes) or
  cytoplasm (prokaryotes). 3 billion base pairs in a human genome.
- **mRNA** — single-stranded transcript, copied from a gene's DNA region,
  spliced (introns removed), translated to protein.
- **Protein** — chain of amino acids that folds into structure that does
  most of the cell's work.

The dogma is incomplete (long non-coding RNAs, regulatory RNAs, prions)
but it's the right mental skeleton for a software engineer.

## Bases, codons, amino acids

- **DNA bases:** A, C, G, T.
- **RNA bases:** A, C, G, U (T → U).
- **Reverse complement:** A↔T, C↔G. DNA has a sense and an antisense
  strand; aligners care which.
- **Codon:** three nucleotides → one amino acid. 4³ = 64 codons map to 20
  amino acids + start/stop. The mapping is redundant; multiple codons can
  encode the same amino acid.

A *synonymous* mutation changes the codon but not the amino acid. A
*missense* mutation changes the amino acid. A *nonsense* mutation
introduces a premature stop. These distinctions drive most variant
classification.

## Variation

- **SNV** — single-nucleotide variant. One position changed.
- **Indel** — insertion or deletion (1 to ~50 bases).
- **CNV** — copy-number variant. A region of the genome duplicated or
  deleted at the kilobase-to-megabase scale.
- **SV** — structural variant. Inversion, translocation, large deletion,
  large insertion. Hardest to call from short reads.

A **VCF** (Variant Call Format) file lists variants. The CHROM-POS-REF-ALT
tuple identifies a site; INFO and FORMAT fields hold annotations and
per-sample genotypes. See [Modalities / Genomics](../../modalities/genomics.md).

## The big public reference resources

- **GRCh38 / hg38** — current human reference genome (Genome Reference
  Consortium build 38). The previous build (GRCh37 / hg19) is still in
  legacy datasets; coordinates are *not* interchangeable.
- **dbSNP** — NCBI registry of known SNPs. `rsXXXXX` IDs.
- **ClinVar** — clinical interpretations of variants.
- **gnomAD** — population allele frequencies.
- **Ensembl / UCSC / NCBI** — genome browsers and annotation databases.
- **GO** — Gene Ontology. Hierarchical functional annotations of genes.
- **MSigDB / Reactome / KEGG** — pathway databases for gene-set analysis.

## Single-cell vocabulary

- **scRNA-seq** — single-cell RNA sequencing. Per-cell gene-expression
  matrices, typically tens of thousands of cells × ~20k genes, very
  sparse.
- **Cell type annotation** — assigning cells to known types (T cell,
  hepatocyte, …) using marker genes or reference atlases.
- **UMAP / t-SNE** — non-linear dimensionality-reduction visualisations
  for single-cell data. *Distances in UMAP plots are not metric;* don't
  measure them.
- **AnnData / h5ad** — the standard Python container for single-cell
  data. SeuratObject is the R equivalent.

## What you should be able to do after this primer

- Distinguish DNA / RNA / protein in a methods section.
- Read a VCF line and identify the variant.
- Tell GRCh37 and GRCh38 coordinates apart in context.
- Recognise scRNA-seq vocabulary in a paper.

## Further reading

- Strachan & Read, *Human Molecular Genetics* (5th ed., 2018) — the
  standard textbook.
- Hadfield & Lavidas,
  [*A Beginner's Guide to Eukaryotic Genome Annotation*](https://doi.org/10.1038/nrg3174),
  *Nature Reviews Genetics*, 2012 (still useful).
- [Genomics Education Programme](https://www.genomicseducation.hee.nhs.uk/)
  — NHS-developed free online courses.
