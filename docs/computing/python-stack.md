# Python scientific stack

> The libraries you'll meet daily. Opinionated as of 2026.

## The core ten

| Library | Use |
|---------|-----|
| [NumPy](https://numpy.org/) | N-D arrays. Substrate for everything else. |
| [pandas](https://pandas.pydata.org/) | Single-node DataFrames. The default for tabular work. |
| [Polars](https://pola.rs/) | Faster, Rust-based DataFrame. Strict typing. Increasingly the default for larger-than-RAM single-node work. |
| [PyArrow](https://arrow.apache.org/docs/python/) | Columnar memory + Parquet I/O. The bridge between formats. |
| [DuckDB](https://duckdb.org/) | Embedded analytic SQL engine. Reads Parquet directly. |
| [SciPy](https://scipy.org/) | Statistics, signal processing, optimisation. |
| [scikit-learn](https://scikit-learn.org/) | Classical ML — boosting, regression, clustering, pipelines. |
| [PyTorch](https://pytorch.org/) | The dominant deep-learning framework. |
| [Matplotlib](https://matplotlib.org/) + [Seaborn](https://seaborn.pydata.org/) | Static plotting. |
| [Jupyter](https://jupyter.org/) / [JupyterLab](https://jupyterlab.readthedocs.io/) | Notebooks. |

## Biomedical-specific libraries

| Library | Use |
|---------|-----|
| [PyBIDS](https://bids-standard.github.io/pybids/) | Query BIDS datasets |
| [Nibabel](https://nipy.org/nibabel/) | NIfTI / MGH / DICOM read |
| [pydicom](https://pydicom.github.io/) | DICOM read / write |
| [dcm2niix](https://github.com/rordenlab/dcm2niix) | DICOM → NIfTI (binary, not Python) |
| [Nilearn](https://nilearn.github.io/) | Statistical learning on neuroimaging |
| [MONAI](https://monai.io/) | Medical-imaging deep learning |
| [fhir.resources](https://pypi.org/project/fhir.resources/) | FHIR pydantic models |
| [smart-on-fhir/client-py](https://github.com/smart-on-fhir/client-py) | FHIR client |
| [python-hl7](https://python-hl7.readthedocs.io/) | HL7v2 parsing |
| [pyspark](https://spark.apache.org/docs/latest/api/python/) | Distributed Spark |
| [hail](https://hail.is/) | Spark-based genomic analysis |
| [pysam](https://pysam.readthedocs.io/) | BAM / VCF / FASTA in Python |
| [scanpy](https://scanpy.readthedocs.io/) | Single-cell analysis |
| [anndata](https://anndata.readthedocs.io/) | Single-cell container |
| [MNE-Python](https://mne.tools/) | EEG / MEG analysis |
| [scverse](https://scverse.org/) ecosystem | Single-cell ecosystem |
| [biopython](https://biopython.org/) | General bioinformatics |
| [openslide-python](https://openslide.org/api/python/) | WSI reading |
| [TorchIO](https://torchio.readthedocs.io/) | Medical-imaging I/O for PyTorch |

## Anti-patterns to drop

- **`from x import *`.** Pollutes namespace; breaks linting.
- **`pip install` without a lock file.** Reproducibility hole.
- **Iterating over a DataFrame with `df.iterrows()`.** Slow; usually
  vectorisable.
- **Saving intermediates as CSV.** Use Parquet.
- **Loading a 100 GB file into pandas.** Use DuckDB / Polars
  streaming / Parquet partitions.

## Idiomatic patterns

```python
import polars as pl

# Read partitioned Parquet, predicate pushdown applied automatically
df = pl.scan_parquet("s3://lake/silver/condition/*.parquet")
df = df.filter(
    (pl.col("code_system") == "http://snomed.info/sct")
    & (pl.col("onset_date") >= "2020-01-01")
).collect()
```

```python
import duckdb

con = duckdb.connect()
con.execute("""
    SELECT person_id, COUNT(*) AS n_dm
    FROM read_parquet('s3://lake/silver/condition/*.parquet')
    WHERE code_system = 'http://snomed.info/sct'
      AND code IN ('44054006', '73211009')
    GROUP BY person_id
""").df()
```

Both run on a laptop against TB-scale Parquet without booting Spark.

## Where to next

[Containers](containers.md) — packaging this stack for portability.
