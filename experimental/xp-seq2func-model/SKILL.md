---
name: xp-seq2func-model
description: Configure and run xp-seq2func-model training, tuning, and prediction workflows.
disable-model-invocation: true
---

# XP Seq2Func model
Use the tool's official documentation website as the reference source. Read
the documentation for the requested operation. Use installed version information
and relevant command help, where available, to check compatibility.

Reuse documentation pages and command-help output already read during the
current task. Read additional pages or help when the requested operation
changes, the installed version changes, or an error reveals missing information.

Read the [XP Seq2Func model documentation](https://haiyuan-yu-lab.github.io/xp-seq2func-model-docs/) for configuration and CLI usage before running or editing model commands.

## Environment

Follow the workspace environment rule (`.xiuqi-agent-skills/doc/environment.md`, installed by
`/setup-xiuqi-workspace`). This skill's tools run in the `xp-seq2func-model`
environment.

## Capabilities

Use `train_model` to train a sequence-to-function model from a configuration
JSON and top-level pre-inheritance hyperparameter JSON. Use `tune_model` for
W&B hyperparameter sweeps defined by a tune-space JSON; its worker count must
match the visible CUDA devices, and its trial limit applies per worker. Inspect
each command's `--help` before constructing a workflow.

Use `pred_model` for inference from a configuration, checkpoint, and matching
top-level hyperparameter file. It can also calculate Captum integrated-gradient,
saliency, or DeepSHAP attributions. Keep the checkpoint, model configuration,
and hyperparameters from the same trained model, and verify their compatibility
before prediction.

All three workflows require a CUDA device and write artifacts beneath the
specified output directory. Treat configuration, hyperparameter, tune-space,
checkpoint, and prediction files as one versioned artifact chain from tuning
through training and prediction.
