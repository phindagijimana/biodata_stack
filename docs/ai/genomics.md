# Genomics models

> ML on genomic data. Variant effect prediction, polygenic risk
> scoring, GWAS, single-cell, protein structure. Each has its own
> evaluation conventions and pitfalls.

## What genomics models predict

| Task | Input | Output |
|------|-------|--------|
| Variant effect prediction | Variant + sequence context | Pathogenicity / function score |
| Splicing prediction | Sequence around variant | Effect on splicing |
| Protein structure prediction | Amino acid sequence | 3D structure |
| Polygenic risk score (PRS) | Genome-wide variants | Disease risk |
| GWAS | Phenotype + genotypes | Variant-by-trait associations |
| Single-cell cell-type annotation | Expression matrix | Cell type per cell |
| Drug-target prediction | Compound + target | Binding / activity |
| Cancer driver prediction | Somatic mutation set | Driver vs. passenger |

## Variant effect prediction

Models that predict whether a variant is pathogenic:

- **AlphaMissense** (Cheng et al. 2023,
  [10.1126/science.adg7492](https://doi.org/10.1126/science.adg7492))
  — AlphaFold-based; covers all possible missense variants in human
  proteins.
- **PrimateAI / PrimateAI-3D** (Sundaram et al. 2018,
  [10.1038/s41588-018-0167-z](https://doi.org/10.1038/s41588-018-0167-z))
  — uses primate genome variation as proxy for benign / pathogenic.
- **SpliceAI** (Jaganathan et al. 2019,
  [10.1016/j.cell.2018.12.015](https://doi.org/10.1016/j.cell.2018.12.015))
  — splice-disrupting variant prediction.
- **REVEL, ClinPred, CADD** — ensemble scores combining multiple
  features.

Clinical use cases evaluate against ClinVar curations; care is needed
to avoid training-test leakage with ClinVar (most public scores were
trained partly on ClinVar variants).

## Protein structure and design

- **AlphaFold2** (Jumper et al. 2021,
  [10.1038/s41586-021-03819-2](https://doi.org/10.1038/s41586-021-03819-2))
  — the inflection point. Predicted structures for ~200M proteins now
  live in the
  [AlphaFold DB](https://alphafold.ebi.ac.uk/).
- **AlphaFold3** (Abramson et al. 2024,
  [10.1038/s41586-024-07487-w](https://doi.org/10.1038/s41586-024-07487-w))
  — extended to complexes including ligands and nucleic acids.
- **ESMFold, OpenFold, Boltz** — open-source AlphaFold-class models.
- **RFdiffusion** (Watson et al. 2023,
  [10.1038/s41586-023-06415-8](https://doi.org/10.1038/s41586-023-06415-8))
  — protein design via diffusion.

## Polygenic risk scores

A PRS predicts disease risk from many small-effect variants. Computed
as a weighted sum across SNPs, with weights from GWAS effect sizes.

- Methods: PRSice, LDpred2, PRS-CS, SBayesR. The current state of the
  art combines summary statistics with linkage-disequilibrium reference
  panels.
- Tools: [PGS Catalog](https://www.pgscatalog.org/) hosts curated
  scores; PRS-CSx for cross-population.
- Open issue: PRSs trained on European-ancestry GWAS perform worse in
  non-European individuals. The "ancestral portability" problem is the
  central fairness concern.
  [Martin et al. 2019](https://doi.org/10.1038/s41588-019-0379-x).

## GWAS as ML

A GWAS is a per-variant association test plus genome-wide multiple-
testing correction. Modern GWAS scale:

- Tools: PLINK 2, REGENIE, BOLT-LMM, SAIGE.
- Mixed-effects models (BOLT, SAIGE) handle relatedness and case-
  control imbalance.
- Scale: UK Biobank, FinnGen, deCODE — millions of participants.

The downstream ML on a GWAS table is fine-mapping, colocalisation, and
PRS construction.

## Single-cell

ML on scRNA-seq:

- **Cell-type annotation.** scANVI, CellTypist, scGPT, Geneformer.
- **Trajectory inference.** Monocle3, scVelo, CellRank — pseudotime
  ordering of cells.
- **Integration across batches.** scVI, Harmony, scANVI, scIB
  benchmark.
- **Foundation models.** scGPT (Cui et al. 2024,
  [10.1038/s41592-024-02201-0](https://doi.org/10.1038/s41592-024-02201-0)),
  Geneformer (Theodoris et al. 2023,
  [10.1038/s41586-023-06139-9](https://doi.org/10.1038/s41586-023-06139-9))
  — pre-trained transformers on millions of cells.

## Engineering considerations

- **Reference build.** GRCh37 vs. GRCh38 vs. T2T-CHM13. Cross-build
  joins are wrong without liftover. See
  [Modalities / Genomics](../modalities/genomics.md).
- **Imputation.** Most GWAS imputed to a common panel (TOPMed,
  1000G+UK10K, HRC). Imputation quality (`INFO`) varies by allele
  frequency.
- **Population structure.** Always include principal components as
  covariates in GWAS to control for ancestry-driven confounding.
- **Sample swaps.** Run an identity-check (somalier, Picard
  CrosscheckFingerprints) before any analysis.

## Data scale

A single human WGS is ~100 GB FASTQ. A GWAS-ready imputed dosage
matrix is ~100-500 GB per cohort. UK Biobank WGS at 500k participants
is petabyte-scale. This is the regime where Hail-on-Spark, dx-toolkit
on DNAnexus, and Terra dominate.

## Regulatory

Direct-to-consumer genomic testing falls under FDA medical-device
oversight in many jurisdictions; research use generally doesn't.
Returning genomic results to research participants under the
"clinically actionable findings" pathway invokes additional process
(genetic counselling, confirmatory CLIA testing).

The
[NIH Genomic Data Sharing Policy](https://sharing.nih.gov/genomic-data-sharing-policy)
covers research data sharing. dbGaP and AnVIL are the controlled-
access platforms.

## Where to next

[Foundation & language models](foundation-models.md) — the model
class that increasingly underpins all the above.
