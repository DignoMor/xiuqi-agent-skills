# Workspace temporary file rule

This file is the single source of truth for where temporary files go in this
workspace. Agent instructions and skills refer to it as the **workspace
temporary file rule** and speak only of **temporary files** and the
**temporary folder**; this file says what each one is here.

Temporary folder: `.xiuqi-agent-skills/tmp/` at the workspace root.

## Temporary files

A temporary file is one an agent or skill writes only to get its current task
done: no PLAN, local script API contract, or skill names it as a deliverable, record, or
evidence, and deleting it after the task loses nothing. Examples:

- captured command output, such as a workspace scan, a job record snapshot,
  or the failing command and logs handed to a worker;
- one-off probe, inspection, and conversion scripts and what they print;
- downloaded installers and archives;
- preview renders and other files made only to look at something;
- the working directory of a tool that needs one, including `TMPDIR`.

Write every temporary file under the temporary folder, in place of `/tmp`,
the home directory, a harness scratch folder, a workspace `.tmp/`, or a scope
folder.

## Layout

- Give each task one subfolder,
  `.xiuqi-agent-skills/tmp/<YYYYMMDD-HHMMSS>-<skill or purpose>/`, and keep all
  of that task's temporary files inside it. Parallel sessions and workers
  then never share a path.
- Create it with `mkdir -p`. When the temporary folder itself is missing,
  also write `.xiuqi-agent-skills/tmp/.gitignore` holding the single line `*`,
  so that nothing below it enters a commit.
- For a tool that picks its own temporary paths, set `TMPDIR` to the
  absolute path of the task subfolder for that command.
- Pass temporary paths to other agents as absolute paths.

## Lifetime

- Delete the task subfolder when the task ends. Keep it only when the user
  still has to look at something in it, and then report its path.
- A temporary file is never the sole source of a requirement, decision, or
  result. Whatever must outlive the task goes where its owner says before
  the subfolder is deleted.
- Everything under the temporary folder except its `.gitignore` may be
  deleted whenever no session is using it:
  `rm -rf .xiuqi-agent-skills/tmp/*`.

## Not temporary files

These have an owner that says where they live, and they stay there:

| Files | Owner |
| --- | --- |
| Generated jobs, job logs, and job records | the workspace job rule |
| Pipeline data, including a job's intermediate outputs and node-local scratch | the workspace data rule and the leaf's PLAN |
| Scope sidecars `.scratch/` (including `handoffs/`), `.archive/`, `.artifacts/` | `/scope-modeling` |
| Results-folder `verification/` evidence and `snapshots/` | `/present-results` |
| Environments and package caches | the workspace environment rule |
| Files a tool must write beside its target, such as atomic-write `*.tmp` files, and Python caches (`__pycache__/`, `.pytest_cache/`) | the tool that writes them; ignored under the `/scope-modeling` Git guide |
