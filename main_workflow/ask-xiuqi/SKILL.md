---
name: ask-xiuqi
description: Find the skill that fits your stage in Xiuqi's workflow.
disable-model-invocation: true
---

# Ask Xiuqi

Route by where the work is in the analysis lifecycle. A **flow** crosses
multiple skills; an **entry point** joins at the latest stage whose inputs are
already trustworthy.

Use the selected workflow's dependency instructions. If a required skill is
unavailable, name it and the affected stage.

## Main flow: question → plan → local scripts → aligned results

1. Use `/am-i-crazy` to stress-test an analysis, agree on Aims, data flow, and Glossaries, write the PLAN tree, and commit local script API contracts. Resume settled work from the conversation or scope handoff.
2. Use `/align-to-plan <scope>` to implement ready local script API contracts, integrate the scope, submit jobs, and check them after ten minutes. Route contract changes back to `/am-i-crazy`.
3. Once results exist, the user invokes `/present-results <results-folder>` to build the results deck for review. No workflow starts it; name it as the next step.

## Human review points

When the user asks what comes next, use the conversation and available artifacts
to say where they are in the workflow. At these handoffs, offer both options
in terms of what the user can learn or do. Review is optional.

- **After planning.** When the PLAN and committed local script API contracts are ready,
  suggest `/align-to-plan <scope>` to implement and run the work. Also offer
  `/audit-scope` to read the aims and check what each scope hands to the next
  while there is still time to revisit the plan before running it.
- **After alignment.** Offer `/audit-scope` to see how the run stands against
  the plan, and `/present-results <results-folder>` to inspect the findings
  together. If results are still pending, say what the audit can show now and
  suggest the results deck once the outputs are ready. Let the user choose.

## Entry points

- Existing plans and proposed changes to them → a fresh `/am-i-crazy`
  session on the scope.
- Existing plans whose data flow has too many dependency edges or crowded
  scopes → `/improve-scope` data flow review, then its `/am-i-crazy` handoff
  for the chosen option.
- Outdated data and stale outputs in a scope → `/improve-scope` cleanup review.
- Settled analysis without trustworthy plans → `/am-i-crazy`.
- Scope with committed `Ready` or `Implemented` local script API contracts → `/align-to-plan <scope>`.
- Implementation or repair of one committed local script API contract → `/align-to-plan <spec-path>`.
- Review existing PLAN aims, scope handoffs, and job status together → `/audit-scope`.
- Read-only run or deliverable status, including detached runs → `/summarize-job`.
- A presentation from supplied material, or an outline alone → `/xiuqi-slide-deck`.
- A native Google Slides deck or an in-place revision → `/google-slide-deck`.
- Results ready for human review or sharing → `/present-results` on the
  results folder.
- Jobs that ended yesterday and today across scopes → `/morning-brief`, which
  discovers scopes and delegates one `/summarize-job` audit per scope.

## Vocabulary underneath

- **`/xiuqi-engineering-guide`** owns analysis-plan boundaries, contracts, scope
  decomposition, ordered workflows and scope handoffs, mutual
  understanding, deliverables, required local capabilities, spec paths, and
  open questions. It also owns CLI interface design and coding guidelines.
- **`/scope-modeling`** owns scope roles and tree semantics, local script/spec
  ownership, runtime environments, abstract data paths, and the Git guide: one
  repository per top-level scope and the commit types with their gates.
- **`/migrate-scope-git`** flattens a top-level scope that still carries nested
  per-scope repositories.
- **`/pipeline-finish`** owns completion markers, deliverable checks, and run
  verdicts, including green with warning when file-time fallback checks pass.

## Authorization

Follow the selected skill's authorization rules and applicable workspace
instructions. Reuse existing approval for the same scope and actions; the router
adds no confirmation gates. Invoking `/align-to-plan` authorizes its required
data setup changes and job submission without a further gate; outside that
workflow, both need explicit approval.

Keep data paths abstract, resolve them at runtime per the workspace data rule,
and edit job-generation source
artifacts rather than generated jobs.
