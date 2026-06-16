# Python — primer

> For bench scientists, clinicians, and trial coordinators who are about to
> stop pretending they're not going to write any code.

## What this primer covers

The minimum Python you need to read this handbook's examples and run the
[Getting started](../../getting-started/index.md) sequence. We do not
explain syntax line-by-line; we assume you can find an introductory
tutorial. We do explain the *idioms* that show up in biomedical pipelines.

## Idioms you'll see constantly

### `pathlib.Path` for file paths

```python
from pathlib import Path

root = Path("fixtures/synthea-tiny")
for bundle in root.glob("*.json"):
    print(bundle.name)
```

Don't string-concatenate file paths. `pathlib` handles separators, escapes,
and lets you write `path.exists()` instead of `os.path.exists(str(path))`.

### Dataclasses / pydantic for structured records

```python
from pydantic import BaseModel
from datetime import date

class Person(BaseModel):
    person_id: str
    gender: str
    birth_date: date
```

A pydantic model is *self-documenting*. Anyone reading the file sees what
shape a `Person` is supposed to have and gets a runtime validation error
if a field is missing or mistyped. For biomedical data, where one
mis-typed field can change a cohort, this matters.

### `pyarrow` and `pandas` for tabular work

```python
import pyarrow.parquet as pq
import pandas as pd

df = pq.read_table("outputs/person.parquet").to_pandas()
df["age"] = (pd.Timestamp.utcnow() - pd.to_datetime(df["birth_date"])).dt.days // 365
```

Use Parquet for intermediate storage, not CSV. Reasons covered in
[Data engineering / Concepts in depth](../../data-engineering/concepts.md).

### Type hints

```python
def count_conditions(bundle: dict, system: str) -> int:
    return sum(
        1
        for e in bundle["entry"]
        if e["resource"]["resourceType"] == "Condition"
        and e["resource"]["code"]["coding"][0]["system"] == system
    )
```

Type hints make code readable. `mypy` or `pyright` can check them; you
don't have to use a checker to get the documentation benefit.

### Virtualenvs

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[docs,dev]"
```

Never `pip install` system-wide. Every project gets its own `.venv`.
[Dependencies](../../computing/dependencies.md) goes deeper on `uv`, `pip-tools`,
and `conda`.

## What you should be able to do after this primer

- Open a JSON file, iterate its entries, pull a nested field.
- Open a CSV and a Parquet file, group-by, write back to disk.
- Read a function with type hints and pydantic models and tell what shape
  the inputs and outputs are.
- Run `pytest -q` and read the output.

If any of those are still opaque, *Automate the Boring Stuff with Python*
([free online](https://automatetheboringstuff.com/)) is the gentlest path.
For more depth, *Fluent Python* (Ramalho, O'Reilly, 2nd ed., 2022) is the
standard recommendation.

## Where to next

[Bash & CLI](bash.md) or [SQL](sql.md) — pick the one you're weaker on.
