# Linear algebra — primer

## Why it shows up

Imaging, omics, and deep-learning chapters lean on linear algebra. PCA on
expression data, registration in imaging, attention in transformers — all
matrix operations under the hood. You don't need to derive SVD; you need
to recognise it.

## Vocabulary you must own

- **Vector / matrix / tensor.** A vector is a 1-D array of numbers; a
  matrix is 2-D; a tensor is ≥ 2-D (the ML usage; not the physics usage).
- **Dot product / inner product.** Sum of element-wise products. The
  similarity score that powers nearest-neighbour, attention, and most
  retrieval systems.
- **Matrix multiplication.** Not element-wise. Shape rule: `(m×k)(k×n) →
  (m×n)`. PyTorch and NumPy will refuse the operation if shapes don't
  agree.
- **Transpose.** Swap rows and columns. Notation: `Aᵀ`.
- **Identity, inverse.** `A · A⁻¹ = I`. Not every matrix has an inverse;
  the ones that don't are *singular*.
- **Rank.** The number of linearly independent rows (or columns).
- **Eigenvalues / eigenvectors.** For a square matrix, the vectors that
  the matrix only scales, and the scaling factors. Foundation of PCA,
  spectral clustering, network analysis.
- **Singular value decomposition (SVD).** `A = UΣVᵀ`. Generalises
  eigendecomposition to non-square matrices. Foundation of PCA on
  rectangular data, low-rank approximation, latent semantic analysis.

## Operations you'll actually compute

| Operation | Python | Where it shows up |
|-----------|--------|-------------------|
| Solve `Ax = b` | `numpy.linalg.solve(A, b)` | Regression normal equations. |
| Pseudo-inverse | `numpy.linalg.pinv(A)` | Least-squares when `A` is rectangular. |
| SVD | `numpy.linalg.svd(A)` | PCA, low-rank approximation. |
| Eigendecomposition | `numpy.linalg.eigh(A)` | PCA of covariance, spectral clustering. |
| Cholesky | `numpy.linalg.cholesky(A)` | Multivariate normal sampling, Bayesian models. |

## Two specific applications you'll meet

### PCA on omics data

A gene-expression matrix `X` is `samples × genes` (often 100k+ columns).
PCA reduces it to a small number of latent components:

```python
import numpy as np
X_centred = X - X.mean(axis=0)
U, S, Vt = np.linalg.svd(X_centred, full_matrices=False)
scores = U * S                     # samples × components
loadings = Vt.T                    # genes × components
```

The first few components often separate by tissue, batch, or disease
state. Plotting PC1 vs. PC2 is the universal "did the experiment work"
sanity check.

### Image registration

An affine registration finds the `4 × 4` matrix `M` such that
`warped(M · x) ≈ fixed(x)`. The optimisation lives in 12 parameters
(translations, rotations, scales, shears), and the cost function is
typically mutual information or normalised cross-correlation. See
[NeuroStack / Registration](https://phindagijimana.github.io/neuro_stack/fundamentals/medical-imaging/registration/)
for the full derivation; we won't reproduce it here.

## What you should be able to do after this primer

- Read a methods section that mentions "principal components" or "SVD"
  and know which decomposition is being run on what shape of data.
- Write the matrix multiplication for a small linear regression.
- Tell why `numpy.linalg.solve(A, b)` is preferred to `numpy.linalg.inv(A)
  @ b`.
- Recognise the affine registration shape (`4×4` homogeneous matrix).

## Further reading

- Strang, *Introduction to Linear Algebra* (5th ed., 2016). The canonical
  introduction.
- 3Blue1Brown,
  [*Essence of Linear Algebra*](https://www.3blue1brown.com/topics/linear-algebra).
  Free video series; the geometric intuition is hard to beat.
