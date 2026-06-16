# Reproducibility checklist

> One page. Print it out. Hang it where you can see it.

## For every biomedical research pipeline

### Code

- [ ] Version-controlled in git from day 1.
- [ ] Public or organisation-internal repo (not on a personal laptop).
- [ ] Tagged releases for each "result" you intend to defend.
- [ ] CI passes on every commit.
- [ ] Tests cover the critical transforms.
- [ ] Linted (`ruff`, `pylint`).
- [ ] Type-checked (`mypy`, `pyright`) where it matters.

### Environment

- [ ] Lock file committed (uv.lock, conda-lock.yml, poetry.lock).
- [ ] Container image built and tagged for each release.
- [ ] Container digest recorded in the run manifest.
- [ ] Bench-test the container actually runs on a fresh machine.

### Data

- [ ] Inputs versioned (bronze export date, dataset version, snapshot
  ID, DOI for public datasets).
- [ ] Vocabulary / standard version pinned (OHDSI vocab release,
  SNOMED CT version).
- [ ] Source dataset checksums recorded.
- [ ] If using fixtures, they're checked into git or git-LFS or
  DataLad.

### Code-to-data lineage

- [ ] Manifest emitted per pipeline run with git SHA, container
  digest, config hash, input versions, output hashes.
- [ ] The DAG diagram is checked in (`docs/dag.png`).
- [ ] Every published result references a manifest hash.

### Randomness

- [ ] Every random seed set explicitly (numpy, torch, python random,
  CUDA).
- [ ] `torch.use_deterministic_algorithms(True)` for ML if exact
  reproducibility matters.
- [ ] Note: on GPU, even with deterministic algorithms, atomic-op
  ordering can vary slightly. Acceptable for most clinical work; not
  for byte-identical.

### Compute

- [ ] Compute substrate documented (HPC partition / cloud
  instance type, GPU type).
- [ ] Wall-clock runtime recorded.
- [ ] Cost recorded for cloud runs.

### Outputs

- [ ] All outputs written to a single, versioned output directory.
- [ ] Output files atomically renamed (no partial writes).
- [ ] Output hashes in the manifest.
- [ ] Outputs are read-only after the run completes.

### Documentation

- [ ] README.md with one-paragraph what, who, why.
- [ ] Quick-start: clone + install + run on fixture.
- [ ] Architecture diagram.
- [ ] Per-output dictionary (column names, types, units, derivations).
- [ ] Known limitations and caveats.
- [ ] Citation block (BibTeX, DOI if available).

### Privacy / compliance

- [ ] PHI zone documented (none / limited / full PHI).
- [ ] DUA / IRB approval referenced if applicable.
- [ ] De-identification method documented and reproducible.
- [ ] Audit logging enabled and configured.
- [ ] No PHI in commit history, logs, or notebooks.

### Sharing

- [ ] Code on GitHub / GitLab.
- [ ] Container on a public registry (or institution-private with
  documented access).
- [ ] Data — depending on classification:
  - Public synthetic / fully de-identified → Zenodo / Synapse / Figshare.
  - Limited Data Set → controlled access portal with DUA.
  - Full PHI → don't share; provide code and let consumers replicate
    on their own data.
- [ ] DOIs for code and data where possible.

### Long-term

- [ ] Plan for 5-year reproducibility:
  - Container image archived (a registry that exists in 5 years).
  - Lock file pins exact versions.
  - At least one annual rebuild-from-scratch test.
- [ ] Plan for 10-year retention of audit logs.
- [ ] Plan for "the original author has moved on" — onboarding doc.

## For published papers

In addition to the above:

- [ ] Methods section names every tool with version + DOI.
- [ ] Supplementary materials include the analysis container.
- [ ] Data availability statement is honest about what readers can
  and can't access.
- [ ] Code availability statement links to a versioned tag, not
  `main`.
- [ ] Statistical software cited (R, Python, JAGS, Stan).
- [ ] Compute resources used reported.
- [ ] Disclosures of conflicts of interest.

## For models intended for clinical deployment

In addition to the above:

- [ ] TRIPOD-AI / STARD-AI / CONSORT-AI checklist completed.
- [ ] External validation result reported.
- [ ] Calibration curves at deployment site.
- [ ] Subgroup performance reported.
- [ ] Pre-deployment safety review documented.
- [ ] Monitoring plan defined (drift detection, calibration tracking).
- [ ] Predetermined Change Control Plan (if FDA regulated).
- [ ] Post-deployment update / retraining schedule documented.
- [ ] Recall / rollback plan documented.

## If you check 80% of these, you're doing better than most
## published research.

## If you check 100%, you're operating at the senior bar.

## If you check 0%, the [exercises chapter](../data-engineering/exercises.md)
## is the place to start.
