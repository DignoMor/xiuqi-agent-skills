---
name: formulating-plan
description: >-
  Formulate or sharpen an analysis plan's scopes, contracts, data flow,
  dependencies, deliverables, boundaries, mutual understanding, and open
  questions. Use when defining what an analysis plan means or reasoning about
  its structure and completeness.
---

# Formulating Plan

An analysis plan is a self-contained execution model: it states the question,
the evidence available, the decisions already made, the ordered work, and the
contracts connecting that work. It separates known facts from unresolved
questions so another agent can execute it without reconstructing its context.

Use [PLAN_TEMPLATE.md](PLAN_TEMPLATE.md) as the canonical plan structure.
When the plan describes YuLab pipeline scopes, load `/scope-modeling` and apply
its domain semantics.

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

## Minimal design

Design the smallest workflow that satisfies the scientific and artifact
contracts. Each proposed check must enforce a stated requirement or address a
concrete failure that could produce an incorrect result. Reuse guarantees
supplied by existing tools. Add provenance artifacts, checksums, manifests,
compatibility layers, or repeated verification only when required by the
contract or justified by a specific use case. Keep optional hardening outside
the required workflow unless explicitly requested.

## Data flow

Describe each scope once, in dependency order. Name its purpose, inputs and
their producers, ordered actions, outputs, and downstream consumers where
they exist. Identify external sources directly. Add a graph if it clarifies
branches or joins. Reference artifact names consistently and keep format
contracts in **Artifacts**. Mark unresolved handoffs `OPEN:`.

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

## Local program boundary

Plan reusable scope-owned Python logic, logic executed by pipeline jobs, and
logic producing required deliverables as a CLI under the leaf's `script/`
directory, with its observable behavior tested under `test/`. This includes
probes, smoke checks, validation, checksums, provenance, transformations, staging,
and publication when they serve those roles. Shell workflows invoke documented
file entrypoints; inline forms such as `python -c`, Python heredocs, and Python
piped through stdin are not valid implementations of those pipeline programs.

Temporary read-only inspection used only to understand existing inputs or
diagnose a question, such as a one-time schema inspection, may run directly
without a Local Scripts entry, specification, or acceptance tests. The exemption
applies only while the command changes no pipeline artifacts or data, is not
part of job execution or reusable workflow logic, and produces no required
deliverable. If its role changes, apply the script-and-spec workflow before
integrating it into the pipeline.

Keep each local program's public interface focused. Allow small supporting
modules when they separate computation from the command-line interface or share
logic across identified callers. Specify and test observable behavior through
the public interface. Shared code has one explicit owning scope; record its
callers and any cross-scope dependency in the relevant plans. Choose an external
tool when the capability warrants an independently maintained package; file
count or session length alone does not determine that boundary. Introduce
abstractions for actual reuse, following the minimal-design rule above.

For every local program, record its `script/<script_name>.py` path, required
capability, PLAN artifact contracts, runtime constraints, and intended
`spec/<script_name>.md`. Write `None` only when the workflow needs no
scope-owned local program logic. The PLAN establishes why the script is needed;
the later local-script grill and spec own its interface. If the required
capability or artifact contract is unknown, record that PLAN gap as a blocking
`OPEN:` item.

Record run-specific choices in the workflow, following the "Python and Bash
responsibilities" section of `/xiuqi-engineering-guide`; local specifications
own the corresponding reusable interface.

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
