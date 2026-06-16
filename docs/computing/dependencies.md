# Dependency management

> The practice that turns "works on my machine" into "works on every
> machine, this year and next".

## The problem

A project with `pip install pandas` works today; tomorrow pandas 3.0
releases and the analysis silently changes behaviour. A pipeline
shipped without lock files cannot be re-run reliably.

## Three layers

- **Specification.** What you want. `pyproject.toml` (modern Python) /
  `environment.yml` (conda) / `Project.toml` (Julia) / `renv.lock` (R).
- **Resolution.** What gets installed given the spec, the environment,
  and available versions. A solver.
- **Lock file.** The exact set of versions + hashes resolved. The
  artefact you commit to git for reproducibility.

A reproducible project pins both the spec and the lock.

## Python — 2026 options

| Tool | Strength |
|------|----------|
| [uv](https://docs.astral.sh/uv/) | Modern, fast Rust-based; replaces pip / pip-tools / virtualenv |
| [Poetry](https://python-poetry.org/) | Mature, project-centric |
| [pip-tools](https://pip-tools.readthedocs.io/) | Minimal layer over pip |
| [conda / mamba](https://docs.conda.io/) | Cross-language; handles non-Python binaries |
| [pixi](https://pixi.sh/) | Modern conda-compatible; project-centric |
| [Hatch](https://hatch.pypa.io/) | Build + env management |

For pure-Python biomedical projects in 2026, `uv` is the strongest
default — fast, reproducible, drop-in compatible with `pip` and
`pyproject.toml`. For projects mixing Python and binary tools
(genomics, imaging), `conda` / `mamba` / `pixi` is still the pragmatic
choice.

## A minimum reproducible Python setup

```toml
# pyproject.toml
[project]
name = "myproject"
requires-python = ">=3.10"
dependencies = [
    "pandas>=2.0,<3.0",
    "pyarrow>=14",
    "polars>=1.0",
    "pydantic>=2.0",
]

[project.optional-dependencies]
dev = ["pytest>=8", "ruff>=0.5", "mypy>=1.10"]
```

Then:

```bash
uv venv
source .venv/bin/activate
uv pip compile pyproject.toml -o uv.lock
uv pip install --requirements uv.lock
```

`uv.lock` is committed. CI installs from the lock, not from
`pyproject.toml`.

## Conda — when you actually need it

For projects that pull in BWA, samtools, FreeSurfer, R + Bioconductor,
conda is hard to avoid. Use [Bioconda](https://bioconda.github.io/) +
[conda-forge](https://conda-forge.org/):

```yaml
# environment.yml
name: myproject
channels:
  - conda-forge
  - bioconda
dependencies:
  - python=3.11
  - bwa=0.7.18
  - samtools=1.21
  - bcftools=1.21
  - pip
  - pip:
      - polars>=1.0
```

`conda-lock` produces a multi-platform lock from this. Commit it.

## Pinning strategy

- **Application** (a deployable pipeline) — pin exact versions for
  every dependency, including transitive. The lock file does this.
- **Library** (a Python package others depend on) — pin loose ranges
  in `pyproject.toml`; don't pin exact versions or you'll create
  conflicts for consumers.
- **Notebook / analysis** — pin like an application. A published-paper
  notebook needs the exact same versions in two years.

## Reproducibility levels

Roughly, three tiers:

1. **"Works on my machine."** No spec; recipes in a README.
2. **Specified but unlocked.** `pyproject.toml` without a lock.
   Different installers get different versions.
3. **Locked.** Lock file committed. Same installer always gets the
   same versions.
4. **Containerised + locked.** A Docker image with the lock baked in.
   Same bytes-identical environment forever (until the OS-level
   security patches expire).

The handbook's [Reproducibility checklist](reproducibility.md) targets
level 4 for production research pipelines.

## Common traps

- **System pip overwriting the venv.** Always activate; check
  `which pip`.
- **pip install -U during research.** Upgrading mid-project changes
  results.
- **conda + pip mix without conda-lock awareness.** pip-installed
  packages can shadow conda ones; conda export misses them.
- **Native binary that's manylinux but not for your glibc.** Old HPC
  nodes with old glibc reject newer wheels.
- **Frozen environment that's two years stale.** Security patches
  matter. Plan periodic upgrades, with regression tests.

## Where to next

[Reproducibility checklist](reproducibility.md) — the practice that
ties everything together.
