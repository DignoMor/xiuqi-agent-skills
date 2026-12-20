---
name: xiuqi-engineering-guide
description: >-
  Formulate analysis plans and define their scope, data flow, and artifact
  contracts. Use also when deciding whether an analysis needs a local
  script or when specifying, implementing, testing, or reviewing one.
  Use for creating, updating, or reviewing offline HTML artifacts.
metadata:
  xiuqi-requires-analysis-scopes: "scope-modeling"
---

# Xiuqi Engineering Guide

- For HTML reports, review tools, and presentations, apply [HTML artifacts](references/html-artifacts.md).
- For analysis plans, use [Plan writing](references/plan-writing.md) and its [canonical template](references/PLAN_TEMPLATE.md). For analysis scopes, load `/scope-modeling` for scope semantics.
- When deciding whether a local script is needed or which values belong in Bash, use [Local program boundary](references/local-script-boundaries.md).
- When specifying a CLI or testing its observable behavior, use [Interface design](references/interface-design.md).
- When implementing or reviewing a script, apply [Interface design](references/interface-design.md) and [Coding guidelines](references/coding-guidelines.md).

## Minimal design

Design the smallest workflow that satisfies the scientific and artifact
contracts. Each proposed check must enforce a stated requirement or address a
concrete failure that could produce an incorrect result. Reuse guarantees
supplied by existing tools. Add provenance artifacts, checksums, manifests,
compatibility layers, or repeated verification only when required by the
contract or justified by a specific use case. Keep optional hardening outside
the required workflow unless explicitly requested.
