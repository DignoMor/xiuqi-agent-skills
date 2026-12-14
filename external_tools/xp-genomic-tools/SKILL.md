---
name: xp-genomic-tools
description: Use XP genomic analysis tools (RGTools, GenomicElementTools, ExogenousSequenceTools, and MotifTools) and their documentation.
disable-model-invocation: true
---

# XP genomic tools

Use the tool's official documentation website as the reference source. Read
the documentation for the requested operation. Use installed version information
and relevant command help, where available, to check compatibility.

Reuse documentation pages and command-help output already read during the
current task. Read additional pages or help when the requested operation
changes, the installed version changes, or an error reveals missing information.

Read the [public agent index](https://dignomor.github.io/xp-genomic-tools-docs/llms.txt) first. Follow its indexed pages for the task branch — exhaustive lookup (`llms-full.txt`), reference conventions, Python / BedTable APIs, GenomicElementTools, ExogenousSequenceTools or MotifTools CLI, formats, and the boolean-mask dtype rule.

## Environment

Follow the workspace environment rule (`.xiuqi-agent-skills/doc/environment.md`, installed by
`/setup-xiuqi-workspace`). This skill's tools run in the `xp-genomic-tools`
environment.

## Workflow

- Use `RGTools` for Python workflows. Use `GenomicElementTools`, `ExogenousSequenceTools`, and `MotifTools` for CLI workflows.
- Prefer a CLI command when it already exposes the required operation.
- Inspect the relevant console script and subcommand `--help` before constructing a workflow. Compose subcommands when one operation does not produce the requested result.
- Use `MotifTools` for motif-centric generation and transformation:
  - `anti_motif` derives anti-motif MEME collections.
  - `pwm_seq` samples sequences from a named PWM.
  - `random_seq` generates seeded random sequences with optional motif exclusions.
  - `barcodes` exhaustively enumerates motif-filtered barcodes.
- Use `GenomicElementTools tss_relative_mutagenesis` for sequential, strand-aware
  replacement rounds over TREbed regions.
