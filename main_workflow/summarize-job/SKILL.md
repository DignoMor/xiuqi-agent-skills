---
name: summarize-job
description: >-
  Audit a pipeline scope: build the recursive job tree, check leaf scripts for
  finish status and outputs, summarize overall and per-scope status.
disable-model-invocation: true
metadata:
  xiuqi-requires: "scope-modeling pipeline-finish"
---

# Summarize Job

Read-only audit of a pipeline **scope**. Load
`/scope-modeling` for scope ownership and artifact
contracts, and `/pipeline-finish` for completion
evidence and run verdicts. Monitor detached runs without waiting for user
confirmation that jobs finished. Keep the tree, verdicts and all evidence
required by `/pipeline-finish` in the audit record. Apply the reporting
rules below to what the user sees.

## Steps

1. **Pin scope.** Pin the root scope under
   the "Pin the scope" section of `/scope-modeling`. When none is named, infer the
   root job folder from available context, such as open editors or the nearest
   ancestor that is a job.
   Done when: one absolute or workspace-relative root path is established
   under this rule.

2. **Build the job tree.** Recurse under the confirmed root. Classify every
   child directory as a job node, a **leaf**, or a sidecar (see scope-modeling).
   Omit sidecars from the active tree; note their presence once under the
   parent if useful.
   Done when: the tree lists every job node and **leaf** under the root, and
   every omitted sidecar is accounted for (named or explicitly none).

3. **Collect leaf scripts.** For each **leaf**, list executable job scripts:
   the generated jobs in its generated-job folder (see the workspace job
   rule) first; otherwise standalone bash (`.sh`) that run the work (not the
   job generator).
   Done when: every **leaf** has an explicit script list (or an explicit
   "no job scripts" note).

4. **Audit each script.** For every script from step 3, check the selected run's
   current state and apply `/pipeline-finish` to its completion evidence,
   required PLAN/spec deliverables, and dependencies. Record active states without
   waiting. Include QC plots and human-facing reports when required
   by the PLAN; optional products do not affect green. Reuse a caller-supplied
   timestamped job record snapshot under `/pipeline-finish`. When none is
   supplied, collect job records in a batch for the selected runs and
   record the query, collection time, and coverage. Supplement the snapshot only
   for missing records, ambiguous attempts, or active states needing refresh;
   include the evidence timestamps and any coverage gaps in the record.
   Done when: every script has a verdict — green, green with warning, queued,
   running, failed, or a concrete inconsistency/uncertainty — with none skipped.

5. **Check scope completeness.** Account for every required PLAN outcome,
   including unsubmitted work, pending reviews and requirements without
   a matching script or verified result. A scope with outstanding work is
   incomplete even when every script is green.

## Report

Show only the overall status followed by one status per audited scope,
including the root. Identify scopes by unique scope paths. Group scripts
under their owning scope.

```text
Overall       🔴 Red
study         🔴 Red
study/import  🟢 Green
study/fit     🔴 Red
study/review  🟡 Yellow
```

Take the worst status across each scope's own checks and child scopes,
then across all scopes for the overall status. Apply these rules in order.

- 🔴 Red for a failed or cancelled selected attempt, contradictory evidence or a
  confirmed violation such as stale dependencies or missing required
  outputs after completion.
- 🟡 Yellow for queued, running or unsubmitted work, pending reviews,
  warnings (including green with warning), or insufficient evidence.
  An empty script list alone cannot establish success.
- 🟢 Green when all required checks and outcomes are verified without warnings.

When the user or calling workflow asks for detail, include the requested
part of the record. A full report includes the tree, individual jobs,
run labels, job IDs, verdicts and reasons, outstanding work, warnings,
observation times, coverage gaps and supporting evidence. Include relevant
timestamps and caveats with each detailed verdict. For resumption guidance,
use the PLAN’s `top_level_scope` in `/align-to-plan <top-level-scope>` even
when monitoring a single branch.
