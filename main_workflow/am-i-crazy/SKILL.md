---
name: am-i-crazy
description: Stress-test an analysis, write the agreed PLAN tree, and commit its local script API contracts.
disable-model-invocation: true
metadata:
  xp-requires: "scope-modeling xiuqi-engineering-guide"
  xp-requires-alignment-readiness: "align-to-plan"
  xp-optional: "audit-scope"
---

Load the Plan writing reference of installed `/xiuqi-engineering-guide` for the interview. If it is unavailable,
name it and report that the interview is blocked. Run the interview as
[interview](references/interview.md) describes. Because this session concerns an analysis scope,
load `/scope-modeling`. Apply the plan formulation and
scope-modeling disciplines throughout the interview: challenge the plan,
sharpen boundaries and contracts, stress-test dependencies, and cross-reference
scripts. Defer edits until the plan-writing stage.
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
Before the final response, including a plans-only finish, run
`/audit-scope` on the working scope again, now with job status. Save the HTML
using the same dated path as the approval page,
and include its absolute path in the handoff. If `/audit-scope` is unavailable, report it as the missing skill
for the final HTML audit and include any completed planning work in the handoff.
