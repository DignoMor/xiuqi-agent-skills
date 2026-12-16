---
name: pipeline-finish
description: Install pipeline completion markers when creating or modifying job templates, and interpret markers or file-time fallback evidence when auditing pipeline runs.
---

# Pipeline Finish

Own the completion marker and run verdict rules used by `/align-to-plan` and
`/summarize-job`.

## Write the marker

Install this block after `set -euo pipefail` in the source Bash template or
standalone work script. Regenerate generated jobs from their sources. If an EXIT
trap already exists, integrate its cleanup so the original exit code is
preserved and exactly one marker is printed per invocation.

```bash
pipeline_finish() {
  local ec=$?
  local st=fail
  [[ $ec -eq 0 ]] && st=ok
  printf '[PIPELINE] status=%s exit=%s job=%s end=%s\n' \
    "$st" "$ec" "${SLURM_JOB_ID:-${XP_JOB_ID:-local}}" "$(date -Is)"
}
trap pipeline_finish EXIT
```

The stdout contract is:

```text
[PIPELINE] status=<ok|fail> exit=<code> job=<id> end=<ISO8601>
```

## Interpret run evidence

Identify the run and its actual stdout path from the job records and log
locations the workspace job rule describes; do not assume every log is named
`<job>.out`. Reuse job record evidence collected for the current audit,
including a caller-supplied snapshot with query commands, collection
timestamps, coverage, and attempt identities. This satisfies the job-state
check for covered, unambiguous terminal attempts. A snapshot
of ended jobs alone does not establish whether a newer attempt exists.

Query only for missing records, ambiguous attempts (including conflicting run
evidence), or queued/running states that need refreshing for the requested audit.
Batch those queries where possible and retain their collection timestamps. On a
resumed audit, refresh previously active states once when available; report queued
or running jobs without polling. State the observation time and any coverage gap.
Keep selected historical attempts separate from newer attempts and current state.
An old success marker must not stand in for a newer attempt.

For the selected run, use its last `[PIPELINE]` marker when present:

- `status=ok` with `exit=0` is successful completion; `end` is the finish time.
- `status=fail` or a nonzero exit code is failure, regardless of existing outputs.
- A malformed or contradictory marker is an inconsistency, not permission to
  use the marker-absent fallback.

Check every required PLAN/spec deliverable, including QC plots and human-facing
reports, against its declared contract. Require existence and non-emptiness
unless the contract explicitly permits an empty result. Use workflow sources
to resolve concrete output and dependency paths; when contracts are missing,
report that gap and identify any outputs inferred from scripts. Optional
products do not affect the verdict.

Verify that each required product belongs to the selected run and intended
inputs. Check contract changes even when dimensions match. Use evidence such
as a run manifest, recorded input identities or content checks linking a
report to its source. When a fresh result is required, an old product at the
expected path cannot satisfy it. Report uncertain provenance as inconclusive
under either marker or fallback checks.

A successful marker plus passing deliverable and dependency checks is **green**.
Dependencies must exist and must not have changed after the recorded finish.
Outputs may have been written well before completion: do not require their
mtime to be at or after the finish log.

When no marker exists, perform a file modification-time sanity check alongside
the same deliverable checks. Compare required output files with their consumed
inputs and available run/log times; use a known start–finish interval when
available. Do not use directory mtime as a substitute for product-file times.
State the timestamps and any clock tolerance used. Missing evidence or
preserved timestamps that prevent a meaningful comparison are inconclusive.

If these checks pass, report **green with warning: no pipeline finish line;
file-time sanity checks passed**. This fallback does not override evidence of
a queued, running, failed, or cancelled attempt. If checks fail or cannot be
evaluated, report the concrete inconsistency or uncertainty.

Keep run success separate from structural alignment: a historical green run
does not prove that current PLANs, local script API contracts, code, or workflow sources agree.
