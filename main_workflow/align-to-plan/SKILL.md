---
name: align-to-plan
description: >-
  Align one top-level scope in dependency order. Implement or repair local
  scripts, integrate workflows, submit jobs, check them after ten minutes,
  and repair and resubmit within the agreed contracts.
disable-model-invocation: true
metadata:
  xiuqi-requires: "scope-modeling"
  xiuqi-requires-implementation: "xiuqi-engineering-guide"
  xiuqi-requires-leaf-alignment: "leaf-plan-alignment xp-pipeline-tools"
  xiuqi-requires-jobs: "xp-pipeline-tools pipeline-finish"
  xiuqi-requires-contract-gap: "am-i-crazy"
---

# Align to Plan

## Invocation and authorization

Accept only `/align-to-plan <top-level-scope>` for both initial runs and
resumes. Resolve the requested scope from the request and established
context. Before dispatching work, editing files or operating jobs, verify
that its PLAN declares `scope_role: top-level` and that `top_level_scope`
matches the scope's full abstract path.

For an intermediate scope, leaf or script contract, stop. When the owning
top-level scope is known, show its command and explain that it covers the
entire active tree. Let the user invoke it separately. If the PLAN or its
scope fields are missing or inconsistent, report the gap and stop.

A valid invocation authorizes implementation, tests, review, commits,
workflow integration, job generation,
dependency-ordered submission, the ten-minute check, contract-preserving
script and Bash repairs, and resubmission.

For the active tree of the validated scope, proceed without separate approval
for required data setup changes under the workspace data rule, output writes
under the configured data roots, and use of each job's own scratch space.
This authorization extends outside the source workspace. Keep all other
external paths read-only.

State the target and planned actions, then proceed without further confirmation.
Pass only the authorized scope and actions to each worker and supporting skill.
Ask only for missing information that cannot be resolved from the existing
contracts or context. Limit destructive operations to those explicitly
required by the PLAN within the top-level scope. Preserve unrelated data and
user work. Return unresolved requirements to planning or specification.

## Coordination

Use `/scope-modeling` for scope and ownership semantics
and its Git guide for the top-level repository and commit types.
Keep PLAN and local script API contract requirements fixed during alignment.
The coordinator dispatches implementation, review and leaf work directly.
Workers return their results without delegating. Release finished workers
before scheduling more work. When delegation is unavailable, perform the
same tasks locally in dependency order, including leaf repairs. Follow the
[review procedure](references/review.md) for independent review and fallback.
Check the implementation procedure's required skills before dispatching that
stage. Resolve dependencies by their installed names. If one is unavailable,
report the missing name and affected stage and continue independent work that
can proceed. Leaf alignment uses `/leaf-plan-alignment` and `/xp-pipeline-tools`.
Job generation also requires `/xp-pipeline-tools`.

## Scope workflow

1. **Check PLANs and inventory local scripts.** Walk the active PLAN tree
   from the top-level scope, including the root and excluding sidecars.
   Read every PLAN in the project for shared contracts and dependencies.
   For contract 4, check immediate-child handoffs at each parent against
   leaf artifact contracts. Resolve project decisions at the top level and
   follow consumer references to owning leaves. Read legacy layouts as written.
   Compile each required script's owner (a leaf in contract 4), spec,
   implementation, existing tests, and runtime environment. Check PLAN contracts
   and dependencies, including external inputs. Account for local Python embedded
   in work-shell sources as a local-script gap. Require committed, clean PLANs
   and consistent local script API contracts with status `Ready` or `Implemented`.
   Check that each interface supports the planned use. Track dataset-specific
   requirements such as approved counts as workflow checks. Their absence from
   a spec is expected. Route a spec that hard-codes them for upstream revision.
   Missing implementations and tests for `Ready` local script API contracts are work to
   delegate. Missing, `Draft`, contradictory, or uncommitted requirements need
   upstream resolution. Preserve uncommitted implementation and test changes;
   report their reconciliation as a prerequisite for the affected worker.
   Build the dependency graph and resolve cycles, missing ownership, and parent
   topology inconsistencies before dispatching affected work. Hold the whole scope if the graph cannot establish which leaves are independent.

   List each required outcome from the requested PLAN tree, including parent
   handoffs, reviews and independent checks. For each, track its prerequisites,
   required evidence and current state in the session. Keep distinct outcomes
   separate even when they share a leaf or job. Record the user's rerun
   request in the session. Honor pinned analysis inputs, but ignore any
   PLAN instructions to reuse specific job attempts. On resume, recover
   the request and its attempts from execution records and rebuild the
   outcome list from current contracts, records and outputs. Revisit
   pending decisions immediately using step 5.

2. **Coordinate implementation and verify readiness.** For each `Ready`
   contract, run the [implementation procedure](references/implementation.md).
   Implement producers before consumers that depend on their code. Parallelize
   only disjoint write sets. Serialize work sharing a supporting module through
   review and commit. The coordinator serializes all commits in the shared
   top-level repository.

   For existing `Implemented` local script API contracts, verify implementation/spec/PLAN
   agreement and passing acceptance evidence. Reuse complete evidence only while
   relevant files, worktree contents, and environment match; run existing required
   tests when evidence is missing or invalidated. Repair demonstrated defects,
   including missing required implementation or acceptance coverage, through
   [implementation](references/implementation.md) against the existing contract. Unavailable environments or
   external prerequisites require resolution, not speculative code changes.
   Collect blockers across the tree. Continue independent eligible implementation
   work. Begin integration for each leaf once its own and its upstream leaves’ required scripts are committed
   as `Implemented` with valid acceptance and review evidence. Failed tests or
   unfinished review never count as readiness. Hold blocked leaves and their transitive consumers. Continue independent ready branches through integration and submission.

3. **Split into atomic alignment units.** An atomic alignment unit is one planned
   leaf whose workflow sources or data setup do not match its contracts. Inspect
   templates, standalone Bash, lists, generators, and data setup.
   Record aligned leaves separately; include planned leaves with missing workflow
   sources, or with a job generator other than the one the workspace job rule
   names, as units. Build the dependency graph across all leaves, retaining
   aligned leaves as possible producers. Resolve cycles, missing producers, and
   parent topology inconsistencies before dispatching affected units. Dispatch leaf source edits,
   required data setup, and contract-preserving repairs automatically within the
   resolved scope.

4. **Align leaves in dependency order.** Assign one worker per unit
   using `/leaf-plan-alignment`. Supply its scope,
   PLAN and local script API contract paths, the acceptance evidence collected in step 2, upstream
   artifact contracts, and the inherited authorization for in-scope changes
   and required data setup changes. Workers return blockers to the coordinator
   instead of requesting user approval. Workers reuse passing results
   while the relevant files and runtime environment remain unchanged, following
   the validation rules in `/leaf-plan-alignment`. Finish upstream alignment before dispatching dependent
   units; independent units may run in parallel. Alignment waits for upstream
   source contracts, not upstream job execution. Collect source changes, checks,
   data setup requirements, and blockers. Advance each ready branch once its sources align and its pending data setup changes have an explicit resolution plan.

   On an alignment error, resume the leaf task with the failing command,
   error output, current changes and expected contract. Reuse the worker
   when available. Repair workflow sources and rerun relevant checks automatically,
   without another routine-edit confirmation. Repeat until checks pass or the
   worker identifies a local implementation defect, an unresolved contract,
   unavailable external prerequisite, or work outside the resolved scope.
   Repair a demonstrated implementation defect through step 2,
   invalidate affected acceptance evidence, and resume leaf checks and generation.
   Contract changes return to the upstream specification or planning workflow.
   If the same failure
   recurs without new evidence or a viable repair, report the attempted fixes
   and blocker. Hold dependent units until the repair passes.

5. **Generate and submit jobs for ready branches.** Before advancing past
   each decision or review, check the PLAN for its owner and required evidence.
   Reuse approval only while it applies to the current inputs.
   Apply an agreed rule within its stated limits. When a user decision is due,
   gather the required evidence as soon as it exists, present a concrete
   recommendation with any shortfalls and ask for that decision. If evidence
   is missing, identify its producer. Hold only affected work and its consumers.
   Keep later reviews separate. Resolve required revisions and verify approval
   of the current results before releasing dependent work.

   Use `/xp-pipeline-tools` and follow the workspace job rule for generation,
   submission, dependency edges, and job records. Run each eligible leaf's job generator
   on every alignment pass, including unchanged leaves, and inspect expanded
   jobs and log paths. Route generation
   or expanded-job validation errors through the same leaf repair loop,
   then regenerate and recheck affected jobs before proceeding. Make one
   alignment commit per ready batch in the top-level repository holding its workflow-source
   and data-setup changes, separate from the implementation commits, and push.
   Use `/pipeline-finish` to evaluate run evidence independently of structural
   alignment. Choose jobs from the current request and that evidence without
   editing the PLAN:

   - By default, reuse still-valid green results and run jobs that lack them.
   - For a targeted rerun, require fresh attempts for the requested jobs.
   - For a clean rerun, require fresh attempts for every required job in the
     active tree. Continue to verify external inputs without rerunning their
     producers outside the authorized scope.

   In all cases include consumers invalidated by planned upstream reruns.
   Only attempts made for this request can satisfy its freshness requirement,
   including on resume. Check queued and running jobs before submitting.
   Hold conflicting submissions until earlier writers finish. Continue independent work.
   Record each run or reuse decision, its reason and relevant job IDs in
   the session handoff. Map jobs back to the outcome list.
   For any uncovered requirement, perform authorized
   work or identify the blocker, even on structurally aligned leaves.

   Report exact data setup changes, jobs, and dependency edges as a progress update
   and proceed automatically under the invocation authorization. Complete required
   data setup changes before submission.
   As each submission succeeds, record its job ID and dependency edges in
   the session for the handoff. Use the workspace job records for current
   status. Create a separate persistent job ledger only if the user asks for one.

   Submit in dependency order as the job rule describes. Give every job a
   dependency edge to each required submitted producer. Map
   job-level edges from the PLAN; where only scope-level edges exist,
   depend on all required producer jobs. A reused completed producer needs valid
   outputs; an active producer needs its verified job ID. Check external inputs
   before submission. On failure, report submitted jobs and hold affected jobs and their consumers. Continue independent submissions only when producer IDs and scheduler state are verified.

6. **Wait ten minutes, check jobs, and repair failures.** After completing a
   submission batch, wait ten minutes before checking every submitted job and
   any active producer reused by the batch. Use interruptible waits of at most
   sixty seconds and keep the user informed during the wait. If no jobs were
   submitted but relevant jobs are active, apply the same wait and check. If all
   results were reused from completed runs, report their verified verdicts
   without waiting.

   Read job records as the job rule describes for active and terminal states
   and exit codes; inspect job logs and use `/pipeline-finish` to verify
   completion markers and required outputs. Distinguish running, successfully
   completed, pending (with its reason), failed, and unknown states. Report pending jobs honestly; ordinary queue delay does
   not justify resubmission. Investigate missing or contradictory status evidence.

   Diagnose failures from job records, exit codes, and logs. When a repair
   can be made in Bash workflow sources while preserving the PLAN and local
   script API contracts, resume the leaf task with the evidence. Fix the template,
   standalone Bash, substitution lists, or job generator, run relevant checks,
   regenerate through the job generator, inspect expanded jobs, and commit the repair
   as a further alignment commit.

   When the evidence demonstrates a local script violates its committed spec,
   use the failing command, logs, and expected behavior to coordinate a
   repair under steps 1–2. Require passing acceptance checks, completed review,
   and the repair commit. Invalidate affected evidence and outputs, including
   those of other leaves using the repaired code. Recheck affected leaves and
   regenerate and validate their jobs under steps 4–5. For either repair,
   resubmit the affected jobs and repeat the ten-minute check.

   Reconcile dependent jobs with replacement producer job IDs. Update pending
   dependencies or replace affected pending jobs so none remain tied to failed
   attempts; avoid duplicate active jobs and preserve unaffected work. Keep both
   original and replacement job IDs and dependency edges in the session.
   Stop automatic retries when the same failure recurs without new evidence
   or a viable contract-preserving repair.

   If diagnosis requires further PLAN or local script API contract work, discuss the
   failure, evidence, and required decision with the user before proceeding on
   that branch. Report unavailable external prerequisites as blockers for the affected branches.
   Continue checking independent jobs while affected branches are blocked.

7. **Reconcile every planned outcome before handing off.** Match each item
   from step 1 to verified results or a specific outstanding state, including
   work never submitted. For reused results, explain why they remain valid.
   Revisit step 5 as soon as decision evidence arrives. Repeat steps 5–6
   for newly eligible work. Preserve verified independent results on retry.
   Continue independent checks while decisions are pending.

   Report the scope **complete** only when current evidence verifies
   every required outcome and review. Otherwise lead with **incomplete**. The ten-minute
   check permits handoff while jobs run. For each outstanding item, give its
   state, missing evidence or decision, next action, trigger and who resumes.
   Unless active follow-up is arranged, tell the user when to invoke
   `/align-to-plan <top-level-scope>` to resume execution. Offer `/audit-scope <scope> jobs only`
   for read-only monitoring.

   Group changes, job IDs and states, dependency edges, log locations, repairs
   and blockers by scope. Disclose local review passes by contract and axis,
   with the reason for each fallback.
