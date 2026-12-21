# Plan writing

Consolidate knowledge the agent already holds into a `PLAN.md` for the
working subscope and every active subscope below it. Load the Plan writing reference in `/xiuqi-engineering-guide`
for the plan definition and `/scope-modeling` for scope semantics and its Git
guide.
For every missing, committed `Draft`, or contradictory committed local-script
spec, also create the disposable scope-local handoff for interrupted or
separate-session specification work. Continue specification gap checks in this
conversation by default. Preserve uncommitted spec work as described in step 7.
The planning stage (steps 1 to 8) writes no specs, implementations, tests,
workflow sources, or data. The specification stage (step 9) runs
[interface decisions](interface-decisions.md) and [specification](specification.md) as part of this skill.

After establishing the scope under step 1, the Aims, data-flow, and Glossary
approval in step 6 is the one human approval gate. The user approves against
the review page built from the written, uncommitted PLANs. After it, proceed
automatically through reconstructable `.scratch/handoffs/` changes, the PLAN
commit in step 8, and the specification stage without further approval.

## Steps

1. **Discover.** Pin the working subscope under
   the "Pin the scope" section of `/scope-modeling`. Read
   `top_level_scope` from its PLAN.md frontmatter and state both the working
   subscope and the top-level scope; a missing frontmatter or nested `.git`
   routes to `/improve-scope migrate` before planning. Then recursively build the
   active scope tree below the working subscope from the conversation, existing
   plans, and scope-bearing workspace directories. Exclude `.archive`,
   `.artifacts`, and `.scratch` sidecars. Treat a path as a subscope only when
   evidence identifies it as a logical pipeline scope.
   Done when: the top-level scope is named, every active scope at or below the
   working subscope appears exactly once, and every exclusion agrees with
   `/scope-modeling`.

2. **Gather.** For every scope, assemble the conversation, its existing
   `PLAN.md`, every other PLAN.md under the top-level scope, pipeline sources,
   local specs, tests,
   implementations, and read-only data-path resolutions. Inventory scope-owned
   Python expressed as files, `python -c`, heredocs, or piped stdin. Apply the
   Local program boundary reference in `/xiuqi-engineering-guide`
   to decide which Python is inventoried and which is exempt.
   For a leaf's External dependencies, inspect the launcher in the job
   generator or job template to identify the configured tool environment.
   Use evidence from the specific run for claims about what actually ran or
   succeeded. Leave execution verification to `/audit-scope`.
   A retrospective leaf might say “The historical tool environment is
   undocumented, so its dependency versions are unknown. A rerun requires
   the Apptainer image `signal-prep-v2.sif`, selected by the
   `apptainer exec` line in the leaf's Slurm job template.”
   Build one working evidence inventory mapping each scope, artifact contract,
   dependency, and local script to its inspected sources and current Git/worktree
   state. Reuse it through formulation, handoff reconciliation, and verification;
   refresh entries when their sources change or evidence is incomplete. Keep
   this inventory in task context; it requires no new durable artifact.
   Done when: every fact considered for the plan traces to the conversation or
   inspected evidence and every Python operation within that boundary is inventoried.

3. **Resolve PLAN gaps.** Locate every gap in its owning scope and template
   section. Fill evidence-backed omissions and preserve unsupported choices as
   one precise `OPEN:` item. Map each inventoried pipeline Python operation to one small
   `script/<script_name>.py` entry with its required capability, artifact
   contracts, runtime constraints, and intended `spec/<script_name>.md`. Apply the
   same boundary to supporting modules and shared code, and record shared-code
   ownership and dependencies. When the boundary calls for an external tool,
   record external tool selection and its runtime and artifact contract as a
   PLAN question.
   Done when: every gap is evidence-backed or represented once as `OPEN:`,
   every inventoried pipeline operation maps to a small script or external tool, and no
   relevant evidence remains unchecked.

4. **Formulate.** Pass the complete scope tree through `/xiuqi-engineering-guide`.
   Apply the "Python and Bash responsibilities" section of
   `/xiuqi-engineering-guide`: record run-specific configuration
   in the workflow and describe local Python capabilities independently of the
   scope directory layout. Leave exact interface arguments to local script API contracts.
   Apply the contract 4 role table to each scope and keep shared artifact
   contracts, dependency edges, and open questions consistent with every plan
   under the top-level scope, including siblings outside the working subscope. For revisions, use the evidence inventory to identify affected plans,
   follow changed contracts to their producers and consumers, and include any
   parent summaries or dependency edges that must change. Edit plans outside
   the working subscope only to keep shared contracts and project-level decisions consistent, and report
   those edits explicitly. Preserve settled content elsewhere. Continue checking consistency across the complete tree,
   expanding the affected set when those checks reveal another required change.
   Done when: every known fact has one owning plan location, every missing fact
   is open, and no parent and child plans contradict one another.

5. **Write affected plans.** Use `references/PLAN_TEMPLATE.md` in `/xiuqi-engineering-guide`
   to create missing plans and update affected sections of existing plans.
   Revisit the `OPEN:` questions affected by the revision. When the evidence
   shows the responsible person settled a question, write the decision into
   the relevant contract in the owning PLAN and remove the resolved question.
   Remove **Open questions** when the last question closes and drop empty headings.
   Implementation behavior alone cannot establish human approval. For each
   affected question still open, retain its owner and any step that must wait.
   Put agreed decision rules and required reviews in the owning workflow.
   PLAN approval leaves those reviews pending. Leave edits uncommitted until step 8.
   Write only plans whose content changes; preserve unchanged files. Give every
   plan the frontmatter naming the top-level scope, its role, and
   `plan_contract: 4`. When a plan to be written still uses the earlier layout,
   rewrite the whole plan into the current layout following the migration
   table in `/xiuqi-engineering-guide`, and report that migration explicitly. Every
   discovered scope must still have a complete plan. Mark unknowns as `OPEN:`
   at the owning scope. During migration include affected owners before
   removing legacy content. Report any blocked transfers and preserve the
   original version until resolved.
   Done when: each PLAN covers its role, parents describe immediate children,
   and each required script and artifact contract has one owning leaf.

6. **Get approval on the review page.** This is the one human approval gate
   and the last human revision point. Follow **Audit delegation** in `/am-i-crazy`
   in plan-only mode. Set the output path to
   `<top-level scope>/.artifacts/<working scope name>_audit_<YYYYMMDD>.html`.
   Keep this path for the final audit. Show the top-level numbered Aims
   and project Glossary once, even for a subscope review. Show inputs,
   outputs and numbered handoffs for each reviewed scope. Preserve relevant
   legacy terms and aims until migrated.

   If the audit is incomplete, report the gaps, leave PLAN edits uncommitted,
   and stop before requesting approval. Otherwise, present the review yourself.
   In chat, give the page's absolute path, name the plans that changed and
   the handoff numbers they touch, and present any additional changes directly
   for plans outside the working scope. Refer to handoffs by their
   page numbers from here on, as the user will.

   Ask once and wait for approval; `/xiuqi-engineering-guide` does not ask on its
   own. A handoff from an earlier session is a proposal; it does not stand in
   for this approval. Fold requested changes back
   through steps 4 and 5, repeat step 6 with a new subagent, and present
   the revised page until approved.
   That approval confirms mutual understanding of the Aims, the data flow,
   and the Glossary. If the user stops without approving, leave the PLAN
   edits uncommitted and report their paths.
   Done when: the user has approved the Aims, scope handoffs, and
   project Glossary on the page.

7. **Reconcile local handoffs.** For each Local Scripts entry, derive the script
   stem and inspect its intended spec plus the top-level repository's state.
   Handle uncommitted spec changes first; for committed specs, check agreement
   with the PLAN before routing by status. Check whether the reusable interface
   supports the planned invocation. A different selection or expected count
   alone needs no spec revision. Route a spec that imposes a run-specific
   constraint through the contradictory-spec procedure below.
   Reuse unchanged evidence from the
   inventory. Create missing handoffs, refresh those whose launch context has
   changed, and remove stale handoffs under the rules below; preserve handoffs
   already current. An unchanged plan does not exempt a missing or stale
   handoff from reconciliation.

   - Missing spec or committed `Draft` consistent with the PLAN — write or refresh
     `.scratch/handoffs/<script_name>.md`. Include the owning scope and PLAN,
     the exact Local Scripts entry, evidence already inspected, unresolved
     interface decisions, and this resume instruction: read the handoff and
     sources, run
     [interface decisions](interface-decisions.md) for consequential gaps, then continue to [specification](specification.md).
     The handoff supports interruption; it does not require a session break.
   - Committed, clean `Ready` spec consistent with the PLAN — remove a stale
     grill handoff and route implementation through `/align-to-plan <top-level-scope>`
     according to the final branch readiness check.
   - Committed, clean `Implemented` spec consistent with the PLAN — remove a
     stale grill handoff; no development session is needed.
   - Contradictory committed spec — create or refresh
     `.scratch/handoffs/<script_name>.md` in the owning scope. Reference both
     durable PLAN and local script API contract paths and the relevant Local Scripts entry, explain
     the contradiction, preserve known settled decisions with their sources,
     and identify unresolved interface questions. Continue with
     [interface decisions](interface-decisions.md) to resolve the contradiction, then
     [specification](specification.md). For a resumed session, instruct it to read the handoff
     and both durable sources first.
   - Uncommitted spec — preserve the spec and any existing handoff unchanged.
     Report reconciliation of that worktree change as the next action before a
     specification gap check can begin.

   Handoffs summarize launch context but never become the sole source of a
   requirement or decision.
   Done when: every required local script has exactly one next action, every
   missing-spec, committed `Draft`, or contradictory committed-spec grill route
   has a current handoff, and no committed, clean `Ready` or `Implemented` spec
   consistent with the PLAN retains a stale handoff. Uncommitted specs and
   their existing handoffs remain unchanged.

8. **Check and commit.** Re-read every written plan and refresh its
   inventory entries. Verify contracts and dependencies across the complete
   scope tree using that inventory; reread other sources only when changed,
   incomplete, or needed to resolve a contradiction. Confirm that the project
   Aims, Glossary and affected handoffs still match what the user approved
   in step 6; a plan edited since then returns to step 6 for a new approval
   instead of being committed.
   Then make one PLAN commit in the top-level repository following the Git
   guide in `/scope-modeling`, with a subject such as
   `feat(spec): update analysis plan`, and push to origin. Report the PLAN
   diff summary with the commit; do not wait for approval of it. Keep
   `.scratch/handoffs/` ignored and out of commits. Preserve unrelated staged
   and unstaged changes; include only this run's plans.
   Done when: the changed plans match the approved Aims, data flow, and project Glossary
   and are committed, pushed, and clean.

9. **Report and run the specification stage.** Report PLAN paths and commits,
   blocking `OPEN:` items, and each script's next action. After the planning
   commit, continue directly through [interface decisions](interface-decisions.md) and [specification](specification.md)
   for eligible scripts in this conversation, reusing the evidence inventory.
   Each local script API contract lands as its own commit without an approval gate. Process producer
   contracts before dependent consumers and reuse decisions shared by scripts.
   Unresolved PLAN requirements block only the scripts that depend on them;
   preserve the uncommitted-spec boundary from step 7. A clean `Ready` spec
   goes to `/align-to-plan <top-level-scope>` for delegated implementation when its branch is ready; an `Implemented` spec needs only alignment readiness verification.
   If the user requested plans only, or work is interrupted or intentionally
   split into sessions, return the exact resume actions and scratch handoff paths.
   Done when: plans are committed and consistent, and eligible specification
   work has continued or has an explicit reason and actionable resume path.

10. **Check readiness for alignment.** After the final specification commit,
    or after inventorying existing contracts when no edits are needed, compare
    the requested tree with the "Check PLANs and inventory local scripts" step
    of `/align-to-plan`.
    Reuse the inventory and verify the final repository state, including staged
    and unstaged changes to affected paths.

    For each active leaf, verify that its PLAN and the upstream contracts it
    relies on are clean and committed. Trace each required local script to its
    owner and a clean, consistent, committed `Ready` or `Implemented` spec.
    Check producer and consumer agreement, ownership, dependency edges, and
    consequential open requirements. Uncommitted edits to affected implementations
    or tests block their worker. A `Ready` spec may still need all its code and tests.

    Resolve planning gaps within the existing planning and approval rules, then
    recheck affected branches. Report ready leaves and blocked leaves, including
    downstream consumers. Check decisions inherited from parent PLANs even
    when all scripts are ready. An unresolved required choice blocks readiness
    for that outcome and the full scope. For each blocker or future review,
    give the PLAN path, affected work, reason, evidence needed, owner and next action.
    If the graph cannot establish independence, hold the requested scope.
    When any branch is ready, give the actual `/align-to-plan <top-level-scope>`
    invocation using the PLAN’s `top_level_scope`. Explain that alignment
    checks the entire project and identify the branches known to be ready.
    Alignment verifies runtime prerequisites and acceptance evidence on entry. End with the
    handoff; the user invokes alignment separately.
