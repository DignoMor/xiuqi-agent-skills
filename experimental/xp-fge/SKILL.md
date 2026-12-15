---
name: xp-fge
description: Prepare genomic signal datasets, train reconstruction encoders, and export row-aligned embeddings with xp-track-encoder (track-encoder CLI).
disable-model-invocation: true
---

# XP FGE

Use `xp-track-encoder` to learn fixed-length embeddings of genomic element
examples. The distribution is `xp-track-encoder`, the Python import is
`track_encoder`, and the command is `track-encoder`; `xp-fge` is the skill name.

Use the tool's official documentation website as the reference source. Read
the documentation for the requested operation. Use installed version information
and relevant command help, where available, to check compatibility.

Reuse documentation pages and command-help output already read during the
current task. Read additional pages or help when the requested operation
changes, the installed version changes, or an error reveals missing information.

Read the [documentation map](https://dignomor.github.io/xp-track-encoder-doc/llms.txt),
then the page for the requested stage before writing configurations or commands:

- [Inputs](https://dignomor.github.io/xp-track-encoder-doc/inputs/) and
  [preparation](https://dignomor.github.io/xp-track-encoder-doc/preparation/)
  for region formats, array contracts, transforms, and preparation fields.
- [Training](https://dignomor.github.io/xp-track-encoder-doc/training/)
  for fixed configuration, hyperparameters, CUDA requirements, and resume.
- [Embedding](https://dignomor.github.io/xp-track-encoder-doc/embedding/)
  for encoder compatibility, export manifests, and joins.
- [Outputs](https://dignomor.github.io/xp-track-encoder-doc/outputs/)
  for artifact families and supported scope.

## Environment

Follow the workspace environment rule (`.xiuqi-agent-skills/doc/environment.md`, installed by
`/setup-xiuqi-workspace`). This skill's tools run in the `xp-fge`
environment.

## Select the operation

Read only the guidance for the requested stage, together with its official
documentation linked above. These skill-local references organize workflow
instructions; the documentation website remains authoritative for tool behavior.

- Preparing datasets: read [PREPARATION.md](PREPARATION.md).
- Training or resuming runs: read [TRAINING.md](TRAINING.md).
- Exporting embeddings: read [EMBEDDING.md](EMBEDDING.md).

For a workflow spanning multiple stages, load each reference when reaching that
stage and reuse documentation already read under the policy above.

## Operational boundaries

Use absent or empty output directories for preparation, fresh training, and
export. Preserve existing artifacts when a command refuses a nonempty
destination; choose a new destination or explicitly resume compatible training.
Use `--debug` when a contextual CLI error needs a traceback.

Region discovery, split design, hyperparameter search orchestration, and
downstream clustering or biological evaluation belong to separate workflows.
The synthetic reference example and demonstration hyperparameters verify
mechanics only; choose scientific inputs and hyperparameters for the study.
