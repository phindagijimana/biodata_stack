# GWAS in miniature

> A small genome-wide association exercise on public 1000 Genomes
> chromosome 22.

## Goal

Demonstrate the GWAS engineering shape — sample QC, variant QC,
PCA-based ancestry covariates, mixed-model association test, multiple-
testing correction — on a dataset small enough to fit on a laptop.

A "real" GWAS is the same operations at 100×-1000× scale.

## Data

Use 1000 Genomes Phase 3, chromosome 22:

```bash
mkdir -p data/1000g
cd data/1000g
wget https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz
wget https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/integrated_call_samples_v3.20130502.ALL.panel
```

The full chr22 VCF is ~210 MB; ~2,500 samples; ~1M variants. Tractable
on a laptop.

## Step 1 — convert to PLINK 2 format

```bash
plink2 \
    --vcf ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz \
    --make-pgen \
    --out chr22
```

## Step 2 — sample QC

```bash
plink2 --pfile chr22 \
    --missing \
    --het \
    --out chr22_qc
```

Drop samples with > 5% missing genotypes or excess heterozygosity.

```bash
plink2 --pfile chr22 \
    --mind 0.05 \
    --make-pgen --out chr22_qcsamples
```

## Step 3 — variant QC

Drop variants with > 5% missing, MAF < 0.01, or Hardy-Weinberg p < 1e-6.

```bash
plink2 --pfile chr22_qcsamples \
    --geno 0.05 --maf 0.01 --hwe 1e-6 \
    --make-pgen --out chr22_qc
```

## Step 4 — PCA for ancestry covariates

```bash
plink2 --pfile chr22_qc \
    --pca 10 \
    --out chr22_pca
```

Plot PC1 vs. PC2 colored by the 1000 Genomes super-population (EUR,
EAS, AFR, AMR, SAS) using `integrated_call_samples_v3...panel`.
Should see distinct clusters — the canonical PCA-by-ancestry plot.

## Step 5 — synthetic phenotype

Since we have no real phenotype, simulate one with a known effect at a
known variant:

```python
import pandas as pd, numpy as np

geno = ...  # extract dosage at one variant via plink2 --export
np.random.seed(42)
y = 0.5 * geno + np.random.normal(0, 1, len(geno))
pd.DataFrame({"FID": ids, "IID": ids, "y": y}).to_csv("pheno.tsv", sep="\t", index=False)
```

## Step 6 — association test

```bash
plink2 --pfile chr22_qc \
    --pheno pheno.tsv --pheno-name y \
    --covar chr22_pca.eigenvec \
    --covar-name PC1-PC10 \
    --glm \
    --out gwas
```

## Step 7 — Manhattan plot

```python
import pandas as pd, numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("gwas.y.glm.linear", sep="\t")
df = df[df["TEST"] == "ADD"].copy()
df["-log10p"] = -np.log10(df["P"])

fig, ax = plt.subplots(figsize=(8, 3))
ax.scatter(df["POS"], df["-log10p"], s=2)
ax.axhline(-np.log10(5e-8), color="red", linestyle="--", label="genome-wide sig")
ax.set_xlabel("Chromosome 22 position")
ax.set_ylabel("-log10(p)")
ax.legend()
fig.tight_layout()
fig.savefig("outputs/manhattan_chr22.png", dpi=120)
```

The peak should be at the simulated-effect variant.

## Step 8 — multiple-testing correction

The conventional genome-wide significance threshold is 5e-8 (Bonferroni
across ~1M independent tests in European-ancestry data). For chr22-
only, you could use a less stringent local correction; in practice, use
the genome-wide threshold so results are comparable.

## What this teaches

- The QC pipeline shape that every real GWAS follows.
- Why ancestry covariates matter (without them, ancestry stratifies
  with the phenotype).
- How to read a Manhattan plot.
- How a "real" GWAS would scale: same operations × 22 autosomes ×
  thousands of cohorts × millions of SNPs.

## Engineering note

The 1000 Genomes file fits on a laptop. UK Biobank WGS is petabyte-
scale; the same conceptual pipeline runs on
[Hail](https://hail.is/) or [Glow](https://projectglow.io/) over Spark,
or on PLINK2 + REGENIE on HPC at much higher scale.

The senior skill is *recognising the operations* — sample QC, variant
QC, PCA covariates, mixed-model GLM, Manhattan, correction — at any
scale.

## Where to next

[Wearable feature engineering](wearable-features.md) — a different
modality.
