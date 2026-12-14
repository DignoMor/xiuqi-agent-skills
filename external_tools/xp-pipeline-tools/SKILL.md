---
name: xp-pipeline-tools
description: Generate Slurm, Python, or Bash jobs with buddingScripts following the workspace job rule, wire abstract data paths into them through the workspace data rule, and set up the YuLabDataAllocator config. Apply when drafting job wrappers, expanding job templates, passing pipeline data paths into jobs, or when YUHOME or the allocator config is missing or invalid.
---

# XP pipeline tools

Use the tool's official documentation website as the reference source. Read
the documentation for the requested operation. Use installed version information
and relevant command help, where available, to check compatibility.

Reuse documentation pages and command-help output already read during the
current task. Read additional pages or help when the requested operation
changes, the installed version changes, or an error reveals missing information.

Read the [XP pipeline tools documentation](https://dignomor.github.io/xp-pipeline-tools-doc/) for installation, configuration, CLI, and library usage.

## Environment

Follow the workspace environment rule (`.xiuqi-agent-skills/doc/environment.md`, installed by
`/setup-xiuqi-workspace`). This skill's tools run in the `xp-pipeline-tools`
environment.

## Generate jobs

Use `buddingScripts` to expand parameterized templates into Slurm, executable
Python, or Bash job wrappers. Inspect `buddingScripts --help` and the relevant
`slurm`, `plainPy`, or `bash` subcommand help before constructing a workflow.
The Slurm mode also configures scheduler resources, the interpreter, and an
optional Conda environment activation; the workspace job rule says when to
use that flag and how other managers are activated instead.

For pipeline jobs, use a template `.sh` with `#headerN#` placeholders,
per-job values in `lists/`, and the job generator that the workspace job rule
(`.xiuqi-agent-skills/doc/jobs.md`, installed by `/setup-xiuqi-workspace`)
names, which invokes the matching `buddingScripts` subcommand to write the
generated-job folder. The job rule also owns submission, dependency edges,
and job records.

## Resolve data paths

Follow the workspace data rule (`.xiuqi-agent-skills/doc/data.md`, installed by
`/setup-xiuqi-workspace`) for how abstract data paths resolve on this machine
and which operations change the data setup. When that rule names
`YuLabDataAllocator` as the resolver, it is installed in this skill's
environment.

When `YUHOME` is unset or the allocator config is missing or invalid, follow
the guided setup in [allocator-setup.md](allocator-setup.md) before resolving
any path.

For pipeline workflows, resolve abstract paths in Bash at runtime and pass the
resolved paths through the Python program's documented arguments. Keep abstract
path selections in Bash templates or substitution lists so local Python
programs remain independent of pipeline path allocation and layout.

Illustrative wiring; replace the placeholders and argument names with those
from the program's specification, and the resolution step with the one the
workspace data rule gives:

```bash
resolved_input="<abstract-input-path resolved per the workspace data rule>"
python '<script-path>' --input "$resolved_input"
```
