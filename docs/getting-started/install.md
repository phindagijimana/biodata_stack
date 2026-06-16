# 1. Installing your environment

## Prerequisites

- Python ≥ 3.10.
- `git`.
- A POSIX-ish shell (Linux or macOS; on Windows, WSL2 works fine).
- ~500 MB of free disk (the package is small; the imaging tutorials later
  on need more).

You do **not** need Java, R, Spark, or a database server for the Getting
started sequence.

## Clone and install

```bash
git clone https://github.com/phindagijimana/biodata_stack.git
cd biodata_stack

python -m venv .venv
source .venv/bin/activate

pip install -e ".[docs,dev]"
```

The `[docs,dev]` extras install MkDocs Material (so you can render the site
locally) and pytest + ruff (so you can run the tests). If you only want to
run the worked examples, `pip install -e .` is enough.

## Verify the install

```bash
python -c "import biodata_handbook as bh; print(bh.__version__)"
pytest -q
```

You should see a version string and a green pytest line. If pytest fails on
a clean machine, that's a bug in the handbook — please open an issue.

## Get the fixture dataset

The fixture is a 10-patient Synthea FHIR bundle, checked into the repo at
`fixtures/synthea-tiny/`. No download step is needed for Getting started.

For the later [tutorials](../tutorials/index.md) you'll need credentialed
datasets — see those chapters for download instructions and the relevant
DUA / training requirements. Each tutorial cites the exact dataset version
it was written against.

## Render the site locally (optional)

If you want to browse this handbook offline:

```bash
mkdocs serve
```

Then open <http://127.0.0.1:8000>. The site rebuilds on every save, so this
is also how you preview a contribution before opening a PR.

## Where to next

[Your first FHIR / OMOP dataset](first-dataset.md) — load the fixture and
look at one patient.
