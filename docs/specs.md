# Specs

A **spec** is a version-controlled document that records what a human and an agent have agreed the work must do. The agent uses it to guide implementation and review, and the human can use the same document to check the result.

| Spec | Owns | Used to check |
| --- | --- | --- |
| **PLAN** (`PLAN.md` in each scope) | The analysis aims, scope boundaries, named inputs and outputs, dependencies, and local capabilities the workflow needs | Whether the workflow carries out the agreed analysis and preserves the handoffs between scopes |
| **Local script spec** (`spec/<script_name>.md` in the owning scope) | The API contract for one local script, including its entrypoint, arguments, observable behavior, errors, and acceptance criteria | Whether the implementation and its tests satisfy the agreed interface |

The PLAN's **Local Scripts** entry names the capability and points to the local script spec. The local script spec identifies the PLAN entry it fulfills. A change to the analysis belongs in the PLAN. A change to the script's public interface belongs in its local script spec.

Slide briefs are mutable presentation materials and currently fall outside the version-controlled specs.
