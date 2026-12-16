---
name: summarize-job
description: >-
  Audit a pipeline scope: build the recursive job tree, check leaf scripts for
  finish status and outputs, report green or inconsistencies.
disable-model-invocation: true
metadata:
  xiuqi-requires: "scope-modeling pipeline-finish"
---

# Summarize Job

Read-only audit of a pipeline **scope**. Load
`/scope-modeling` for scope ownership and artifact
contracts, and `/pipeline-finish` for completion
evidence and run verdicts. Monitor detached runs without waiting for user
confirmation that jobs finished. Direct the user to `/align-to-plan <scope>`
to resume execution.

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
   required PLAN/spec deliverables, and dependencies. Report queued or running
   jobs without waiting. Include QC plots and human-facing reports when required
   by the PLAN; optional products do not affect green. Reuse a caller-supplied
   timestamped job record snapshot under `/pipeline-finish`. When none is
   supplied, collect job records in a batch for the selected runs and
   record the query, collection time, and coverage. Supplement the snapshot only
   for missing records, ambiguous attempts, or active states needing refresh;
   include the evidence timestamps and any coverage gaps in the report.
   Done when: every script has a verdict — green, green with warning, queued,
   running, failed, or a concrete inconsistency/uncertainty — with none skipped.

5. **Report.** Compare the audited work with required PLAN outcomes. List
   unsubmitted work, pending reviews and outcomes without a matching script
   or verified result under warnings. Report the scope as incomplete while
   any requirement remains outstanding, even if every script is green.
   Present the substep tree and per-leaf / per-script status.
   Done when: the report follows the template below and covers the full tree
   from step 2 with every audit verdict from step 4.

## Report template

```markdown
# Job summary: <root scope>

## Tree
<root>/
├── <step-or-job>/          [sidecar: .scratch/ …]   # optional note
│   └── <leaf>/
│       ├── <generated job>  ✅
│       └── <generated job>  <inconsistency one-liner>
└── …

## Warnings and inconsistencies
- <leaf>/<script>: <marker absent with passing sanity checks | running | failed | output missing/empty | stale dependency | …>
```

Use ✅ for green and ✅ ⚠️ for green with warning, always stating the warning.
