---
top_level_scope: <abstract/path/of/the/top-level/scope>
scope_role: <top-level | intermediate | leaf>
plan_contract: 3
---
# Analysis plan: <job name>

<The plan has two parts. **Proposal** is written for a human reader who knows
the science but not the pipeline: prose only, no scope paths, file formats,
tool parameters, or thresholds. **Execution model** is written for an agent
that must run the work without reconstructing context. Every section in both
parts is required; write `None` or `OPEN:` rather than omitting a section.
Specify required outputs, dependencies and validation criteria. Leave job
IDs and decisions to reuse or rerun jobs out of the PLAN.>

# Proposal

## Rationale
<The scientific or methodological question, what is already known, what
conclusion earlier work has reached, and why this analysis is worth doing
now. Prose paragraphs.>

## Aims
<Numbered, testable aims. State what each aim will establish.>

1. **<Aim title>**: <what the analysis will establish>.
2. …

## Approaches
<One short paragraph per aim, in aim order. Describe the strategy, the data it
draws on in scientific terms, and the consequential design choices with their
justification. Record only choices that are hard to reverse, surprising
without context, and involve a real tradeoff; operational settings, cutoffs,
and tool parameters belong in **Workflow and data flow**. When the user asked to
keep an old analysis for reference, state here that the analysis keeps runs
and why, following [Analysis runs](plan-writing.md#analysis-runs).>

### Aim 1: <Aim title>
<approach paragraph>

### Aim 2: …

# Execution model

## Workflow and data flow
<Give each scope one entry in dependency order. Add a graph when it clarifies
branches or joins. Use artifact names from Artifacts throughout. See the
[worked parent and leaf PLAN example](plan-writing.md#worked-example-cortex-overlap).>

### `<scope/path>`
<Purpose. Name each input and its producer or external source.>
- **<Action>**: <instructions, tools, local scripts, operational settings and cutoffs>.
- **<Next action>**: <instructions>.

<Name the outputs and their downstream scopes, if any. When downstream work
depends on completion, state what makes the output ready and how the consumer
locates that version. Keep run-specific settings in Bash configuration and
substitution lists. Local specs own reusable Python interfaces.>

## Artifacts
<List each external input, intermediate output, and final output once. Give
its name, meaning (including record units and population where relevant),
location rule, and format contract. Link to the owning spec or tool documentation,
or define the format here when the PLAN owns it. For retained runs, use
`<resolved scope path>/<run>/…` and name the pinned run in the consuming
workflow entry. Presentation of results belongs to `/present-results`.>

## Execution notes
<Use the labels below where applicable. Include Local Scripts and Glossary
even when their value is `None`.>

**Local Scripts**

<Write `None` when the workflow needs no scope-owned local program logic.
Otherwise, provide one entry per small local program with: its
`script/<script_name>.py` path, required capability, PLAN artifact contracts,
runtime constraints, and a link to the intended `spec/<script_name>.md`.
Record the current status (Draft, Ready, or Implemented) only in the
specification’s Status section. Supporting modules
may serve that public interface without separate Local Scripts entries. For
shared code, name its owning scope, identified callers, and cross-scope
dependencies where applicable. Every scope-owned
Python operation inside the [local program boundary](local-script-boundaries.md) must
map to one entry; that section lists what is included and what is exempt.
The PLAN must not pre-decide CLI arguments or the test seam; the local-script
grill and spec own that interface. Record an unknown capability or artifact
contract as a blocking `OPEN:`.>

**External dependencies**

<Tools, packages, reference data, and other pipelines the plan relies on. For
planned work, name the required tool environment (the software environment
that provides the executable and its dependencies inside the analysis job).
Include any additional environment the leaf needs, such as the workspace
`.venv`. One sentence can suffice for a prospective leaf. For earlier work,
label the historical tool environment if known. If it is unknown and matters
for interpretation or reproduction, say so. Name a different environment
required for a rerun separately.>

**Boundaries**

<Adjacent work explicitly excluded, so the plan's edge is unambiguous.>

**Glossary**

<Define scope-specific terms, abbreviations, labels, and identifiers whose
meaning is not obvious from standard usage or the referenced tool documentation,
such as sample names, condition codes, column names, derived metrics, and
analysis run labels. One term per numbered item, `1. **term**: definition`, so a term can be
referred to by its number; append new terms and keep existing numbers stable. Write `None`
when the plan uses no such terms. This section is presented at the mutual
understanding gate together with the Aims and the scope handoffs.>

**Open questions**

- OPEN: <question> — <who owns the answer> — <step that must wait, if any>.
  <If a child PLAN owns the question, link to the child PLAN that tracks it.>
