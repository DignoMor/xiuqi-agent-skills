---
name: migrate-scope-git
description: Migrate one top-level pipeline scope from nested per-scope Git repositories to a single repository.
disable-model-invocation: true
metadata:
  xp-requires: "scope-modeling xiuqi-engineering-guide"
---

# Migrate Scope Git

Flatten one top-level scope so that it alone holds `.git`, following
`GIT_GUIDE.md` in `/scope-modeling`. Subscope history is discarded;
subscope files and their uncommitted edits survive as plain content. Every
destructive step below waits for the user's confirmation, and the migration
ends with one migration commit.

## Steps

1. **Pin the top-level scope.** Accept the scope path named by the user and
   confirm its workspace directory holds `.git`. Identify the category folder
   above it (for example `8-Reporter` above
   `8-Reporter/Alex_TRECC01_QUASARR_202609`) and whether that folder is itself a
   repository.
   Done when: the top-level directory, its repository, and the category folder
   state are stated.

2. **Inventory nested Git state.** Under the top-level directory, excluding
   `.archive`, `.artifacts`, and `.scratch`, list every nested `.git` entry
   (directory or gitfile), every `.gitmodules` entry, each nested repository's
   `git status --short` and unpushed commits, and each matching bare repository
   under `.scope-repositories/`. List every `PLAN.md` in the tree.
   Done when: the inventory names each nested repository with its worktree
   state and bare origin, and each PLAN.md with its intended `scope_role`.

3. **Annotate every PLAN.md.** Prepend the frontmatter from
   `references/PLAN_TEMPLATE.md` in `/xiuqi-engineering-guide` to each PLAN.md
   lacking it: `top_level_scope` is the pinned path; `scope_role` is `top-level`
   for the pinned scope, `leaf` for a scope holding workflow sources, and
   `intermediate` otherwise, following the rule of thumb in
   `SCOPE_MODEL.md` in `/scope-modeling`. Do not add
   `plan_contract` or reorder sections here; `/am-i-crazy` migrates the
   body layout when it next writes the plan.
   Done when: every PLAN.md in the tree begins with both fields.

4. **Flatten, leaves first.** Show the inventory and ask once for confirmation
   to proceed. Then for each nested repository, deepest first, from the
   top-level directory:

   ```bash
   git rm --cached <subscope>                                  # drop the gitlink
   git config -f .gitmodules --remove-section submodule.<subscope>
   rm -rf <subscope>/.git .git/modules/<subscope>              # directory or gitfile target
   git add <subscope>
   ```

   Remove `.gitmodules` when it has no sections left. Replace the top-level
   `.gitignore` with the canonical list in
   the "Ignore rules" section of `GIT_GUIDE.md` in `/scope-modeling`, delete nested
   `.gitignore` files, and `git rm --cached` any tracked file the new rules
   ignore, such as generated jobs (`slurm/*.slurm`, `bash/*.sh`).
   Done when: `find <top-level> -name .git` returns only the top-level entry,
   `git submodule status` prints nothing, and `git ls-files` lists no ignored
   paths.

5. **Detach from the category folder.** When the category folder is a
   repository that tracks the top-level scope as a submodule, remove that
   gitlink and `.gitmodules` entry there. Remove the category folder's own
   `.git` and `PLAN.md` only after the user confirms that every sibling project
   is migrated or does not depend on it.
   Done when: the category folder no longer references the migrated scope, and
   its repository state matches the user's decision.

6. **Delete nested bare repositories.** After confirmation, delete each bare
   repository under `.scope-repositories/` that belonged to a flattened
   subscope. Keep `.scope-repositories/<top_level_scope>.git` and ensure the
   top-level repository's `origin` points at it.
   Done when: only the top-level bare repository remains for this scope.

7. **Commit and verify.** Commit everything staged as
   `Migrate <top_level_scope> to a single repository`, push to `origin`, and
   verify: `git status` is clean, no nested `.git` exists, every PLAN.md carries
   the frontmatter, and `git ls-files` lists the subscope files.
   Done when: the verification passes and the report lists the commit, removed
   repositories, and any step the user declined.
