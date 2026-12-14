---
name: am-i-crazy
description: Stress-test an analysis, write the agreed PLAN tree, and commit its local script API contracts.
disable-model-invocation: true
metadata:
  xp-requires: "scope-modeling xiuqi-engineering-guide"
  xp-requires-migration: "migrate-scope-git"
  xp-requires-alignment-readiness: "align-to-plan"
  xp-requires-plan-approval: "audit-scope"
  xp-optional-final-audit: "audit-scope"
---

Load the Plan writing reference of installed `/xiuqi-engineering-guide` for the interview. If it is unavailable,
name it and report that the interview is blocked. For a requested migration or update to current scope conventions, first
follow discovery and any necessary repository repairs in `/migrate-scope-git`.
Use its inventory throughout the interview. Resolve routine Git choices
automatically, including in an already flat tree. Reserve questions for
unsettled requirements or risks of losing work. Run the interview as
[interview](references/interview.md) describes. Because this session concerns an analysis scope,
load `/scope-modeling`. Apply the plan formulation and
scope-modeling disciplines throughout the interview: challenge the plan,
sharpen boundaries and contracts, stress-test dependencies, and cross-reference
scripts. Defer content edits until the plan-writing stage.
If `PLAN.md` exists in the scope or child scopes, use it to guide the session.
Test each change the user proposes to existing plans against their Aims and
contracts before grilling it: say whether it is applicable, conditionally
applicable, contradictory, or outside the scope, cite the plan evidence, and
name every scope, contract, and dependency it affects.

Filter the interview questions before presenting each round. Reuse answers
already settled in the conversation or existing plans unless the user is
reconsidering them or inspected evidence reveals a contradiction. Resolve
routine presentation and organizational choices automatically when they leave
scientific meaning, scope boundaries, artifact contracts, dependencies, and
caller workflows unchanged. Briefly state those choices so the user can correct
them. Ask about consequential unresolved decisions, including scientific intent,
scope boundaries, artifact contracts, dependencies, and meaningful tradeoffs.
Surface missing or contradictory requirements for resolution rather than
silently treating them as routine choices.

Apply the "Minimal design" section of `/xiuqi-engineering-guide` when
proposing workflow steps and deciding which choices are routine.

Continue in this conversation with [plan writing](references/plan-writing.md).
Carry the interview decisions into the written PLANs, then get approval of
their Aims, scope handoffs, and Glossaries on the `/audit-scope` review page
before the PLAN commit. Resume from existing plans or scratch
handoffs when possible. After the PLAN commit, resolve consequential interface
decisions and commit the required local script API contracts using the linked procedures.
Finish with the branch readiness check in plan-writing step 10 and report the alignment handoff.
Before the final response, including a plans-only finish, follow **Audit
delegation** in full mode with job status. Reuse the dated approval path.
Include the verified report's absolute path and any evidence gaps in the
handoff. If the final audit is incomplete, report the blocker and completed
planning work. Never present the approval page as the final audit.

## Audit delegation

For each approval review, revision, final audit, and retry, start a new
subagent with no inherited conversation history. Supply the absolute working
scope and HTML output paths, mode, and any applicable run selection, job
record snapshot, or prior job results. Give the subagent these instructions:

1. Before auditing, read the complete installed `/audit-scope` skill, its
   HTML template, and all applicable dependencies, including
   `/summarize-job` when full mode needs additional job evidence.
2. Independently discover and read the current working-tree PLANs, including
   uncommitted edits. Generate the requested report following `/audit-scope`.
3. Reopen the saved HTML and verify every requirement for the requested mode,
   including graph interactions. Return the absolute report path, PLANs
   covered, results by section and check, and unresolved issues. Separate
   unavailable evidence (what you tried and why it was unavailable) from
   skipped work (which required steps remain undone).

As parent, compare the returned coverage with the current scope inventory
and requested mode. Accept evidence gaps only where `/audit-scope` permits
them and the page documents them. Treat unavailable isolation, a missing
audit skill or report, unaccounted PLANs, skipped requirements, or failed
checks as an incomplete audit. Report the gaps and retry after resolving them.
