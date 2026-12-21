---
top_level_scope: <abstract/path/of/the/top-level/scope>
scope_role: <top-level | intermediate | leaf>
plan_contract: 4
---
# Analysis plan: <job name>

<Keep only the sections for the declared role. Remove these instructions
and any empty headings. Omit inapplicable entries. Mark missing requirements
OPEN: with an owner and any blocked step. Keep job IDs and reuse decisions
outside the PLAN.

- Top-level: Proposal, Workflow and data flow, Boundaries and Glossary.
- Intermediate: Workflow and data flow.
- Leaf: Workflow and data flow, Artifacts, Local Scripts when needed,
  and External dependencies including the tool environment.
- Any role: add Open questions only while questions remain. Use Execution
  notes only when at least one label applies.

Write the top-level Proposal for a scientist in prose, without paths, formats,
parameters or thresholds.>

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
and tool parameters belong in the leaf workflow. When the user asked to
keep an old analysis for reference, state here that the analysis keeps runs
and why, following [Analysis runs](plan-writing.md#analysis-runs).>

### Aim 1: <Aim title>
<approach paragraph>

### Aim 2: …

# Execution model

## Workflow and data flow
<Parents list immediate children once each in dependency order. Give each
child's purpose, input sources, named outputs, consumers and handoff readiness.
Link to child PLANs for details. Add a graph for complex branches or joins.
Leaves use one entry for their own execution, including validation criteria.
See the [worked example](plan-writing.md#worked-example-cortex-overlap).>

### `<scope/path>`
<Purpose. Name each input and its producer or external source.>

<Leaf only. List actions in execution order.>
- **<Action>**: <instructions, tools, local scripts, operational settings and cutoffs>.
- **<Next action>**: <instructions>.

<Name the outputs and their downstream scopes, if any. When downstream work
depends on completion, state what makes the output ready and how the consumer
locates that version. Keep run-specific settings in Bash configuration and
substitution lists. Local specs own reusable Python interfaces.>

## Artifacts
<Leaf only. Reference upstream contracts by name and link. Define each
output and each external input introduced here once. Give
its name, meaning (including record units and population where relevant),
location rule, and format contract. Record dataset-specific expectations
such as an approved element count here and describe the check in the workflow.
Link to the owning spec or tool documentation,
or define the format here when the PLAN owns it. For retained runs, use
`<resolved scope path>/<run>/…` and name the pinned run in the consuming
workflow entry. Presentation of results belongs to `/present-results`.>

## Execution notes

**Local Scripts**

<Leaf only. Provide one entry per small local program with its
`script/<script_name>.py` path, required capability, PLAN artifact contracts,
runtime constraints, and a link to the intended `spec/<script_name>.md`.
Record the current status (Draft, Ready, or Implemented) only in the
specification’s Status section. Supporting modules
may serve that public interface without separate Local Scripts entries. For
shared code, name its owning leaf, identified callers, and cross-scope
dependencies where applicable. Every scope-owned
Python operation inside the [local program boundary](local-script-boundaries.md) must
map to one entry; that section lists what is included and what is exempt.
The PLAN must not pre-decide CLI arguments or the test seam; the local-script
grill and spec own that interface. Record an unknown capability or artifact
contract as a blocking `OPEN:`.>

**External dependencies**

<Leaf only. Tools, packages, reference data, and other pipelines the plan relies on. For
planned work, name the required tool environment (the software environment
that provides the executable and its dependencies inside the analysis job).
Include any additional environment the leaf needs, such as the workspace
`.venv`. One sentence can suffice for a prospective leaf. For earlier work,
label the historical tool environment if known. If it is unknown and matters
for interpretation or reproduction, say so. Name a different environment
required for a rerun separately.>

**Boundaries**

<Top-level only. Adjacent work explicitly excluded, so the plan's edge is unambiguous.>

**Glossary**

<Top-level only. Define project terms, abbreviations, labels, and identifiers whose
meaning is not obvious from standard usage or the referenced tool documentation,
such as sample names, condition codes, derived metrics, and
analysis run labels. One term per numbered item, `1. **term**: definition`, so a term can be
referred to by its number. Append terms and keep existing numbers stable.
Keep field definitions in artifact contracts. Present the Glossary with the
Aims and handoffs at the mutual understanding gate.>

**Open questions**

- OPEN: <question> — <who owns the answer> — <step that must wait, if any>.
  <Track each question once in the PLAN that owns the decision.>
