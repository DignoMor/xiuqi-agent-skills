---
name: xp-reporter-assay
description: Process paired-end QUASARR-seq reporter libraries into element-level activity calls, QC plots, and ExogeneousSequences exports.
disable-model-invocation: true
---

# Reporter assay pipeline

Use the tool's official documentation website as the reference source. Read
the documentation for the requested operation. Use installed version information
and relevant command help, where available, to check compatibility.

Reuse documentation pages and command-help output already read during the
current task. Read additional pages or help when the requested operation
changes, the installed version changes, or an error reveals missing information.

Read the [reporter-assay pipeline documentation](https://haiyuan-yu-lab.github.io/reporter-assay-pipeline-doc/)
for workflow, configuration, and command usage before editing or running
pipeline commands.

## Environment

Follow the workspace environment rule (`.xiuqi-agent-skills/doc/environment.md`, installed by
`/setup-xiuqi-workspace`). This skill's tools run in the `reporter-assay`
environment.

## Capabilities

Use `yulab_reporter_pipe` to process raw pre- and post-transfection FASTQ pairs
through trimming, record parsing, orientation assignment, ID-map construction,
post-transfection matching and quantification, element mapping, and RNA/DNA
activity calling. Prefer the grouped `prep_lib`, `process_pretrans`,
`process_pretrans_cw_only`, `process_posttrans`, and `call_activity` commands for
standard workflows; use `step1` through `step9` for targeted reruns or
debugging. Grouped commands remove their managed intermediates after success by
default, so add `--no-delete-intermediate` when those files must be retained.

Use `yulab_reporter_qc` for read-only diagnostic plots covering
pre-transfection UMI and barcode support, between-replicate activity
concordance, and forward-versus-reverse orientation agreement. Use
`yulab_reporter_export ES` to convert activity outputs and reference FASTA files
into an ExogeneousSequences FASTA plus stat annotation `.npy` files.

Inspect each command's `--help` and the relevant subcommand help before
constructing a workflow. Keep the pipeline outputs, reference FASTA files,
negative-control annotations, QC inputs, and export inputs from the same
library and processing run.
