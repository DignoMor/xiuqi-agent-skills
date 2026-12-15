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

The durable origin of a top-level repository is the local bare repository
`.scope-repositories/<top_level_scope>.git` under the pipeline workspace root.
Push after each commit. A bare repository is not a backup; back up
`.scope-repositories/` independently.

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

Report the commit hashes and any push failure. Follow the local origin rule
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
