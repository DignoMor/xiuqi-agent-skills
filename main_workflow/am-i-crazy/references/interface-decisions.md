Continue from [plan writing](plan-writing.md) in the same conversation by default. Reuse
its evidence inventory and settled decisions; refresh evidence when sources
change or a contradiction needs investigation. Read a scratch handoff when
resuming interrupted work or using a separate session.
Start every session, before asking grilling questions, with a brief description
of what the target script does and one minimal invocation in a shell code
block. Base both on the local analysis plan, handoff, and existing script when
available. Show only required arguments; label a proposed interface as
provisional and use explicit placeholders for unresolved values.

Review the required contract for gaps. Reuse answers settled in the conversation,
PLAN, or existing specification unless the user revises them or inspected evidence
reveals a contradiction. Investigate discoverable facts directly.

Automatically choose routine interface details and test organization when they
preserve required behavior, scientific meaning, artifact contracts, and meaningful
caller choices. Briefly report these choices and their basis. Ask only about
consequential unresolved requirements or choices; present independent questions
together with recommendations and wait for their answers before resolving
choices that depend on them. Missing information warrants a question only when
it affects the required contract and cannot be established from evidence.

This skill owns its question filter and completion rule; it does not invoke the
exhaustive [interview](interview.md). Zero questions is a valid outcome.

Apply the "Minimal design" section of `/xiuqi-engineering-guide` to the
interface and acceptance criteria. Apply the blocker discipline below to
optional hardening instead of treating it as a routine choice.

Apply the "Python and Bash responsibilities" section of `/xiuqi-engineering-guide`
when settling the interface. Expose explicit paths and parameters for intended
reuse; keep run-specific values and data path resolution in the Bash caller.
Apply “Reuse across analyses” in the guide’s Local program boundary before
classifying requirements. A settled PLAN value can determine how Bash calls
or checks the script without imposing any requirement on its interface.
Shape the interface with the interface design rules in
`/xiuqi-engineering-guide`.

## Blocker discipline

Prefer the smallest decision that satisfies the existing PLAN contract. Before
recommending an answer, classify it as one of:

1. **Required** — demanded by the PLAN or unavoidable inspected evidence.
2. **Interface choice** — changes a required input, output, meaning, or caller
   workflow without expanding the PLAN.
3. **Optional hardening** — adds provenance, infrastructure, dependencies, or
   guarantees beyond the current PLAN.

Ask about unresolved required behavior and interface choices. Do not recommend
optional hardening as the default answer; report it separately as optional
only when it materially helps the user evaluate the interface.

A recommendation that requires any new external release or capability,
retraining or rerunning completed work, Git or infrastructure setup, a new
durable artifact/schema, or work in another scope must state that consequence
in the question and include the minimal contract-preserving alternative. Such
a consequence is never auto-settled.

Call something **blocking** only when it already blocks the requested PLAN
contract or no contract-preserving implementation path exists. A stronger
provenance or compatibility policy introduced during the grill is an optional
tradeoff, not a discovered blocker.

As decisions are made, maintain a consequence record in the conversation.
For each new dependency, required rerun, new durable artifact, cross-scope
change, or condition that prevents the requested next step, record the decision
that introduced it, whether it is pre-existing or grill-introduced, and any
explicit user acceptance. Update entries when decisions change or are superseded;
this record requires no new durable artifact.

Before completing the gap check, reconcile the record against every settled
recommendation so no consequence is omitted. Distinguish pre-existing blockers
from grill-introduced consequences. Reuse explicit acceptance already given for
each unchanged consequence; obtain acceptance for introduced consequences that
are new, changed, or not yet explicitly accepted. A generic approval of the round
is insufficient.

Finish when required inputs, outputs, observable behavior, and acceptance criteria
are sufficiently settled to implement and verify the PLAN contract, and the
consequence record is reconciled. Optional hardening does not extend the review.
Return changes to scope boundaries, dependencies, deliverables, or scientific
intent to [plan writing](plan-writing.md) before finalizing the affected specification.

Continue directly to [specification](specification.md) in the same conversation, including when
no questions were needed. Reuse authorization for the established scope and
workflow; ask only if required authorization is missing. An interrupted or
intentionally separate session uses the scope-local scratch handoff to resume.
