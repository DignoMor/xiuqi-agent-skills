---
name: leaf-plan-alignment
description: >-
  Automatically align one pipeline leaf's workflow sources and data setup to
  its PLAN and implemented specs, including delegated alignment-error repairs.
metadata:
  xiuqi-requires: "scope-modeling xp-pipeline-tools xiuqi-engineering-guide pipeline-finish"
---

# Leaf Plan Alignment

## Responsibilities

These rules apply to initial alignment and every repair call.

- **Leaf worker.** Align one confirmed leaf. Resolve routine details from
  the PLAN and local script API contracts without per-edit confirmation.
- **Allowed changes.** Within the coordinator's authorization, edit template
  `.sh` files, standalone Bash, `lists/` and the job generator, apply data
  setup changes and archive obsolete workflow material. Preserve delivered
  local code and unrelated work.
- **Read-only inputs.** Keep PLANs, local script API contracts, implementations,
  tests and upstream artifact contracts unchanged.
- **Coordinator.** Leave recursive preflight, dependency scheduling, job
  generation and regeneration, commits and submission to the coordinator.
- **Escalation.** Return missing or contradictory inputs, demonstrated
  defects in read-only inputs, unavailable required checks and operations
  outside your authority to the coordinator as blockers. Flag missing
  required parameters as specification or implementation gaps. Refer new
  durable artifacts or stronger guarantees to the coordinator for a
  contract decision.

## Inputs

Load `/scope-modeling` for ownership and `/xp-pipeline-tools` for workflow
tooling and portable data paths. If either is unavailable, report the missing
skill and the affected leaf checks to the coordinator. Use the workspace job
rule for the job generator and generated-job folder.

Require the leaf path, PLAN and implemented specs, passing preflight evidence,
upstream artifact contracts, and authorized edits. Preflight evidence includes
acceptance commands and results, relevant source paths and revisions, worktree
state, and the runtime environment and dependency versions. Verify that the
relevant files, including worktree contents, and environment still match; a
matching commit alone is insufficient.

Apply the "Minimal design" section of `/xiuqi-engineering-guide` during
alignment and repairs. Keep all required acceptance, wiring and
completion-marker checks.

## Align the leaf

1. Resolve referenced input contracts from their owning leaves and terms from
   the project Glossary. Compare workflow sources and data setup with the PLAN, documented script
   interfaces, and upstream contracts. Inspect the data setup per the
   workspace data rule; check resolved paths exist separately.
   Distinguish future outputs of scheduled producers from missing external inputs.

2. Align workflow sources. If the leaf uses a different runner from the
   workspace job rule, switch to the required generator, carry over the PLAN
   resources and environment the rule's runner supports, and remove the old
   generator. Use documented file entrypoints for local scripts; resolve
   abstract data paths in Bash at runtime and pass resolved paths to Python.
   Follow the "Python and Bash responsibilities" section of `/xiuqi-engineering-guide`.
   Set dataset selections, thresholds, model selections, and other run-specific
   values in templates or substitution lists and pass them through documented
   arguments.
   Inspect current help for the `buddingScripts` subcommand the job rule names
   when constructing the generator; match resources and environments to the PLAN
   and keep substitution lists equal in length. Install the completion trap from
   `/pipeline-finish` in workflow sources.

3. Report data setup changes with exact abstract data paths. Perform
   authorized changes automatically and archive obsolete workflow material
   within the approved edits.

4. Check shell syntax, substitutions, entrypoint arguments, and declared input/
   output wiring. Run existing tests relevant to changed wiring in their
   documented environments. Reuse passing implementation acceptance results
   from preflight when their evidence is complete and the relevant files and
   runtime environment remain unchanged. Rerun affected acceptance tests when
   changes invalidate that evidence or wiring changes affect behavior covered
   by those tests; run required tests whose prior evidence is incomplete.
   Fix alignment errors in workflow sources and rerun failed checks.

## Repair calls

When recalled after an alignment, generation, or expanded-job validation failure,
inspect the supplied command and error evidence against the current leaf state.
Repair the owning workflow sources, rerun relevant checks, and return the repair
and results so the coordinator can regenerate. Preserve previous valid work.
If no in-scope repair is possible, return the concrete blocker and attempted
fixes so the coordinator can stop the retry loop with evidence.

## Return to the coordinator

Report the leaf path, changed source files, validation commands/results
(distinguishing reused preflight results from checks run by this worker),
producer/consumer artifact mapping, data setup state and pending changes, and
blockers. Source alignment is complete when sources match contracts and checks
pass. State pending data setup changes explicitly for resolution before submission.
