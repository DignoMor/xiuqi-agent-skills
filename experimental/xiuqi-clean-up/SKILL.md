---
name: xiuqi-clean-up
description: >-
  Sweep a pipeline workspace for artifacts retired by recent changes to
  xiuqi-agent-skills and for stale scratch, caches, and temp files; delete what the user
  approves and route the rest to the skill that owns it.
disable-model-invocation: true
---

# Xiuqi clean-up

A **sweep** finds leftovers in one workspace, sorts each into an action, and
deletes only what the user approves. Run [scripts/scan.py](scripts/scan.py) to
find candidates; it is read-only and prints one row per finding:

```text
class  action  path  detail
```

| Action | Meaning |
| --- | --- |
| `delete` | Disposable and reconstructable; deleted once the user approves the class |
| `ask` | Possibly user content or a job record; deleted only on an explicit yes for that path |
| `fix` | An in-place edit described in `detail`, applied once the user approves it |
| `route:<skill>` | Owned by that skill; reported, never touched here |

## Steps

1. **Define the workspace.** Use the directory that holds `AGENTS.md`, the
   current working directory by default, and confirm it with the user. Take
   the staleness threshold from the request, default 14 days.
   Done when: the workspace path and threshold are confirmed.

2. **Scan.** Run
   `python3 -I <this skill>/scripts/scan.py <workspace> --stale-days <N>` and
   save the output as a temporary file under the workspace temporary file
   rule (`.xiuqi-agent-skills/doc/tmp.md`); in a workspace without that rule,
   save it outside the workspace. Scratch trees can
   be large; allow a few minutes.
   Done when: the scan finished and its rows are saved.

3. **Vet the candidates.** Before proposing any `delete` or `ask` row, check
   that it is not in use:
   - an active job: compare paths against the job records named by the
     workspace job rule (`squeue` working directories for Slurm, the run
     ledger for bash) and drop rows under a running job's working directory;
   - another live session: drop rows changed after the scan started;
   - `ask` handoffs: open each one and say what it hands off and whether the
     work it launches has already happened (for example a committed PLAN or
     spec that covers it).
   Done when: every remaining `delete` and `ask` row is vetted.

4. **Present the sweep.** Show one table per action, grouped by class, with
   each class's row count and total size (`du -sh`). List `ask` and `fix` rows
   individually; summarize `delete` rows per class with the largest paths, and
   share the full list on request. Ask for approval per `delete` class and per
   `ask` path.
   Done when: the user has answered for every `delete` class, `ask` path, and
   `fix` row.

5. **Delete.** Rerun the scan and delete only approved paths that still
   appear with the same action, with `rm -rf -- <path>` one exact path at a
   time from the workspace root. A path missing from the rerun has changed;
   skip it and report it.
   Done when: every approved path is gone or reported as skipped.

6. **Fix.** Apply approved `fix` rows exactly as `detail` describes. Leave
   committing to the user, who decides when each top-level repository takes a
   maintenance commit.
   Done when: every approved fix is applied and its diff shown.

7. **Report.** Give the deleted classes with counts and space freed, skipped
   paths, applied fixes, and every `route:<skill>` row grouped by skill as a
   next step for the user (for example "rerun `/setup-xiuqi-workspace` to
   replace the single-manager environment rule").
   Done when: the report accounts for every scan row.

## Kept

The sweep keeps these whatever their age, because they are records or belong
to the user: generated jobs and their logs (`slurm/`, `bash/`) for every
runner, `.artifacts/`, `.archive/` (including analysis-run code sides),
present-results `snapshots/`, `.xiuqi-agent-skills/runs/` and `runs.tsv`,
`.scope-repositories/` (only `/improve-scope migrate` deletes a bare repository),
`.hippo.md`, environment folders (`.venv`, `.venvs/`, `.conda`), and every
Git-tracked file. The scanner never descends into the first three or into
environment folders.

## Retired artifacts

Each class traces to a change to xiuqi-agent-skills. When a later change retires
something else, add a class to the scanner and a row here.

| Class | Retired artifact | Retired by | Action |
| --- | --- | --- | --- |
| `rule-doc` | `environment.md` with one `Environment manager:` line | per-environment managers (v0.7.0) | route `/setup-xiuqi-workspace` |
| `rule-doc` | `environment.md` without a `## Managers` section: a tool table with a **Manager** column, an other-environments table, or a `venv` manager | per-manager environment tables and `uv` (v1.1.0) | route `/setup-xiuqi-workspace` |
| `rule-doc` | `data.md` without a `Data manager:` line | data managers (v0.5.0) | route `/setup-xiuqi-workspace` |
| `rule-doc` | missing `jobs.md` | job rule (v0.6.0) | route `/setup-xiuqi-workspace` |
| `rule-doc` | missing `tmp.md` | temporary file rule | route `/setup-xiuqi-workspace` |
| `rule-doc` | other files in `.xiuqi-agent-skills/doc/`, such as a copied `environment.<manager>.md` variant | composed environment rule (v0.5.0) | ask |
| `rule-doc` | `.xiuqi-agent-skills/bin/run-chain.sh` when the job runner is not `bash` | job rule (v0.6.0) | delete |
| `agents-md` | Missing or directory-wide workspace pointer, or a possible repeated rule in workspace harness instructions. Route file and line to setup for comparison with the active rule and review of any optional cleanup hunk. | workspace rules | route `/setup-xiuqi-workspace` |
| `old-runner` | the generated-job folder of the runner the leaf no longer uses, once the current generator exists; kept as a record of what ran | job rule (v0.6.0) | route `/align-to-plan` |
| `old-runner` | `gen_<old runner>.sh` | job rule (v0.6.0) | route `/align-to-plan` |
| `retired-entrypoint` | templates, lists, or Bash calling `YuLabDataAllocator.py` | data rule | route `/align-to-plan` |
| `plan-contract-1`, `plan-contract-2`, `plan-contract-3` | Earlier PLAN layout (missing version, 1, 2, or 3) | `plan_contract: 4` | route `/improve-scope migrate` |
| `nested-git` | nested `.git` in a non-top-level scope, `.gitmodules`, a bare repository no top-level PLAN names | one repository per top-level scope | route `/improve-scope migrate` |
| `gitignore` | a top-level `.gitignore` missing Git guide lines for sidecars, caches, or the current runner | job rule (v0.6.0) | fix |
| `present-results` | legacy `slides.md` | fixed results layout | route `/present-results` |
| `present-results` | stray top-level files or folders in a results folder | fixed results layout | ask |
| `present-results` | `verification/` runs older than the two newest | fixed results layout | delete |

## Stale scratch

| Class | What | Action |
| --- | --- | --- |
| `scratch` | each entry of a `.scratch/` (outside `handoffs/`) untouched for the threshold | delete |
| `handoff` | `.scratch/handoffs/<script_name>.md` whose `spec/<script_name>.md` is committed `Ready` or `Implemented` | delete |
| `handoff` | any other handoff untouched for the threshold | ask |
| `cache` | `__pycache__/` and `.pytest_cache/` outside environment folders | delete |
| `temp` | entries of the temporary folder `.xiuqi-agent-skills/tmp/` and of the workspace `.tmp/` and `.codex-tmp/` that predate it, and `*.tmp` or `.*.tmp.*` files, untouched for the threshold | delete |
| `unknown` | a workspace-root dot entry no current skill writes | ask |

For stale scratch and temp trees, the scanner checks directory times first, then
verifies file and symlink modification times in shortlisted trees. A recent edit
excludes the tree. An incomplete verification produces an `ask` row.
