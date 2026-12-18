# Workflows

`/ask-xiuqi` routes a situation to one of the entry points below. This page
lists them all in one place. For the two version-controlled handoff documents, see [Specs](specs.md).

## Entry points

| Situation | Entry point | Result |
| --- | --- | --- |
| Stress-test a new analysis or changes to existing plans, write plans, and specify local scripts | `/am-i-crazy` | HTML scope audit, committed PLANs and local script API contracts |
| View existing PLANs and job status together | `/audit-scope <scope-or-PLAN> --output <html-path>` | Standalone HTML review at the supplied path |
| Diagnose a scope | `/improve-scope <scope>` | Read-only findings and recommended modes |
| Upgrade a legacy scope | `/improve-scope migrate <scope>` | Repair Git, modernize plans with `/am-i-crazy` and reconcile pending edits |
| Simplify a scope's data flow and handoff contracts | `/improve-scope simplify <scope>` | HTML option deck, then a handoff for `/am-i-crazy` on the chosen option |
| Clean up outdated data and stale outputs | `/improve-scope cleanup <scope>` | Keep list and batch decisions for related items |
| Implement or repair one committed local script API contract | `/align-to-plan <spec-path>` | Reviewed implementation and updated spec committed together |
| Implement ready local script API contracts, integrate, and submit work | `/align-to-plan <scope>` | Delegated implementation and integration commits, submitted job IDs, a ten-minute job check, and detached audit handoff |
| Check a run whenever ready | `/summarize-job <scope>` | Overall and per-scope status. Ask for job verdicts and evidence as needed. |
| Review jobs that ended yesterday and today | `/morning-brief` | Scope discovery, parallel scope audits, and a combined brief |
| Turn supplied material into slides | `/xiuqi-slide-deck` | Slide outline or editable offline HTML deck |
| Create or revise native Google Slides | `/google-slide-deck` | Editable Google Slides presentation |
| Review the results of a finished run | `/present-results <results-folder>` | Workspace-selected slide host with reproducible figures |

Planning continues in one conversation through interface decisions and specification commits. Alignment delegates implementation from those contracts, integrates and submits independent ready branches, and checks submitted jobs after ten minutes. Demonstrated script defects go back through implementation, tests, and review before affected jobs are resubmitted. The ten-minute check can end with an incomplete scope. Use `/summarize-job <scope>` to monitor runs and `/align-to-plan <scope>` to resume execution when evidence or approvals arrive. Completion requires verification of every planned outcome and review. Once results exist, invoke `/present-results` yourself to build the results deck; no workflow starts it.

## Portable skills

These skills work independently of workspace setup.

| Skill | Use |
| --- | --- |
| `/jc` | Create one journal-club deck per paper, explain figures or edit rehearsal notes |
| `/scientific-meeting-notes` | Turn discussion records into decisions, actions, open questions and scientific rationale |

## Slide artifact locations

The [scope-modeling artifact lock contract](../main_workflow/scope-modeling/SCOPE_MODEL.md#artifact-lock)
defines the schema and includes a JSON example. For scoped presentations,
`present-results` looks up the destination, passes it to the slide builder,
and registers verified outputs with the shared helper. Workspace setup keeps
its Hello world locator and verification outcome in its own test record.

## Shared skills

| Skill | Owns |
| --- | --- |
| `/scope-modeling` | Scope and artifact ownership, and the Git guide (one repository per top-level scope, declared in PLAN frontmatter) |
| `/xiuqi-engineering-guide` | Analysis plan structure (contract 3), local script boundaries, CLI design, and coding guidelines |
| `/pipeline-finish` (model-invoked) | The Bash completion marker and its interpretation. A marker-absent run may be green with a warning when deliverable and file-time sanity checks pass. |

## Tool skills

The `external_tools/` directory contains `xp-genomic-tools`, `xp-pipeline-tools`, and
`xp-pygv`. Three skills depend on private tools and live under `experimental/`:
`xp-reporter-assay`, `xp-seq2func-model`, and `xp-fge` (Track Encoder). Each skill
documents its environment, entrypoints, and official documentation website.
