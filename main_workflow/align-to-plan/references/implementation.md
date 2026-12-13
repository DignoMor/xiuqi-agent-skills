# Implementation

The coordinator runs this procedure for each contract, including standalone
repairs. Assign only the worker task in step 2 to the implementer. The
coordinator owns review scheduling, completion metadata and the commit.

## Steps

Load `/scope-modeling` for ownership of the PLAN and local script API contract and the runtime contract, and
`/xiuqi-engineering-guide` for interface design and the coding guidelines.

Apply the "Minimal design" section of `/xiuqi-engineering-guide` during
implementation and review.
Resolve decisions about new durable artifacts or stronger guarantees through
`references/specification.md` in `/am-i-crazy`, or through its
`references/plan-writing.md` for PLAN changes.

1. **Pin the work.** Identify the confirmed owning scope, committed spec,
   owning PLAN entry, implementation path, test seam, and runtime. Accept a
   clean `Ready` spec, or a clean `Implemented` spec needing a repair against
   its existing contract. Inspect the top-level repository named by the PLAN
   frontmatter, record its HEAD as the review fixed point, and preserve
   unrelated changes. Uncommitted edits to the affected implementation or tests block initial dispatch until reconciled.
   In `/am-i-crazy`, use `references/interface-decisions.md` and
   `references/specification.md` for missing or contradictory requirements.
   Use `references/plan-writing.md` for PLAN gaps.
   Return unresolved gaps to planning before proceeding.

2. **Implement test-first.** The coordinator assigns a fresh worker under the workspace
   delegation model or performs the worker task locally when delegation is
   unavailable. Supply the owning scope,
   committed PLAN and spec paths, allowed implementation and test paths,
   runtime, upstream contracts and the guidance above. Release the worker
   after collecting its evidence.

   **Worker task.** These limits also apply when correcting review findings.

   - **Edits.** Work within the assigned implementation and test paths.
     Small supporting modules must follow the local program boundary in
     `/xiuqi-engineering-guide` and respect planned ownership and dependencies.
   - **Read-only inputs.** Use the committed PLAN, spec and upstream contracts
     as fixed requirements. Return conflicting interfaces and contract gaps
     to the coordinator for planning.
   - **Checks.** Follow [test-first](test-first.md) in red-green slices at
     the seam named by the committed acceptance criteria. Apply the coding
     guidelines in `/xiuqi-engineering-guide` and test observable behavior
     through the public interface. Run single test files regularly. Finish
     with the owning script's acceptance tests and relevant scope tests in
     the documented environment. Expand coverage when changed shared behavior
     or dependency contracts require it.
   - **Handoff.** Return pending paths (including new files), changes,
     acceptance commands and results, source revisions, worktree state,
     runtime and dependency versions. Stop before review, spec edits or commit.
     Integration and submission are outside this task.

3. **Coordinate [review](review.md).** Use the original fixed point and
   pending paths. For corrections, resume the implementer or supply a new
   worker with the step 2 inputs, pending changes, evidence and findings.
   Work locally if needed. Continue the same task without repinning HEAD.
   Reconcile unexpected edits before resuming. Collect updated checks and
   both review reports. Hold completion on failed checks, unresolved
   requirements or incomplete review.

4. **Finalize in the implementation commit.** Confirm that the reviewed
   implementation and tests still match the pending changes. Recheck and
   review any intervening changes to those files. Before committing,
   set `## Status` to `Implemented`, ensure `## Change Log` exists, and add a
   dated entry describing the implementation or repair. Verify these conditions
   for every implemented spec touched. Make one implementation commit in the
   top-level repository, following the Git guide in `/scope-modeling`, holding
   the implementation, tests, and corresponding specs with a one-line
   imperative subject, preserving unrelated staged and unstaged changes.

5. **Return the result.** Report the owning scope, commit, acceptance commands
   and results, review results, relevant source revisions and worktree state,
   runtime environment and dependency versions. Include the review method and
   any fallback reason for each axis.
   For standalone use, report `/align-to-plan <scope>` as the next step.
   Alignment owns integration and the alignment commit.

Done when: the specified behavior passes acceptance checks, review is complete,
and the implementation, tests, `Implemented` status, and dated change log are
committed together, with the task's paths clean.
