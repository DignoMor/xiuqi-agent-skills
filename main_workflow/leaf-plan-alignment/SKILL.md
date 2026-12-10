---
name: leaf-plan-alignment
description: >-
  Automatically align one pipeline leaf's workflow sources and data setup to
  its PLAN and implemented specs, including delegated alignment-error repairs.
---

# Leaf Plan Alignment

Own source alignment for one confirmed leaf. The coordinator owns recursive
preflight, dependency scheduling, job generation, commits, and submission.
Load `/scope-modeling` for ownership and `/xp-pipeline-tools` for workflow
tooling and portable data paths. If either is unavailable, report the missing
skill and the affected leaf checks to the coordinator. Use the workspace job
rule for the job generator and generated-job folder.

## Inputs

Require the leaf path, PLAN and implemented specs, passing preflight evidence,
upstream artifact contracts, and authorized edits. Preflight evidence includes
acceptance commands and results, relevant source paths and revisions, worktree
state, and the runtime environment and dependency versions. Verify that the
relevant files, including worktree contents, and environment still match; a
matching commit alone is insufficient. Report missing inputs or contradictions
to the coordinator; keep PLANs, local script API contracts, implementations, and tests read-only.

Execute routine source alignment and repairs automatically within the confirmed
scope. Settle implementation details from the PLAN and local script API contract without
asking for per-edit confirmation. Refer operations needing additional authority
to the coordinator.

Apply the "Minimal design" section of `/xiuqi-engineering-guide` during
alignment and repairs.
New durable artifacts or stronger guarantees require a contract decision;
return those proposals to the coordinator instead of treating them as routine
source edits. Required acceptance, wiring, and completion-marker checks remain
in force.

## Align the leaf

1. Compare workflow sources and data setup with the PLAN, documented script
   interfaces, and upstream contracts. Inspect the data setup per the
   workspace data rule; check resolved paths exist separately.
   Distinguish future outputs of scheduled producers from missing external inputs.

2. Apply authorized changes to template `.sh`, standalone Bash, `lists/`, and
   the job generator. When the leaf is wired for a job runner other than the
   job rule's, replace its job generator with the rule's, carry over the PLAN
   resources and environment the rule's runner supports, and remove the old
   generator. Use documented file entrypoints for local scripts; resolve
   abstract data paths in Bash at runtime and pass resolved paths to Python.
   Follow the "Python and Bash responsibilities" section of `/xiuqi-engineering-guide`.
   Set dataset selections, thresholds, model selections, and other run-specific
   values in templates or substitution lists and pass them through documented
   arguments. Report any missing required parameter as a specification or
   implementation gap for the coordinator; those inputs remain read-only.
   Inspect current help for the `buddingScripts` subcommand the job rule names
   when constructing the generator; match resources and environments to the PLAN
   and keep substitution lists equal in length. Install the completion trap from
   `/pipeline-finish` in workflow sources.

3. Report data setup changes with exact abstract data paths. Perform the
   data setup changes covered by the coordinator's inherited authorization
   without asking; return any change outside it to the coordinator as a
   blocker. Archive obsolete workflow material only within authorized edits,
   preserving delivered local code and unrelated work. Leave generated jobs
   for the coordinator to regenerate.

4. Check shell syntax, substitutions, entrypoint arguments, and declared input/
   output wiring. Run existing tests relevant to changed wiring in their
   documented environments. Reuse passing implementation acceptance results
   from preflight when their evidence is complete and the relevant files and
   runtime environment remain unchanged. Rerun affected acceptance tests when
   changes invalidate that evidence or wiring changes affect behavior covered
   by those tests; run required tests whose prior evidence is incomplete.
   Report unavailable required checks as blockers. Fix alignment errors in
   workflow sources and rerun failed checks. Keep local programs and their
   contracts read-only; report a demonstrated defect in those inputs as an
   upstream blocker.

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
Leave generation, commits, and submission to the coordinator.
