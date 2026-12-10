# Implementation

Serve as the implementation worker stage of `/align-to-plan`, or as a
standalone single-specification repair. Implement [test-first](test-first.md),
[review](review.md) the pending changes, and apply the pipeline local-script
completion contract.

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
   unrelated changes. Uncommitted edits to the affected implementation or tests block the worker until reconciled.
   In `/am-i-crazy`, use `references/interface-decisions.md` and
   `references/specification.md` for missing or contradictory requirements.
   Use `references/plan-writing.md` for PLAN gaps.
   When delegated, return these gaps to the coordinator without changing
   requirements or starting another workflow.

2. **Implement test-first.** Follow [test-first](test-first.md) and build the
   specified behavior in red-green slices at the seam the committed spec's
   acceptance criteria name. Apply the coding guidelines in
   `/xiuqi-engineering-guide` through the committed interface. Allow small supporting modules under
   `/xiuqi-engineering-guide`'s local program boundary, respecting planned ownership and
   dependencies and testing observable behavior through the public interface.
   If the committed specification requires a conflicting interface, route the
   revision through `references/specification.md` in `/am-i-crazy` first.
   Keep PLAN changes and integration/submission outside this local implementation
   task. Complete relevant acceptance checks
   in the documented environment and resolve review findings before committing.
   Run single test files regularly and, once at the end, the owning script's
   acceptance tests and relevant tests within its scope. Expand testing when changed shared behavior or dependency contracts
   require it.
   Then run the [review](review.md) on the pending changes, with the HEAD
   recorded in step 1 as its fixed point, and resolve its findings before the
   completion commit.

3. **Finalize in the implementation commit.** Before committing,
   set `## Status` to `Implemented`, ensure `## Change Log` exists, and add a
   dated entry describing the implementation or repair. Verify these conditions
   for every implemented spec touched. Make one implementation commit in the
   top-level repository, following the Git guide in `/scope-modeling`, holding
   the implementation, tests, and corresponding specs with a one-line
   imperative subject, preserving unrelated staged and unstaged changes. A failed check or unfinished review
   leaves the work incomplete; do not claim an implementation completion commit.

4. **Return the result.** Report the owning scope, commit, acceptance commands
   and results, review results, relevant source revisions and worktree state,
   runtime environment and dependency versions. When delegated, return this
   evidence to the alignment coordinator; do not launch alignment recursively.
   For standalone use, report `/align-to-plan <scope>` as the next step.
   Alignment owns integration and the alignment commit.

Done when: the specified behavior passes acceptance checks, review is complete,
and the implementation, tests, `Implemented` status, and dated change log are
committed together, with the task's paths clean.
