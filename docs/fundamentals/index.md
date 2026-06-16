# Fundamentals

> Mental models, vocabulary, and the few number-shaped things you can't skip.

This section is the conceptual ground floor. It does not teach you to
program, do statistics, or do biology — there are entire books for each.
It teaches you the parts that show up in *every* later chapter, and gives
you a primer for each adjacent discipline so you can skim the rest.

## Core mental models

- **[The biomedical data landscape](landscape.md)** — modalities, who
  produces them, who consumes them, the lifecycle from acquisition to
  archive.
- **[Identifiers & linkage](identifiers.md)** — MRN vs. encounter ID vs.
  person ID; record linkage; the difference between a *natural* and a
  *surrogate* key.
- **[Units, encodings & dates](units.md)** — SI vs. conventional units, the
  ISO 8601 traps, time-zones, leap seconds, and the
  Date-of-Service vs. Date-of-Entry distinction.
- **[Controlled terminologies](terminologies.md)** — what a code system is,
  how versions work, how `system + code` together form a stable concept,
  and why valuesets exist.

## Computational & math foundations

The [computational & math foundations](foundations/index.md) sub-section is
a stack of short primers — Python, Bash, SQL, statistics, probability,
linear algebra, plus the biology / epidemiology / clinical-workflow
primers — designed so you can read the rest of the handbook even if your
formal training in any of them is thin.

If your formal training in all of them is strong, skip this whole
sub-section and go straight to [Modalities](../modalities/index.md).

## How to read

Read the four core-mental-model chapters in order; they reference each
other heavily. Each is ~10–15 minutes. The foundations sub-section is a
buffet — read what you need.
