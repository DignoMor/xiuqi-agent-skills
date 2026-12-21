# Plan writing

The PLAN tree is the execution model for a project. Each scope records its
own decisions and references the contracts it relies on.

Use [PLAN_TEMPLATE.md](PLAN_TEMPLATE.md) as the canonical plan structure.
When the plan describes analysis scopes, load `/scope-modeling` and apply
its domain semantics.

Define required outputs, dependencies and validation criteria so the same
PLAN supports both reuse and a clean rerun. Keep job IDs and decisions to
reuse or rerun previous attempts in execution records. A pinned analysis
run identifies a required input (see [Analysis runs](#analysis-runs)).
It does not prescribe which scheduler attempt to reuse.

## Contract 4 by role

| Role | Workflow and data flow | Other sections |
| --- | --- | --- |
| Top-level | Immediate children and handoffs | Proposal (Rationale, Aims, Approaches), project Boundaries and numbered Glossary |
| Intermediate | Immediate children and handoffs | None by default |
| Leaf | Its own ordered operations and validation | Artifacts, Local Scripts when needed, External dependencies including the job environment |

Use **Execution notes** for Local Scripts, External dependencies, Boundaries,
Glossary and Open questions as applicable. Track an open question once at
the deciding scope with its owner and any blocked step. Omit empty labels
and headings. Missing requirements still need an explicit `OPEN:`.

## Migration to contract 4

Write `plan_contract: 4` for new and revised plans. Read unchanged plans in
their existing layout. When revising a legacy PLAN, migrate its content and
any affected owners together. Preserve settled requirements, deliverables,
reviews and unresolved decisions. Verify the destination before removing a
source entry. If ownership conflicts or edits would exceed the authorized
scope, report the blocker and retain the original content and version.

| Earlier content (unversioned or contracts 1–3) | Contract 4 destination |
| --- | --- |
| Human Notes, Rationale, Aims, Input prose, Design choices, Approaches | Consolidate scientific content under the corresponding top-level Proposal aim. Preserve rationale and flag unsupported aims `OPEN:`. Move operational choices to leaf workflows. |
| Out of scope, Boundaries, Glossary | Top-level Execution notes. Merge equivalent terms, preserve existing project numbers, update references and flag conflicting definitions. Keep field definitions with their artifacts. |
| Scopes, Dependency graph, Data flow, Per scope workflow | Immediate child handoffs at each parent and executable actions at leaves |
| Input contracts, Artifacts, Deliverables | Owning leaf's Artifacts, with references from consumers |
| Local Scripts, External dependencies | Owning leaf's Execution notes. Identify one leaf per shared script and link callers. Preserve existing code paths during PLAN migration. |
| Open questions | Deciding scope's Execution notes, only while unresolved |

## Data flow

Each parent describes only its immediate children in dependency order. Name
their purposes, input sources, outputs, consumers and readiness conditions.
For a handoff between subtrees, name the two children at their common parent
and carry the input or output through the relevant child boundaries. Link to
child PLANs for details. Add a graph when it clarifies branches or joins.

Each leaf describes its own actions, tools, parameters, cutoffs and validation.
Name the inputs, producers, outputs, consumers and version selection rules.
The producing leaf defines each output contract once. Designate one introducing
leaf for each external input. Other leaves reference that definition, even
when they read the external source directly. Mark unresolved handoffs `OPEN:`.

### Worked example: cortex overlap

These excerpts show how three PLANs describe one handoff in an illustrative
cortex overlap analysis.

#### Parent PLAN

The [staging leaf](#staging-leaf) prepares four interval sets: peaks,
promoters, enhancers, and accessible regions. After staging verifies all four
sets and completes successfully, the [counting leaf](#counting-leaf) uses
them to deliver the cortex peak overlap summary.

#### Staging leaf

Publish one BED file per interval set in the staging scope's resolved data
directory. Counting reads the files from that directory.

| Interval set | Source | Published file |
| --- | --- | --- |
| peaks | Peak calls for the cortex samples | `peaks.bed` |
| promoters | Promoter intervals from the project gene annotation | `promoters.bed` |
| enhancers | Cortex enhancer intervals from the project enhancer catalog | `enhancers.bed` |
| accessible regions | Accessible intervals from the cortex accessibility atlas | `accessible.bed` |

Staging succeeds once all four files are present, use the project's reference
assembly, and contain valid BED intervals.

#### Counting leaf

Read peaks, promoters, enhancers, and accessible regions as defined by the
[staging leaf](#staging-leaf). For each of the three annotation sets, the
cortex peak overlap summary reports the percentage of staged peaks whose
midpoint falls in at least one interval in that set. The overlap report
specification (here, `counting/specs/overlap-report.md`) owns the exact
columns and their display conventions.

For example, changing how the report displays an undefined percentage from a
blank cell to a dash requires one edit in the report specification. Adding a
fifth staged input changes the handoff, so the parent and both leaves need
to describe it.

## Mutual understanding

Present the top-level numbered Aims and Glossary once alongside the reviewed
scopes’ inputs, outputs and handoffs. A disagreement, an unresolved aim or
handoff, or a missing glossary term blocks agreement until resolved or
explicitly accepted as open. During plan writing, `/am-i-crazy` asks once
for agreement on anything a confirmed handoff does not already cover, then
commits the PLAN diff without a further gate.

## Analysis runs

By default a scope has one live output: the resolved data path of the scope
itself. Rerunning overwrites it, and Git history is the only record of earlier
code. An **analysis run** is used only when the user indicates that an old
analysis should be kept for reference. `/scope-modeling` owns what an analysis
run is and where its folders live; this skill owns how the PLAN records it.

When the user requests retained runs:

- Explain why under the relevant top-level **Approaches** aim.
- Record the opt-in for each selected leaf in its **Artifacts** location rule
  `<resolved scope path>/<run>/…`. Apply a project request to the named leaves.
- Make every consumer of a run-keeping producer name the run it reads as a
  pinned run identifier in its Bash substitution lists, resolved alongside the
  abstract path at runtime. A consumer that reads an unnamed "latest" run has
  an `OPEN:` contract.
- Define any run label in the top-level **Glossary**.

Scopes that do not opt in keep the default single live output; do not add run
folders, symlinks, or run manifests to them.

For scope-owned code, apply the [local program boundary](local-script-boundaries.md).

## Formulation

1. At the top level, write the scientific rationale, numbered testable aims
   and one approach per aim. Justify consequential choices. Define the project
   boundary and append new glossary terms without renumbering existing ones.
2. Apply [Data flow](#data-flow) at every level. Verify handoffs against the
   owning leaf contracts, including [retained runs](#analysis-runs).
3. At each leaf, document artifact meanings, locations and formats. Check
   the tool environment and map every in-scope Python operation to a Local
   Scripts entry with capability, artifact references, runtime constraints
   and intended spec.
4. Check applicable sections against evidence and mark unknowns `OPEN:`.

Formulation does not itself authorize editing files. When `/am-i-crazy`
invokes this skill, return the formulated content to that workflow for writing.
