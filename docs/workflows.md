# Workflows

`/ask-xiuqi` routes a situation to one of the entry points below. This page
lists them all in one place.

## Entry points

| Situation | Entry point | Result |
| --- | --- | --- |
| Stress-test a new analysis or changes to existing plans, write plans, and specify local scripts | `/am-i-crazy` | HTML scope audit, committed PLANs and local specifications |
| View existing PLANs and job status together | `/audit-scope <scope-or-PLAN> --output <html-path>` | Standalone HTML review at the supplied path |
| Simplify a scope's data flow and handoff contracts | `/improve-scope <scope>` (data flow) | HTML option deck, then a handoff for `/am-i-crazy` on the chosen option |
| Clean up outdated data and stale outputs | `/improve-scope <scope>` (cleanup) | Keep or remove decisions for each candidate |
| Implement or repair one committed spec | `/align-to-plan <spec-path>` | Reviewed implementation and updated spec committed together |
| Implement ready specifications, integrate, and submit work | `/align-to-plan <scope>` | Delegated implementation and integration commits, submitted job IDs, a ten-minute job check, and detached audit handoff |
| Check a run whenever ready | `/summarize-job <scope>` | Current job states and required-deliverable verdicts |
| Review jobs that ended yesterday and today | `/morning-brief` | Scope discovery, parallel scope audits, and a combined brief |
| Review the results of a finished run | `/present-results <results-folder>` | Offline HTML slide deck with reproducible figures |
| Flatten a top-level scope's nested repositories | `/migrate-scope-git <scope>` | One repository per top-level scope with annotated PLANs |

Planning continues in one conversation through interface decisions and specification commits. Alignment delegates implementation from those contracts, integrates and submits independent ready branches, and checks submitted jobs after ten minutes. Demonstrated script defects go back through implementation, tests, and review before affected jobs are resubmitted. Resume run monitoring with `/summarize-job`. Once results exist, invoke `/present-results` yourself to build the results deck; no workflow starts it.

## Shared skills

| Skill | Owns |
| --- | --- |
| `/formulating-plan` | Plan structure: a human-facing Proposal of rationale, aims, and approaches, followed by an agent-facing Execution model (`plan_contract: 3` in the frontmatter) |
| `/scope-modeling` | Scope and artifact ownership, and the Git guide (one repository per top-level scope, declared in PLAN frontmatter) |
| `/xiuqi-engineering-guide` | Local script interface design and coding guidelines |
| `/pipeline-finish` (model-invoked) | The Bash completion marker and its interpretation. A marker-absent run may be green with a warning when deliverable and file-time sanity checks pass. |

## Tool skills

The `external_tools/` directory contains `xp-genomic-tools`, `xp-pipeline-tools`, and
`xp-pygv`. Three skills depend on private tools and live under `experimental/`:
`xp-reporter-assay`, `xp-seq2func-model`, and `xp-fge` (Track Encoder). Each skill
documents its environment, entrypoints, and official documentation website.
