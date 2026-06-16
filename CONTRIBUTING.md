# Contributing to BioDataStack

Thanks for considering a contribution. This handbook lives or dies by the
quality of its citations and worked examples — corrections to either are very
welcome.

## Ground rules

- **Cite primary sources.** Every methods-bearing claim should cite the
  primary paper with a DOI (or RFC / spec URL for standards). Secondary
  textbooks are fine for orientation but not as the sole citation for a
  technical claim.
- **Prefer worked examples to assertions.** A short, runnable snippet against
  a public dataset (Synthea, MIMIC-IV demo, 1000 Genomes, ADNI demo, OASIS,
  PhysioNet demo subsets) is worth more than a paragraph of prose.
- **Calibrate to the audience.** A chapter aimed at beginners should never
  assume prior knowledge of clinical workflow, statistics, or shell. A
  chapter aimed at senior engineers should not waste their time re-deriving
  basic SQL.
- **No marketing language.** No "powerful", "robust", "cutting-edge". State
  what the thing does and what it costs.
- **Small PRs.** One chapter or one concept per PR is easier to review than a
  rewrite of a whole section.

## Local development

```bash
pip install -e ".[docs,dev]"
mkdocs serve            # http://127.0.0.1:8000
pytest                  # package tests
ruff check src tests    # lint
mkdocs build --strict   # treat warnings as errors (matches CI)
```

A page is "ready" when:

- `mkdocs build --strict` passes (no broken cross-links).
- Every claim about a method, dataset, or standard has a citation.
- Code blocks run against the fixtures in `fixtures/`.
- If the chapter introduces a new concept, the [glossary](docs/glossary.md)
  has an entry for it.

## Style

- Sentence-case headings.
- One sentence per line in prose Markdown (makes diffs reviewable).
- US English.
- Use admonitions (`!!! tip`, `!!! warning`) for asides, not bold paragraphs.

## Scope

If a topic is purely about neuroimaging, it probably belongs in
[NeuroStack](https://github.com/phindagijimana/neuro_stack), not here.
BioDataStack covers material that applies across biomedical modalities or
to non-imaging modalities specifically. When in doubt, open an issue and
we'll figure out which repo it belongs in.
