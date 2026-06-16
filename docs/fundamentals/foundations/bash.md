# Bash & CLI — primer

## Why you need this

You will spend more time wrangling data on the command line than you spend
writing application code. Pipelines run on the shell; HPC schedulers want
shell scripts; container entrypoints are shell commands. Comfort here pays
back every day.

## The half-dozen tools you actually need

| Tool | What it does | Worth knowing |
|------|--------------|---------------|
| `ls`, `cd`, `pwd` | Navigate | Yes |
| `find` | Find files matching a predicate | Yes |
| `grep`, `ripgrep` (`rg`) | Search inside files | Yes (`rg` is much faster) |
| `xargs`, `parallel` | Run a command per matching item | Yes |
| `awk` | Cut and reshape text columns | Worth investing one afternoon |
| `jq` | Same, for JSON | Worth investing one afternoon |
| `tar`, `zstd`, `gzip` | Archive and compress | Yes |
| `ssh`, `scp`, `rsync` | Move data between machines | Yes |
| `tmux` / `screen` | Keep a session alive on a remote host | Yes |

## Idioms you'll see in this handbook

```bash
# How many FHIR bundles in a directory?
find fixtures/synthea-tiny -name "*.json" | wc -l

# Pretty-print one
jq . fixtures/synthea-tiny/*.json | less

# List all resource types across all bundles, with counts
jq -r '.entry[].resource.resourceType' fixtures/synthea-tiny/*.json \
  | sort | uniq -c | sort -rn

# Run a command per sample in parallel, 8 at a time
ls fixtures/samples | parallel -j 8 ./preprocess.sh {}
```

## Shell-script hygiene

```bash
#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

input=${1:?usage: $0 <input>}
output=${2:?usage: $0 <input> <output>}

mkdir -p "$(dirname "$output")"
./tool --in "$input" --out "$output"
```

- `set -euo pipefail` — exit on error, undefined variable, or pipe failure.
  Without these flags, a partial failure mid-pipeline can produce empty
  output that downstream steps happily consume.
- `${1:?usage:…}` — require a positional argument with a helpful message.
- Always quote `"$variable"` to survive whitespace in paths.

## What you should be able to do after this primer

- Find every file matching a pattern under a directory.
- Pipe a command's output through `awk` or `jq` to reshape a column.
- Run the same command on N inputs in parallel.
- Write a shell script that fails loudly when an input is missing.

## Where to next

[SQL](sql.md) — the other language you'll write daily.
