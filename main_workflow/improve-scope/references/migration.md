# Migrate a scope

Read the scope model and Git guide in `/scope-modeling` and Plan writing
in `/xiuqi-engineering-guide`. Use the guide's minimal design rule.

Apply the `/scope-modeling` artifact lock contract to presentations.
Keep existing local paths and Slides links. Workspace-only presentations
need no data allocation, copy or `materials_path` backfill.

## Migration-only overrides

Only during migration, the following rules take precedence over the
Git guide and the usual planning procedure for the requested migration.
Keep all other requirements, including commit types and final audit.

- Run discovery and reversible repairs immediately. Replace per-step
  destructive confirmations with the single optional cleanup decision below.
  For Git-only requests, stop after repository verification.
- For a scope upgrade, run discovery and repairs even on flat trees.
  Then continue directly with `/am-i-crazy` in this session. If planning
  routed here, return to the existing planning session without restarting
  discovery or invoking migration again. Carry these overrides through
  the interview. Skip separate baseline and shared-understanding prompts.
  Ask about unresolved consequential choices. Include relevant existing
  PLAN edits in the written plans and obtain the usual review-page approval
  after writing and before committing. Skip an empty PLAN commit.
- In plan-writing step 7, preserve pending specs and handoffs initially.
  At the start of step 9, replace the blanket hold on uncommitted specs
  with the reconciliation below. Repeat step 7 for newly committed specs.
  Keep unresolved edits on hold. At readiness review, hand remaining
  template changes to alignment unless they expose a requirement gap.

## Discover once

1. Pin the requested working scope and its top-level repository. Use existing
   PLAN metadata, scope roles and the workspace layout for legacy trees.
   Ask only if the boundary is ambiguous or expanding the request is necessary.
   Exclude `.archive`, `.artifacts` and `.scratch`. Inventory every active PLAN,
   nested Git directory or gitfile, gitlink, submodule registration, category
   link and corresponding bare origin. Check local branches, unpushed work
   and whether any Git storage is shared. Inspect each repository from its
   own root before detaching it.
2. Compare HEAD, index, working files and untracked paths, including deletions
   and ignored sources. Use the current working tree as planning evidence.
   Preserve paths, data, historical records and settled requirements by
   default. Record pre-existing changes by scope, commit type and purpose in
   the planning inventory. A diff alone cannot establish scientific intent.
   Never ask the user to choose a Git baseline, split hunks or group commits.
3. If topology, origin, tracked files, ignore rules and scope fields conform, skip
   repository changes entirely. An older plan layout alone belongs to plan
   writing. Continue to plan modernization for a full upgrade.

## Repair only what is missing

- Verify the top-level repository and its configured origin per the Git guide
  before edits. Preserve custom local and server destinations. If origin is
  missing, restore the verified existing workspace default unless a different
  destination is specified.
  Preserve conflicting remotes or divergent histories and report the specific
  conflict. Never force a push.
- For nested scopes, retain recoverable copies of Git metadata, index and
  local-only work outside the tracked tree before detaching. Import the
  committed source trees as ordinary files, deepest first, replacing gitlinks
  in their owning indexes. Preserve staged and unstaged differences separately
  against that baseline, including deleted and untracked files. Stop the
  affected conversion if this cannot be done losslessly. Resolve gitfiles
  and submodule names from Git configuration, never guess storage paths.
  Remove only matching registrations and empty submodule manifests.
- Merge `top_level_scope` and `scope_role` into each active PLAN's frontmatter
  using the scope model. Use `top-level` for the root, `leaf` for runnable
  children and `intermediate` for grouping scopes. Preserve other fields
  and body edits. Leave `plan_contract` unchanged until plan writing migrates
  the body. Keep the Git guide's ignore list and add `**/`-prefixed copies
  of its Slurm and Bash job patterns for nested leaves. Remove redundant nested rules
  and untrack generated files without removing working copies. Check that
  templates, lists and generators remain tracked.
- Isolate structural changes from pending content (use a temporary index
  if needed). Inspect the staged diff, commit only a nonempty migration
  with the Git guide's subject and push. Verify the remote tip, scope fields,
  tracked sources, absence of active nested Git entries, gitlinks and tracked
  ignored files, and preservation of the original pending changes.
- Detach a category gitlink only with independent top-level Git storage.
  Isolate and report category changes separately. Leave sibling projects,
  shared storage and the top-level bare repository intact. Retain displaced
  metadata and nested bare repositories by default. If permanent cleanup is
  requested, verify ownership, sibling independence and recovery first, then
  get one informed confirmation covering the exact deletions and any history
  loss, including category Git metadata or category PLAN removal. Omit uncertain
  targets. Optional cleanup never blocks planning.

Report repairs, commits, retained storage and unresolved paths.

## Modernize plans

For a full upgrade, pass the inventory to the planning workflow. Compare
each active scope in the requested tree with the current engineering guide
template and migration table by role. For contract 4, reconcile project
content at the root and artifact and script contracts at owning leaves before
removing duplicate sections. Preserve original plans for blocked transfers. Include missing, malformed and legacy plans
even when scientific aims are unchanged. Repair evidence-backed omissions,
preserve decisions, dependencies and deliverables, and record unsupported
requirements as `OPEN:`. Update the contract version only with the matching
body. Use the normal written PLAN review and final audit. Never treat
migration as permission to redesign data flow or remove stale outputs.

## Reconcile an explicit scope upgrade

After the approved PLAN commit (or approval with no PLAN diff), refresh the
inventory. Apply the Git guide's commit types and the engineering guide to
each in-scope change. Only adopt existing edits demonstrably required by the
upgrade or an approved decision. Preserve unrelated or uncertain hunks and
their staging. Never sweep the worktree into a migration commit.

- For an existing spec edit, check the approved capability, callers, interface
  rules, acceptance criteria and status using the caller's specification
  procedure. If consistent and complete, commit and push it per script before the
  step 7 recheck, then refresh its status. Preserve unresolved specs
  and handoffs. Ask only for a consequential missing requirement.
- For existing alignment edits, verify routine conventions against workspace
  rules and sources. For example, check job identifier logging across runner
  branches and syntax-check affected templates. Accept an existing historical
  deletion only when approved retirement covers it, no active consumer needs
  it and history preserves it. Group related verified hunks by purpose, commit
  and push separately from specs. Never infer retirement from absence alone.
- Leave substantive active workflow edits for alignment, including remaining
  hunks in partially committed templates. Preserve implementation and test
  changes for their owner. Do not run alignment or change data during planning.

Recheck both staged and unstaged diffs after each commit. Report every remaining
change with its owner and impact. Only hold branches that depend on unresolved
requirements or affected implementation/test work. Continue independent work.
