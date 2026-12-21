---
name: scope-modeling
description: >-
  Apply analysis scope semantics to job folders, recursive scopes,
  leaves, local script API contracts, sidecars, runtime environments, top-level Git
  repositories, artifact registration, and scope dependencies. Use when an analysis plan or pipeline
  discussion involves those concepts, or to set or switch a scope's Git origin
  to a local bare repository or a remote Git URL.
metadata:
  xiuqi-requires-analysis-runs: "xiuqi-engineering-guide"
  xiuqi-requires-local-programs: "xiuqi-engineering-guide"
  xiuqi-requires-run-verdicts: "pipeline-finish"
---

# Scope Modeling

Supply the pipeline-specific semantics used while formulating an analysis plan:
challenge scope boundaries, stress-test dependency edges, cross-reference
scripts, and identify missing runtime information. `/xiuqi-engineering-guide` owns the
general plan structure; this skill owns what an analysis scope means.

Merely reading a `PLAN.md` does not require this skill.

Read [SCOPE_MODEL.md](SCOPE_MODEL.md) when defining or evaluating scope
structure, directory ownership, specs, handoffs, or run
evidence. It is the authoritative reference for scope structure and ownership.
For artifact lookup and registration, use the [artifact lock contract](SCOPE_MODEL.md#artifact-lock) and its helper.
Read [GIT_GUIDE.md](GIT_GUIDE.md) before any commit, when locating a scope's
repository, or when setting or switching its [origin](GIT_GUIDE.md#origin).
Apply the relevant review disciplines below.

## Scope disciplines

Done when: every discipline below that the discussion touches has been applied —
no relevant edge unchecked, no fuzzy term unchallenged, no script
cross-reference skipped, and every unresolved detail surfaced.

### Pin the scope

Accept a scope explicitly named by the user or already confirmed in the
conversation or an authorized handoff. Ask for confirmation only when the
scope is inferred, ambiguous, or changes.

### Challenge against the plan

When the user states a term, path, or dependency that conflicts with the
existing PLAN.md, call it out. "Your plan says scope X depends on Y, but
you're now saying it consumes Z — which is it?"

### Sharpen fuzzy boundaries

When the user is vague about what a scope does, propose a precise statement.
"'Process the peaks' — do you mean filter, call, or quantify? Downstream
scopes need a **contract**, not an intention."

### Stress-test dependencies

When scope relationships are discussed, invent concrete edge cases. "If
scope A's output format changes, does scope B break silently or fail loudly?
What does the **contract** say?"

### Check spec ownership

Keep cross-scope purpose, ordering, artifact contracts, required local
capabilities, runtime constraints, and intended spec paths in `PLAN.md`. Keep
each local script's entrypoint, arguments, inputs, outputs, observable behavior,
invariants, errors, side effects, runtime dependencies, and acceptance criteria
in its referenced `spec/*.md`. Treat a missing or contradictory spec as an
inconsistency; do not reconstruct its interface from implementation.

### Cross-reference with scripts

When the user states what a scope produces or consumes, check the owning
`PLAN.md` and referenced local script API contracts first. Inspect workflow sources,
generated jobs, tests, or implementation when needed to verify the specific
claim or resolve a contradiction. Reuse evidence already inspected while its
sources remain unchanged. Surface contradictions and name the document that
owns the correction. Explicit full audits retain their coverage requirements.

### Resolve the top-level scope

Read `top_level_scope` and `scope_role` from the PLAN.md frontmatter before
acting on a scope. Name the working subscope and the top-level scope
separately. Run Git from the top-level directory and follow the commit types
in [GIT_GUIDE.md](GIT_GUIDE.md). A PLAN.md without frontmatter, or a nested
`.git` or `.gitmodules` below the top-level scope, is an un-migrated scope:
report it and route to `/improve-scope migrate`.

### Commit accepted work

When the user accepts the results of your work on a scope, check Git status
and commit any remaining Git-managed changes that belong to that work without
waiting for a separate request. Follow the Git guide's commit types and gates.
Leave unrelated changes untouched, even in files you edited. Report the commit
hashes or explain what prevented completion.

### Document the leaf tool environment

When a leaf's runtime is discussed or its PLAN.md is touched, ensure the plan
names the tool environment that runs its jobs under **External dependencies**.
If it is missing, surface it as unresolved. An interactive formulation may ask
the user for it; `/am-i-crazy` records it as an `OPEN:` item.

### Keep analysis runs only on request

Treat a dated folder under a scope's resolved data path or `.archive/` as an
analysis run, not a subscope, per [SCOPE_MODEL.md](SCOPE_MODEL.md#analysis-runs).
Propose analysis runs only when the user indicates an old analysis should be
kept for reference; otherwise the scope keeps its single live output. When a
run-keeping scope is discussed, ask which run each consumer pins and confirm
the PLAN and lists declare it.

### Record design choices sparingly

Only record a choice under **Approaches** in the top-level Proposal when all three hold:

1. **Hard to reverse** — changing your mind later costs meaningfully
2. **Surprising without context** — a future reader will wonder why
3. **A real trade-off** — genuine alternatives existed and you picked one

If any is missing, skip it.
