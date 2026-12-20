---
name: morning-brief
description: Review pipeline jobs that ended yesterday and today, identify their pipeline scopes, delegate audit-scope audits per scope, and return a combined morning brief.
metadata:
  xiuqi-requires: "scope-modeling audit-scope pipeline-finish"
---

# Morning Brief

Discover the user's recently ended jobs and report their pipeline outcomes.
The workspace job rule says where job records live and how to read them.
This is a read-only workflow; invoking it requests one `audit-scope` subagent
per discovered scope. Changes, resubmissions, and cancellations are separate tasks.

## 1. Discover ended jobs

Use yesterday at local midnight through the current time unless the user supplies
another window. Record exact bounds and timezone. Select the current user's
jobs that ended inside the window from the job records, as the workspace job
rule describes. Include jobs that ended unsuccessfully, were skipped, or were
cancelled, as well as completed jobs.

Retain each job's ID, name, state, exit code, start/end times, working
directory, and script path where available. Include jobs started before
yesterday that ended inside the window. Preserve distinct attempts when the
records expose them, and distinguish attempts from unique jobs in counts.

Collect job record evidence once for the brief and share it across scope
audits. Retain the query commands, collection timestamps and timezone,
coverage, and returned records. Batch any further record queries across
discovered jobs. Preserve this snapshot when later targeted queries supplement
it.

If job records are unavailable or incomplete, state the coverage gap. Available
logs can supply partial evidence, but file modification times alone do not
establish which jobs ended in the window. An empty successful query means no
matching jobs; an unsuccessful query means coverage is unknown.

## 2. Map jobs to scopes

Read `/scope-modeling` to identify the owning job folder
for each record. Use working directory, submitted script path, and available
log evidence. A working directory in a leaf's generated-job folder normally
belongs to that leaf; verify ownership against the scope artifacts. Resolve relative
script paths against the recorded working directory. Job names alone are not
sufficient evidence.

Group all matching jobs by canonical owning scope. Keep distinct leaf scopes
distinct rather than merging them into an arbitrary common ancestor. List jobs
with missing or ambiguous ownership separately, including the evidence needed to
resolve them. Continue auditing scopes whose ownership is established.

## 3. Delegate scope audits

Read `/audit-scope` and its job audit reference before dispatch. The morning-brief
request authorizes auditing the scopes established by discovery; pass each exact
path as the selected scope so workers do not repeat the scope confirmation gate.
Ask the user only when ambiguous ownership requires a consequential choice.

Launch one subagent per unique scope, parallel up to the available worker limit;
queue the remaining scopes as slots become free. Follow workspace model-selection
instructions. Give each worker:

- The exact scope path and the `audit-scope` skill path, with an instruction to
  run its jobs-only audit using the job audit reference and required
  dependencies. Return the audit record without writing HTML.
- The time bounds/timezone and matching job records, including attempt identities
  and the evidence used to map them to this scope.
- The shared job record snapshot, including query commands, collection
  timestamps, coverage gaps, and relevant records. Instruct workers
  to reuse it under `/pipeline-finish` and return any targeted refresh results
  with their collection timestamps.
- A read-only audit assignment and the established scope authorization.
- A request for the recursive tree, per-script verdicts, required-output and QC
  findings, and concrete warnings with evidence paths.

Have workers distinguish the selected historical runs from newer attempts and
the scope's current state. A subsequent successful rerun must not erase an earlier
failure; unrelated older failures must not be attributed to this window. The
recursive audit can include other scripts, but label them as context outside the
selected job set. A completed job record alone does not establish pipeline green;
`audit-scope` and `pipeline-finish` own that verdict.

Collect every worker result. If delegation is unavailable or a worker cannot
finish, report the affected scope and the audit gap explicitly.

## 4. Return the brief

Lead with the time window, coverage, ended-job count, scope count, and findings
that need attention. Provide a compact table with one row per scope: path,
selected job IDs (compress ranges where helpful), job outcomes, pipeline
audit verdict, and the main issue or next action. Follow with actionable warnings
and links to supporting scripts, logs, or reports. Include unresolved jobs and
unaudited scopes explicitly.

Finish only when every discovered job maps to a reported scope or an explicit
unresolved entry, and every mapped scope has an audit result or a stated gap.
For no matching jobs, return the checked window and job record coverage without
spawning workers. Recommend repairs where warranted; leave execution to a
separately authorized task.
