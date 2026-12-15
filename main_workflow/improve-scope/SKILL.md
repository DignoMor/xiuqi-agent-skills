---
name: improve-scope
description: Diagnose a pipeline scope, migrate legacy Git and outdated plans, propose simpler data flow, or review stale outputs for cleanup.
metadata:
  xiuqi-requires-diagnosis: "scope-modeling xiuqi-engineering-guide"
  xiuqi-requires-migration: "scope-modeling xiuqi-engineering-guide am-i-crazy"
  xiuqi-requires-data-flow: "scope-modeling xiuqi-engineering-guide"
---

# Improve Scope

Use the named scope or one already settled in conversation. Ask only if the
target is ambiguous. Accept mode names or clear requests in ordinary language.

## Review handoffs during diagnosis and simplification

Use only active PLANs and specifications to compare producer outputs with
consumer input requirements. Flag any disagreement among these documents.
When they agree, treat the handoff as consistent even if
the workflow still reads an old input. Leave implementation gaps and
verification of alignment results to `/align-to-plan`. Never list pending
alignment work as a prerequisite for alignment.

## Diagnose by default

For `/improve-scope <scope>` without a requested action, inspect the scope
read-only. Compare active plans, scope boundaries and repository layout with
`/scope-modeling` and the plan template in `/xiuqi-engineering-guide`.
Check for missing fields, legacy layouts, nested repositories, redundant
handoffs and potentially stale outputs. Report evidence, uncertainties and
the applicable commands in order. Stop here, even if another guide routes
a finding to migration. Do not write reports, change Git or delete anything.

## Run requested modes

Run only requested modes, in this order when combined. Preserve the earlier
meaning of “both reviews” as simplify and cleanup.

1. `/improve-scope migrate <scope>` — [Migrate](references/migration.md)
   legacy repositories and plans. Apply its overrides only during migration.
2. `/improve-scope simplify <scope>` — [Review data flow](references/dataflow.md)
   and hand the chosen proposal to `/am-i-crazy`. Leave the scope and Git
   untouched apart from the review's own option files.
3. `/improve-scope cleanup <scope>` — [Review stale items in batches](references/cleanup.md).
   Reuse confirmed deliverables and dependencies from simplification. Delete
   only entries the user explicitly approves for removal by batch or exception.

If a review encounters a migration prerequisite, report it and recommend
the migration command. Do not expand a review into an unrequested migration.
