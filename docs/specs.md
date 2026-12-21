# Specs

A **spec** is a version-controlled document that records what a human and an agent have agreed the work must do. The agent uses it to guide implementation and review, and the human can use the same document to check the result.

| Spec | Owns | Used to check |
| --- | --- | --- |
| **PLAN** (`PLAN.md` in each scope) | The analysis aims, scope boundaries, named inputs and outputs, dependencies, and local capabilities the workflow needs | Whether the workflow carries out the agreed analysis and preserves the handoffs between scopes |
| **Local script API contract** (`spec/<script_name>.md` in the owning scope) | One script’s entrypoint, arguments, observable behavior, errors, and acceptance criteria | Whether the implementation and its tests satisfy the agreed interface |

Under [PLAN contract 4](../main_workflow/xiuqi-engineering-guide/references/plan-writing.md#contract-4-by-role),
the top level owns the research proposal, boundaries and glossary. Parents
describe immediate child handoffs. Leaves specify execution, artifacts, scripts
and dependencies. Each scope tracks its own unresolved questions.

The owning leaf's **Local Scripts** entry names the capability and points to the local script API contract. The local script API contract identifies the PLAN entry it fulfills. A change to the analysis belongs in the PLAN. A change to the script's public interface belongs in its local script API contract.

For example, a leaf PLAN may require a selection of 37 elements. The workflow
checks that count. The summarizer’s contract promises one row per supplied
element, and its tests verify that rule on synthetic selections. Changing the
approved selection leaves the script, contract and tests unchanged.

Slide briefs are mutable presentation materials and currently fall outside the version-controlled specs.
