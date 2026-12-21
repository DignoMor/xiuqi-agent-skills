# Local script API contract

Serve as the specification stage of [plan writing](plan-writing.md), or as a standalone
revision of one local script API contract. Use the settled decisions to record the script’s API contract in
`spec/<script_name>.md`. A new spec normally follows
[interface decisions](interface-decisions.md) in the same conversation, including a gap check that needed
no questions; an existing spec can be revised directly from the current
conversation without a fresh grill or handoff. This stage requires installed
`/scope-modeling` and `/xiuqi-engineering-guide`; if either is unavailable,
name it and report that specification writing is blocked. Synthesize settled decisions
and ask only about unresolved requirements that materially affect the contract.

After establishing the owning scope under step 1, proceed automatically through spec writes,
minor PLAN corrections defined in step 3, commits, and handoff cleanup.
No additional confirmation is needed for these steps.

Apply the "Minimal design" section of `/xiuqi-engineering-guide` when
synthesizing requirements and acceptance criteria; preserve explicitly settled
requirements.

## Steps

1. **Pin the script.** Pin the owning leaf under
   the "Pin the scope" section of `/scope-modeling`.
   Then identify the PLAN, Local Scripts entry,
   `.scratch/handoffs/<script_name>.md`, intended spec, implementation path,
   and test seam. Read the PLAN, existing spec and handoff when present, and
   the top-level repository's state named by the PLAN frontmatter. Choose the
   evidence-gathering path:

   - New specification: inspect the relevant existing code and tests needed to
     establish the complete interface and acceptance criteria.
   - Existing specification: identify the requested requirement changes from
     the conversation and map them to affected interfaces, behavior, and
     acceptance criteria. Inspect supporting code and tests for those changes;
     reuse previously inspected evidence while its sources remain unchanged.
     Expand inspection when evidence is incomplete or a contradiction affects
     other requirements. Preserve settled requirements outside the change.

   Done when: every proposed requirement traces to the conversation, existing spec, PLAN, or inspected
   evidence, and unrelated worktree changes are identified and preserved.

2. **Check the local boundary.** Apply the
   Local program boundary reference in `/xiuqi-engineering-guide`
   to the public interface, supporting modules, and shared code. Keep acceptance criteria at the public interface; private
   helper files do not each require a separate specification. Confirm shared-code
   ownership and cross-scope dependencies against the PLAN. If the boundary
   calls for an external tool or ownership remains unresolved, return the
   specific PLAN gap to [plan writing](plan-writing.md) and keep the handoff intact.
   Done when: the public interface and ownership are clear or the exact PLAN gap
   has been reported.

3. **Synthesize the spec and minor PLAN corrections.** Use this compact spec
   structure:

   ```markdown
   # Local script API contract: <script_name>

   ## Status
   Ready

   ## PLAN contract
   <Link to the owning PLAN and identify the Local Scripts entry and named
   artifacts this script consumes and produces. Use links for traceability.
   Leave run settings, dataset inventories and approved counts in the PLAN.>

   ## Interface
   <State what one invocation covers, which inputs belong together and why, and
   what it publishes. Identify current, stale, or preserved outputs after each
   relevant outcome, including failure and rerun. For outputs consumed together,
   say when the complete set is consistent. Use a sentence or two for a simple
   contract or a compact outcome table when the caller must distinguish cases.

   Follow with a runnable example using illustrative paths and grouped inputs
   independent of the current analysis.

   Define the arguments, error diagnostics, side effects, and runtime dependencies.
   Inputs: Link each input to its authoritative definition, using upstream format
   documentation for external formats. Name the fields, keys, ordering, or other
   guarantees this script relies on. Put decisions about how to use the data
   under Required behavior.
   Outputs: Give each artifact this script owns a heading consumers can link
   to directly. Under it, define the artifact's exact format and meaning.
   Link to the authoritative definition for outputs owned elsewhere.>

   ## Required behavior
   <Define results in terms of supplied inputs and arguments. State intrinsic
   constraints and how violations are handled.>

   ## Acceptance criteria
   <Check behavior through the confirmed public seam with independent fixtures.
   Prefer small synthetic examples with known results. For a failure guarantee,
   start from the relevant output state, reach the failure point the guarantee
   covers, and check the exit status and promised output state.>

   ## Change Log
   - <YYYY-MM-DD>: Specified the local script interface.
   ```

   Apply “Reuse across analyses” from the Local program boundary in
   `/xiuqi-engineering-guide` to new and revised specs. Check that changing
   only the dataset would leave the examples, defaults, validation rules and
   acceptance criteria valid. If an existing spec enforces a run-specific
   choice, confirm any required check is covered by the PLAN. Return missing
   analysis decisions to plan writing. Treat removal of an enforced constraint
   as a behavior revision under the status rules below.
   Follow the "Python and Bash responsibilities" section of `/xiuqi-engineering-guide`.
   Specify explicit input/output paths and parameters for intended reuse, leaving
   run-specific values and runtime path resolution to Bash. Keep computation
   independent of the scope directory layout and retain intrinsic constants in
   Python. For existing specifications, identify any required interface revision
   explicitly and apply the status rules below.
   Apply every interface design rule in `/xiuqi-engineering-guide`. Preserve an
   existing spec's unchanged requirements and Change Log. Update it in place using the
   settled changes in context, revising all affected interface, behavior, and
   acceptance sections so the result is one coherent current contract. Explicit
   user revisions supersede earlier decisions; surface unresolved contradictions
   instead of silently choosing a side. Add a dated Change Log entry describing
   the revision while retaining earlier implementation entries. If revised
   requirements need implementation or renewed acceptance checks, change
   `Implemented` to `Ready`; a wording-only correction that leaves the implemented
   contract unchanged retains `Implemented`. New specs and settled revisions of
   `Draft` or `Ready` specs use `Ready`. If the settled local interface requires only a
   minor clarification to its owning PLAN entry, include that PLAN edit
   alongside the spec. A minor correction may clarify the local capability,
   spec path, or artifact wording without changing scope boundaries,
   dependencies, deliverables, or scientific intent; larger changes remain a
   PLAN gap for [plan writing](plan-writing.md).
   Done when: the spec completely defines the interface and every
   acceptance criterion is observable through the same seam callers use, and
   any minor PLAN correction is identified precisely.

4. **Write and commit automatically.** Write the spec with the status determined
   in step 3 and apply any minor PLAN correction. Before committing, review
   the complete resulting specification for consistency across its PLAN contract,
   interface, behavior, acceptance criteria, status, and Change Log. Reuse valid
   supporting evidence and resolve contradictions before completion. Make one
   specification commit in the top-level repository, following the Git guide in
   `/scope-modeling`, with `feat(spec): specify <script_name>` for creation or
   `feat(spec): update <script_name>` for revision, and push. Keep it separate
   from any PLAN commit. Preserve unrelated staged and unstaged changes.
   Done when: the committed spec has the appropriate status, the spec and any
   corrected PLAN are clean,
   and the commit contains no unrelated files.

5. **Close the handoff.** Delete the ignored
   `.scratch/handoffs/<script_name>.md`, when present, only after step 4 succeeds.
   Return the committed spec to the planning inventory. After eligible specs
   are complete, apply the branch readiness check in [plan writing](plan-writing.md#steps).
   Report the commit, resulting status, and any minor PLAN correction.
   For a spec that remains `Implemented`, report the documentation update and
   spec path without starting an implementation handoff.
   Done when: the temporary handoff is absent and the exact spec path and
   appropriate next step are reported.
