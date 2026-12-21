# Plan writing

The PLAN is the scope-level spec. As a self-contained execution model, it states the question,
the evidence available, the decisions already made, the ordered work, and the
contracts connecting that work. It separates known facts from unresolved
questions so another agent can execute it without reconstructing its context.

Use [PLAN_TEMPLATE.md](PLAN_TEMPLATE.md) as the canonical plan structure.
When the plan describes analysis scopes, load `/scope-modeling` and apply
its domain semantics.

Define required outputs, dependencies and validation criteria so the same
PLAN supports both reuse and a clean rerun. Keep job IDs and decisions to
reuse or rerun previous attempts in execution records. A pinned analysis
run identifies a required input (see [Analysis runs](#analysis-runs)).
It does not prescribe which scheduler attempt to reuse.

## Two readers

A PLAN has two parts with different readers.

- **Proposal** (`Rationale`, `Aims`, `Approaches`) is for a human who knows
  the science but not the pipeline. Write prose. Do not cite scope paths, file
  formats, tool parameters, thresholds, or script names; refer to data and
  products in scientific terms. `Approaches` has one subsection per aim, in
  aim order, and holds the consequential design choices and their
  justification.
- **Execution model** has three sections. **Workflow and data flow** describes
  the scopes and their handoffs. **Artifacts** defines what the workflow reads
  and writes. **Execution notes** records the supporting details. Presentation
  of results belongs to `/present-results`.

## Migration to contract 3

Write `plan_contract: 3` for new and revised plans. Migrate a plan when it
is next written. Preserve settled requirements, including explicitly requested
outputs, during migration.

| Earlier content (contract 1 or 2) | Contract 3 location |
| --- | --- |
| Human Notes or Rationale | Proposal / Rationale |
| Aims, Input prose, Design choices, Approaches | Proposal / Aims and Approaches. Retain the scientific questions and rationale for the approach. Mark an unsupported aim `OPEN:`. |
| Scopes, Dependency graph, Data flow, Per scope workflow | Workflow and data flow, one ordered entry per scope |
| Input contracts, Artifacts, Deliverables (all categories) | Artifacts, one entry per item the workflow consumes or produces |
| Local Scripts, External dependencies, Out of scope or Boundaries, Glossary, Open questions | Execution notes, under the corresponding label |

## Data flow

Describe each scope once, in dependency order. Name its purpose, inputs and
their producers, ordered actions, outputs, and downstream consumers where
they exist. Identify external sources directly. Add a graph if it clarifies
branches or joins. Reference artifact names consistently and keep format
contracts in **Artifacts**. Mark unresolved handoffs `OPEN:`.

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

Present the numbered Aims, each scope's inputs and outputs with their handoffs,
and the numbered Glossary (or `None`). A disagreement, an unresolved aim or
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

When a scope opts in:

- State the opt-in in **Approaches**, under the aim the scope serves: that it
  keeps analysis runs, and why the earlier analysis must remain available. A per-project
  request applies the opt-in to every leaf the user names, each recorded in its
  own PLAN.
- Write the location rule in **Artifacts** as
  `<resolved scope path>/<run>/…`, where `<run>` is the run identifier defined
  in `/scope-modeling`.
- Make every consumer of a run-keeping producer name the run it reads as a
  pinned run identifier in its Bash substitution lists, resolved alongside the
  abstract path at runtime. A consumer that reads an unnamed "latest" run has
  an `OPEN:` contract.
- Define any run label in the **Glossary**.

Scopes that do not opt in keep the default single live output; do not add run
folders, symlinks, or run manifests to them.

For scope-owned code, apply the [local program boundary](local-script-boundaries.md).

## Formulation

1. **Write the Proposal.** State the rationale, numbered testable aims, and
   one approach per aim with the consequential choices and their justification.
2. **Describe the workflow.** Follow [Data flow](#data-flow). Account for
   every scope and every handoff. When downstream work depends on completion,
   describe readiness and how the consumer selects the completed output.
3. **Define the artifacts.** Describe each input and output once with its
   meaning, location rule, and authoritative format contract. Link to the
   owning spec or tool documentation, or define the format when the PLAN owns it.

4. **Make execution unambiguous.** Record the per-scope workflow, tools,
   external dependencies including each leaf's tool environment, required
   local capabilities and spec paths, boundaries, glossary terms, and open questions.
   Identify who owns each question and which step must wait, if any. Link to
   the owning child PLAN when applicable. The
   **Glossary** defines non-obvious scope-specific terms, labels, and
   identifiers, including any analysis run label, as a numbered list the user
   can refer to by number, or states `None`; it is
   presented at the mutual understanding gate. When the user asked to keep an
   old analysis for reference, record the analysis run as described under
   [Analysis runs](#analysis-runs).
   Done when: every applicable template section is non-empty; **Local Scripts**
   is either `None` or names every required local script, capability, artifact
   contract, runtime constraint, and intended spec; every Python operation
   within the local program boundary maps to one of those entries; known facts are evidence-backed;
   and unknowns are visibly marked rather than invented.

Formulation does not itself authorize editing files. When `/am-i-crazy`
invokes this skill, return the formulated content to that workflow for writing.
