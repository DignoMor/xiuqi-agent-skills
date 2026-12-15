# Git Guide

One Git repository per **top-level scope**. Every subscope beneath it, whether
intermediate or leaf, is a plain directory inside that repository. There are no
nested repositories, submodules, or gitlinks.

## Find the repository

Read the `top_level_scope` field in the nearest `PLAN.md` frontmatter (see
[SCOPE_MODEL.md](SCOPE_MODEL.md#analysis-plan)). Its value is the abstract scope
path whose workspace directory holds `.git`. Run every Git command from that
directory; subscope paths appear as relative paths in the diff.

A nested `.git` entry or a `.gitmodules` file below a top-level scope means the
scope has not been migrated. Stop, report the path, and route to
`/improve-scope migrate`. Do not create repositories, submodules, or gitlinks.

## Origin

All subscopes share the top-level repository's `origin`. Honor the configured
destination and push the current branch to it after each commit. If a push
fails, report it and keep the local commit. Never silently fall back to
another destination.

For a new scope, default to the local bare repository at
`.scope-repositories/<top_level_scope>.git` under the pipeline workspace root.
When asked to set or switch origin, use the supplied destination. If unclear,
offer the workspace default, another local bare repository, or an existing
Git server repository (SSH or HTTPS). Ask only for the missing path or URL.
Back up local bare repositories independently.

1. Resolve the top-level scope first. Inspect `git remote -v` and the current
   branch. For an existing origin, check both `git remote get-url --all origin`
   and `git remote get-url --push --all origin`. If there are multiple URLs
   or a separate `remote.origin.pushurl`, resolve the intended fetch and push
   destinations with the user before changing them. Keep credentials out of
   URLs and reports.
2. For local storage, use an absolute path outside scope working trees.
   Verify existing targets with
   `git -C "$target" rev-parse --is-bare-repository` (must return `true`).
   Create a missing default or requested new local repository with
   `git init --bare "$target"`. Never reinitialize an existing destination.
   For either kind of target, check `git ls-remote "$target"` before editing
   configuration. An empty result with exit status zero is valid.
   On failure, leave the current configuration intact.
3. Use `git remote add origin "$target"` if absent or
   `git remote set-url origin "$target"` to switch. Skip an unchanged URL.
   Preserve other remotes and the previous repository. Verify both effective
   URLs and report the top-level scope and destination.
4. A configuration-only request ends here. Do not publish existing history
   just to test access. For an authorized first push, set `branch` to the
   current branch name. If it exists on the destination, run
   `git fetch origin "refs/heads/$branch"` and
   `git merge-base --is-ancestor FETCH_HEAD HEAD`. Stop and report any
   failure. Never force a push. Run `git push -u origin "$branch"` and
   verify the remote branch tip matches HEAD.

## Commit types

Each type is its own commit. A commit contains files of one type only and
preserves unrelated staged and unstaged changes.

| Type | Files | Subject | Gate | Owner |
| --- | --- | --- | --- | --- |
| PLAN | `PLAN.md` files | `feat(spec): <plan change>` | Aims, data-flow, and Glossary approval on the `/audit-scope` review page, after the plans are written and before the commit; no diff approval | `/am-i-crazy` |
| Local script API contract | `spec/*.md`, plus a minor PLAN correction as defined by the specification procedure | `feat(spec): specify <script_name>` or `feat(spec): update <script_name>` | None | `references/specification.md` in `/am-i-crazy` |
| Implementation | `script/`, `test/`, and the spec's `Implemented` status and Change Log entry | one-line imperative | None | `references/implementation.md` in `/align-to-plan` |
| Alignment | template `.sh`, `lists/`, job generator, standalone Bash, data setup records | one-line imperative | None | `/align-to-plan` |
| Migration | flattened subscope files, frontmatter, removed `.gitmodules` | `Migrate <top_level_scope> to a single repository` | Confirm each destructive step | `/improve-scope migrate` |

After PLAN approval, `/am-i-crazy` commits and reports the PLAN diff without
waiting for diff approval. `/align-to-plan` produces implementation and
alignment commits in one invocation without further approval. Serialize commit
phases of parallel workers, since they share the repository.

## When the user accepts results

Check status and inspect both staged and unstaged changes in the top-level
repository. Commit any remaining Git-managed changes from the accepted work
without a separate request. Keep existing commit schedules and approval gates.
If the work is already committed, report the existing hashes.

Review each proposed commit. Isolate the accepted edits in shared files and
preserve unrelated edits and their staging state. If you cannot safely separate
edits or a required gate is unmet, report what remains and why.

Report the commit hashes and any push failure. Follow the origin rule
above. Acceptance alone does not authorize other pushes, pull requests, or merges.

## Ignore rules

Every top-level repository carries this `.gitignore`, whatever the job runner.
Sidecars, generated jobs and their logs, Python caches, and temporary files
never enter a commit; the template `.sh`, `lists/`, and job generator that
regenerate them are tracked.

```gitignore
.scratch/
.archive/
.artifacts/
slurm/*.slurm
slurm/*.out
slurm/*.err
bash/*.sh
bash/*.out
bash/*.err
__pycache__/
*.py[cod]
.pytest_cache/
*.tmp
.*.tmp.*
```
