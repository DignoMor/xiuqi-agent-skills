---
name: align-to-plan
description: >-
  Automatically implement local scripts, align leaves in dependency order,
  generate and submit jobs with their dependency edges under the workspace job
  rule, and check jobs after ten minutes with automatic contract-preserving repairs and
  resubmission.
disable-model-invocation: true
---

# Align to Plan

For a single local script API contract path, delegate only the [implementation procedure](references/implementation.md) for that contract and report its checks and commit. For a scope, run the complete workflow below.

Coordinate alignment of the working subscope identified by the user or
established conversation context, and its tree. Use
`/scope-modeling` for scope and ownership semantics
and its Git guide for the top-level repository and commit types.
Keep PLAN and local script API contract requirements fixed during alignment.
[implementation](references/implementation.md) is this skill's implementation
worker stage and owns implementation, tests, and specification completion
metadata; leaf workers own workflow sources.
Check the implementation procedure's required skills before dispatching that
stage. Resolve dependencies by their installed names. If one is unavailable,
report the missing name and affected stage and continue independent work that
can proceed. Leaf alignment uses `/leaf-plan-alignment` and `/xp-pipeline-tools`.
Job generation also requires `/xp-pipeline-tools`.
Invoking this skill authorizes the complete in-scope workflow: implementation,
contract-preserving repairs, checks, commits, required data setup changes,
job generation, dependency-ordered submission, and post-submission script and Bash
repairs and resubmission. Proceed without confirmation
gates. Carry this authorization into every delegated worker and supporting skill;
the coordinator supplies the scope and authorization those workflows require.
State the resolved scope and planned actions as progress updates, then continue.
Ask only for missing information that cannot be resolved from the existing
contracts or context. Keep destructive operations limited to those explicitly
required by the PLAN; preserve unrelated data and user work. Return unresolved
requirements to the planning or specification workflow.
Implementation runs in subagents; the coordinator can remain in the planning
conversation.

## Steps

1. **Check PLANs and inventory local scripts.** Read `top_level_scope` from
   the working subscope's PLAN frontmatter and state both scopes. Walk the
   active PLAN tree below the working subscope, excluding sidecars, and read
   the other PLANs under the top-level scope for the contracts they share. Compile each required script's owning scope, spec,
   implementation, existing tests, and runtime environment. Check PLAN contracts
   and dependencies, including external inputs. Account for local Python embedded
   in work-shell sources as a local-script gap. Require committed, clean PLANs
   and consistent local script API contracts with status `Ready` or `Implemented`.
   Missing implementations and tests for `Ready` local script API contracts are work to
   delegate. Missing, `Draft`, contradictory, or uncommitted requirements need
   upstream resolution. Preserve uncommitted implementation and test changes;
   report their reconciliation as a prerequisite for the affected worker.
   Build the dependency graph and resolve cycles, missing ownership, and parent
   topology inconsistencies before dispatching affected work. Hold the whole scope if the graph cannot establish which leaves are independent.

2. **Delegate implementation and verify readiness.** For each `Ready` local script API contract,
   spawn a subagent to run the [implementation procedure](references/implementation.md) for the given spec path. Supply the owning
   scope, committed PLAN and local script API contract paths, allowed implementation/test
   paths, runtime, and upstream contracts. Use the applicable workspace's
   delegation model and give the worker a fresh context based on these durable
   sources. Implement producers before consumers that depend on their code;
   independent workers may run in parallel only when their write sets are
   independent. Serialize every worker's commit phase, since all share the
   top-level repository, and serialize workers sharing a supporting module
   through review as well.

   Require each worker to finish acceptance checks, review, and a commit containing
   implementation, tests, `Implemented` status, and the dated Change Log entry.
   Collect acceptance commands/results, source revisions and worktree state,
   runtime environment and dependency versions, review results, and commit IDs.
   A delegated worker returns to this coordinator rather than launching alignment.

   For existing `Implemented` local script API contracts, verify implementation/spec/PLAN
   agreement and passing acceptance evidence. Reuse complete evidence only while
   relevant files, worktree contents, and environment match; run existing required
   tests when evidence is missing or invalidated. Delegate demonstrated defects,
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

4. **Delegate leaf alignment in dependency order.** Launch one subagent per unit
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

   On an alignment error, call the owning leaf subagent again with the failing
   command, error output, current changes, and expected contract. Reuse the same
   subagent when available; otherwise launch a replacement with that context.
   Have it repair workflow sources and rerun relevant checks automatically,
   without another routine-edit confirmation. Repeat until checks pass or the
   worker identifies a local implementation defect, an unresolved contract,
   unavailable external prerequisite, or work outside the resolved scope.
   Delegate a demonstrated implementation defect through [implementation](references/implementation.md), collect its repair commit,
   invalidate affected acceptance evidence, and resume leaf checks and generation.
   Contract changes return to the upstream specification or planning workflow.
   If the same failure
   recurs without new evidence or a viable repair, report the attempted fixes
   and blocker. Hold dependent units until the repair passes.

5. **Generate and submit jobs for ready branches.** Use `/xp-pipeline-tools` and
   follow the workspace job rule for the job generator, submission,
   dependency edges, and job records. Run each eligible leaf's job generator
   on every alignment pass, including unchanged leaves, and inspect expanded
   jobs and log paths. Route generation
   or expanded-job validation errors through the same leaf-subagent repair loop,
   then regenerate and recheck affected jobs before proceeding. Make one
   alignment commit per ready batch in the top-level repository holding its workflow-source
   and data-setup changes, separate from the implementation commits, and push.
   Use
   `/pipeline-finish` to determine the fresh-run set
   independently of structural alignment. Reuse green results only when still
   valid; include consumers invalidated by planned upstream reruns. Account for
   queued/running attempts before creating duplicate submissions.

   Report exact data setup changes, jobs, and dependency edges as a progress update
   and proceed automatically under the invocation authorization. Complete required
   data setup changes before submission.
   Submit in dependency order as the job rule describes, capture job IDs, and
   give every job a dependency edge to each required submitted producer. Map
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
   fits within Bash workflow sources and existing PLAN/local script API contract
   contracts, recall the owning leaf worker with the evidence. Fix the template,
   standalone Bash, substitution lists, or job generator, run relevant checks,
   regenerate through the job generator, inspect expanded jobs, and commit the repair
   as a further alignment commit.

   When the evidence demonstrates a local script violates its committed spec,
   send the failing command, logs, and expected behavior to the implementation
   worker under steps 1–2. Require passing acceptance checks, completed review,
   and the repair commit. Invalidate affected evidence and outputs, including
   those of other leaves using the repaired code. Recheck affected leaves and
   regenerate and validate their jobs under steps 4–5. For either repair,
   resubmit the affected jobs and repeat the ten-minute check.

   Reconcile dependent jobs with replacement producer job IDs. Update pending
   dependencies or replace affected pending jobs so none remain tied to failed
   attempts; avoid duplicate active jobs and preserve unaffected work. Record
   original and replacement job IDs and dependency edges. Stop automatic retries
   when the same failure recurs without new evidence or a viable contract-preserving repair.

   If diagnosis requires further PLAN or local script API contract work, discuss the
   failure, evidence, and required decision with the user before proceeding on
   that branch. Report unavailable external prerequisites as blockers for the affected branches.
   Continue checking independent jobs while affected branches are blocked.

   Hand off scope-grouped changes, job IDs and states, dependency edges, log
   locations, repairs, blockers, and `/summarize-job <scope>`. Running jobs satisfy
   this initial check; report them as running and end without waiting for full
   completion. Include pending or unknown states explicitly in the handoff.
