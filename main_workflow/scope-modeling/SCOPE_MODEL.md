# Scope Model

The two version-controlled specs for human–agent handoff are the **PLAN** for a scope and the **local script API contract** for each required local script.

## Recursive Scope

A **scope** is a `/`-separated path naming a logical job. The hierarchy is recursive — child
path segments are subscopes. Example: `8-Reporter/Alex_TRECC01_QUASARR_202609/1-preprocess`.

A scope has two paired components sharing that path string:

- **pipeline workspace** — the directory identical to the scope path inside
  the top-level scope's Git repository. It owns the PLAN, local script API contracts
  and implementations, workflow sources, and tests.
- **data** — the **abstract data path** identical to the scope path, resolved
  at runtime per the **workspace data rule**.

An **abstract data path** is a machine-independent path that the workspace
data rule resolves to a concrete path on the current machine. A **data setup
change** is any resolver operation that creates or removes such a mapping; it
needs explicit approval unless the invoking skill carries that authorization.
If no workspace data rule is installed, ask the user how abstract data paths
resolve; never invent machine paths.

### Scope roles

- A **top-level scope** is the root of one analysis project and the only scope
  holding a Git repository. Example: `8-Reporter/Alex_TRECC01_QUASARR_202609`.
  The folder above it (`8-Reporter`) is a category folder, not a scope.
- An **intermediate** scope groups child scopes without workflow sources.
- A **leaf** holds the runnable workflow sources for one step.
- The **working subscope** is the scope a task acts on. It may be the top-level
  scope or any scope below it. Edits stay within the working subscope, but every
  PLAN.md under the top-level scope is read for contract and dependency
  consistency.

Every PLAN.md declares its top-level scope and role in frontmatter, so an agent
resolves the repository by reading the plan rather than probing for `.git`.

A **leaf** is a scope that holds the runnable scripts for a step — typically
`lists/`, a template `.sh`, the **job generator**, and the **generated jobs**
it writes to the **generated-job folder**. The **workspace job rule** names
these per job runner (for Slurm, `gen_slurm.sh` and `slurm/*.slurm`; for
plain bash, `gen_bash.sh` and `bash/*.sh`). If no workspace job rule is
installed, the workspace runs Slurm. A directory that only groups child
scopes (no scripts) is an intermediate node, not a leaf.

A leaf may own small local programs under `script/`, their specifications under
`spec/`, and observable tests under `test/`. A local program
`script/<script_name>.py` is specified by `spec/<script_name>.md`. These support
directories belong to the leaf and do not define child scopes.

Workspace rule of thumb: a scope containing runnable workflow sources such as
a template, `lists/`, and a generated-job folder is a leaf. A scope containing only child
scopes is an intermediate node.

## Scope Contents

```text
<scope>/
├── PLAN.md
├── spec/                 # optional local script API contracts
├── script/               # optional local implementations
├── test/                 # optional observable tests
├── template.sh           # leaf job template when applicable
├── lists/                # per-job substitutions
├── gen_<runner>.sh       # job generator (gen_slurm.sh or gen_bash.sh)
├── <runner>/             # generated-job folder (slurm/ or bash/); never hand-edited
├── .scratch/             # ignored, disposable working state
│   └── handoffs/         # temporary local-script grill launch notes
├── .git/                 # top-level scope only
└── <child-scope>/        # plain subdirectory
```

Intermediate scopes usually contain `PLAN.md` and child scopes without leaf
workflow files. Only create `spec/`, `script/`, and `test/` when the scope owns
local program logic.

## Analysis Runs

By default a scope has one live output, the resolved data path of the scope,
and rerunning overwrites it. An **analysis run** is one dated execution of a
scope whose results are kept for reference. Use it only when the user indicates
that an old analysis should be kept; the top-level **Approaches** explains why and
each selected leaf records the opt-in in **Artifacts** following the "Analysis runs" section of `/xiuqi-engineering-guide`.

A run has one identifier, `<run>`, shared by its two sides:

- **data side** — `<resolved scope path>/<run>/` holds every output of that
  execution, including the completion marker, in the layout the live output
  would otherwise have had directly under the resolved scope path.
- **code side** — `<scope>/.archive/<run>/` in the pipeline workspace holds the
  template `.sh`, `lists/`, the job generator, and the generated-job folder
  exactly as they ran, plus a `COMMIT` file naming the top-level repository
  commit that produced them. Git history remains the authoritative record of
  committed sources; the archive exists because generated jobs are not
  committed.

The identifier is `YYYYMMDD`, with an optional `_<label>` suffix when more than
one run shares a date or a run needs a name. Every label is defined in the
top-level PLAN **Glossary**.

A run folder is not a subscope. Exclude `<run>` segments from the recursive
scope tree and from scope-path resolution, like sidecars. A consumer of a
run-keeping scope pins the run it reads in its Bash substitution lists and
resolves the producer scope's abstract data path plus `/<run>` at runtime; the
workspace data rule resolves scope paths, not run folders. Audits and
alignment resolve a run-keeping scope's outputs into the run folder its PLAN
and lists declare.

## Durable Contract Set

The scope's durable execution model is `PLAN.md` plus its referenced
`spec/*.md` files. Tickets, prototypes, and agent notes under `.scratch/` are
disposable and cannot be the sole source of a requirement or decision.

### Analysis Plan

Every active scope carries a `PLAN.md`. It begins with YAML frontmatter:

```yaml
---
top_level_scope: 8-Reporter/Alex_TRECC01_QUASARR_202609
scope_role: leaf
plan_contract: 4
---
```

`top_level_scope` is the full abstract path of the owning top-level scope; a
top-level PLAN names itself. `scope_role` is `top-level`, `intermediate`, or
`leaf`; `plan_contract` names the template layout. For contract 4:

- Only the top-level PLAN owns the Proposal (Rationale, Aims, Approaches),
  Boundaries and project Glossary.
- Every PLAN has an Execution model with Workflow and data flow. Parents
  describe only immediate children and their handoffs. Leaves describe
  their own execution and validation.
- Only leaves own Artifacts, Local Scripts and External dependencies.
  Producers define outputs and one introducing leaf defines each external
  input. Consumers reference the owning contracts. Each local capability
  names its runtime constraints and intended spec, which owns interface and status.
- Keep Open questions at the deciding scope while unresolved. Omit empty
  sections. Follow the plan writing reference in `/xiuqi-engineering-guide`
  for migration and the full template.

Every **leaf** PLAN.md documents under **External dependencies** the
**tool environment** that runs the leaf's jobs — the environment name as wired in
the job generator or activated in the template.
When the leaf also uses the workspace `.venv` or a second tool environment, name those too.
Each named environment must appear in the workspace environment rule, which
owns its manager; a name it does not list is unresolved.

### Local Script API contracts

Local programs have focused public interfaces and may use small supporting
modules. One `spec/<script_name>.md`
defines the interface of `script/<script_name>.py`: the PLAN contract it
satisfies, entrypoint, arguments, inputs, outputs, observable behavior,
invariants, errors, side effects, runtime dependencies, acceptance criteria,
and test seam. Private helpers are covered by the public interface's
spec. The
Local program boundary reference in `/xiuqi-engineering-guide`
owns the rules for supporting modules, shared-code ownership, and choosing an
external tool.

Every local script API contract begins with `## Status` and uses `Draft`, `Ready`, or
`Implemented`. `Ready` means its interface and seam are confirmed and the spec
is committed. `Implemented` means its acceptance tests pass, review is complete,
and the status plus a dated `## Change Log` entry are committed with the tests
and implementation.

Tests under `test/` exercise the specified interface. Shell workflows call its
documented file entrypoint. The durable trace is:

```text
PLAN (Local Scripts entry) -> local script API contract -> tests -> implementation
```

A missing or contradictory required spec is a structural inconsistency. Resolve
the owning durable document rather than inferring requirements from current
implementation or `.scratch/` state.

### Local Handoffs

`/am-i-crazy` may write `.scratch/handoffs/<script_name>.md` beside the
owning PLAN when a required local spec is missing, committed `Draft`, or
committed and contradictory to the PLAN. Its reconciliation rules preserve
uncommitted spec work and existing handoffs unchanged. The ignored note starts
a clean-context interface decisions session using `references/interface-decisions.md`
in `/am-i-crazy` and points back to the PLAN contract and any existing spec.
In that same skill, follow `references/specification.md` for cleanup after a
specification commit and `references/plan-writing.md` for status-based
reconciliation, including preservation of uncommitted work.

## Top-level Git

The top-level scope holds the only Git repository; subscopes are plain
directories inside it. [GIT_GUIDE.md](GIT_GUIDE.md) owns how to find the
repository from PLAN frontmatter, how to set or switch the shared origin, the commit types
with their subjects and approval gates, and the migration route for scopes that
still carry nested repositories.

## Artifact lock

Each top-level scope Git repository tracks one `artifact_lock.json` at its
root. Subscopes share this lock. The workflow producing a deliverable looks
up its stable key before a revision and registers its locator after verifying
the output. Local worktree payloads must exist, be ignored and be untracked.

Each key has one opening location: a scope-repository-relative `path` or a
Google Drive `url`. The scope's ignored presentation folder is the
canonical home for local decks, briefs, plotting code, figures and provenance.
Workspace-only storage is complete for creation, revision and migration.
Only a user-requested data copy needs a separate allocation and a deck
`materials_path` (its abstract directory under the workspace data rule).
Preserve existing copy references without assuming they are current.
Source datasets are identified in figure provenance.

```json
{
  "presentation/deck": {
    "url": "https://docs.google.com/presentation/d/EXAMPLE_RESULTS_ID/edit"
  },
  "presentation/figures/survival.png": {
    "path": ".artifacts/presentation/figures/survival.png"
  }
}
```

Revisions reuse the existing locator. Registering one artifact preserves the
other keys. Verification status stays with the workflow's check records, and
figure provenance stays beside its plot script.

From the installed `scope-modeling` skill directory, run the
[registration helper](scripts/record_artifact.py):

```sh
python3 scripts/record_artifact.py SCOPE_ROOT KEY KIND VALUE [--materials-path ABSTRACT_DIRECTORY] [--relocate]
```

Choose `path` or `url` for `KIND`. For URLs, supply an HTTPS link to a
specific resource. The helper accepts Google Slides, Docs and Sheets links
containing `/d/<id>`, and Drive links using `/file/d/<id>`,
`/drive/folders/<id>` or `/open?id=<id>`. It checks the link structure
offline. The producing workflow verifies the artifact and access.

Reuse the registered path or URL on revision.
For standard Google Slides links with the same presentation ID, the helper
keeps the original link even when a different slide is selected. If the
locator conflicts, check the registered artifact before proceeding. Use
`--relocate` only for an intentional replacement or switch between path and
URL. This updates the registration without moving or deleting the payload.

Omitting `--materials-path` preserves
an existing materials directory on revision. The helper merges the entry
and commits the updated lock in the owning scope repository. Unrelated staged
changes stay staged. Repeating a registration already recorded in HEAD succeeds
without creating an empty commit.

## Sidecars

These are not active jobs. Exclude them from the recursive job tree:

| Name | Role |
|------|------|
| `.archive` | Old job copies, including the code side of analysis runs (`.archive/<run>/`) |
| `.artifacts` | One gitignored directory at the top-level scope, shared by all subscopes. Store audit HTML, audit notebooks, and presentation folders here. |
| `.scratch` | Ignored, reconstructable tickets, prototypes, and temporary state |

Note a sidecar once under its parent if it helps orientation; do not recurse
into it as part of the active tree unless the user explicitly scopes into it.

## Pipeline Scripts

The editable source of a generated workflow is its template `.sh`, `lists/`,
and job generator. Regenerate the generated-job folder from those sources;
edit no generated job.

For read-only execution audits, inspect in this order:

1. Generated jobs — expanded jobs (read only; do not edit).
2. Standalone work bash in the leaf (e.g. `prep_lib.sh`, `call_activity.sh`)
   when no generated jobs exist.

Use the generator and lists to explain substitutions, not as execution-status
evidence.

## Finish status

Load `/pipeline-finish` to interpret completion
markers, file-time fallback evidence, and run verdicts. It owns these rules.

## Outputs

Start with every required PLAN/spec deliverable, including QC and human-facing
products. Resolve their concrete paths from the script body and its template.
Report missing contracts; distinguish inferred outputs from declared ones:

- Explicit paths: `--output-path`, `OPATH`, `*_OUTPUT*`, `outFileNamePrefix`,
  redirects (`>`), and `mkdir -p` targets that later receive writes.
- Abstract data paths: resolve per the workspace data rule; never invent
  machine paths. For a scope that keeps
  analysis runs, append the `<run>` declared in its PLAN and lists.
- After header substitution, use the concrete paths from the generated job
  when available; otherwise instantiate `#headerN#` from the matching `lists/`
  line for that job.

Apply `/pipeline-finish`'s deliverable checks to every required output.

## Dependencies

Identify **dependency** inputs from the same script — upstream data the job
reads but does not write:

- Path vars that are not the job's own output root: `INPATH`, `RAWPATH`,
  `PREPATH`, `PRETRANPATH`, `POSTPATH`, and similar reads of other steps'
  resolved abstract data paths.
- CLI inputs: `--input-*`, `--*-records`, `--*-annotation`, `--*-reference`,
  and other read-only path flags.
- Globs and concrete files under those roots that the script expands or names.

Map each dependency path back to its producing job when the abstract path
lands in another leaf under the pipeline tree (a **dependency job**). Resolve
abstract data paths per the workspace data rule.

Use `/pipeline-finish` for dependency freshness and green verdicts, including
its green-with-warning fallback when a marker is absent. Structural alignment
also requires agreement among PLANs, local script API contracts, tests, implementations, and
workflow sources across the top-level scope.
