---
name: ask-xiuqi
description: Find the skill that fits your stage in Xiuqi's workflow.
disable-model-invocation: true
---

# Ask Xiuqi

## Routing principles

Use the request, conversation and available artifacts to identify the
deliverable and target. Enter at the latest stage whose inputs are
trustworthy. If the user asks what comes next, [suggest the next step](#suggest-the-next-step)
and let them choose. Only the user initiates presentation work.

Follow the selected skill's dependency and authorization instructions and
the applicable workspace rules. Name any missing required skill and the
affected stage. Reuse approval for the same scope and actions. The router
adds no confirmation gates. Data setup changes and job submission require
explicit approval unless the selected invocation already authorizes them.

Keep data paths abstract and resolve them at runtime per the workspace data
rule. Edit job-generation sources only, never generated jobs.

## Choose the workflow

### Plan or change an analysis

| User intent | Route |
| --- | --- |
| Stress-test a question or turn settled analysis into trustworthy plans | `/am-i-crazy`. Resume settled decisions from the conversation or scope handoff. Agree on Aims, data flow and Glossaries, write the PLAN tree and commit local script API contracts. |
| Revise an existing PLAN or change a local script API contract | Start a fresh `/am-i-crazy` session on the scope. |
| Explore simpler data flow for crowded scopes or too many dependency edges | Use the `/improve-scope` data flow review, then its `/am-i-crazy` handoff for the chosen option. |
| Review outdated data and stale outputs for cleanup | Use the `/improve-scope` cleanup review. |

### Implement or run

| Requested target | Route |
| --- | --- |
| Implement or repair one committed local script API contract | `/align-to-plan <spec-path>`. Keep the contract fixed. Workflow edits, data setup and job operations are outside this mode. |
| Align a scope with committed `Ready` or `Implemented` local script API contracts | `/align-to-plan <scope>` implements ready work, integrates the scope, submits jobs and checks them after ten minutes. |

Resolve the target from context. If it remains unclear whether the user
wants one implementation or the scope run, ask which target they mean.

### Review work

| User intent | Route |
| --- | --- |
| Check run completion or deliverables, including detached runs | `/summarize-job` for a read-only status report. |
| Review PLAN aims, scope handoffs and job status together | `/audit-scope` for an HTML review. |
| Review jobs that ended yesterday and today across scopes | `/morning-brief` discovers scopes and delegates one `/summarize-job` audit per scope. |

### Present results or author slides

For example, use `/present-results` to turn a results folder into Google
Slides. Use `/google-slide-deck` to revise supplied slides in place when
the request concerns only the standalone deck.

| User intent | Route |
| --- | --- |
| Present analysis results or work on their figure brief, plots, outline or deck | `/present-results <results-folder>` for either host. Preserve partial requests, including an outline alone. |
| Draft a standalone outline, or create or revise an offline HTML deck from supplied material | `/xiuqi-slide-deck` |
| Create a standalone native Google Slides deck from supplied material or revise it in place | `/google-slide-deck` |

## Suggest the next step

Explain where the work stands. At these handoffs offer both options in
terms of what the user can learn or do. Review is optional.

- **After planning**, once the PLAN and committed local script API contracts
  are ready, suggest `/align-to-plan <scope>` to implement and run the work.
  Offer `/audit-scope` to check aims and handoffs while the plan can still
  be revised before execution.
- **After alignment**, offer `/audit-scope` to compare the run with the plan
  and `/present-results <results-folder>` to inspect the findings together.
  If outputs are pending, explain what the audit can show now and suggest
  the deck once results are ready.

## Supporting skills

- `/xiuqi-engineering-guide` covers planning boundaries, contracts, scope
  decomposition, handoffs, CLI design and coding conventions.
- `/scope-modeling` defines scope roles, script and spec ownership,
  environments, abstract data paths and Git conventions.
- `/migrate-scope-git` flattens nested scope repositories into one
  repository per top-level scope and reconciles pending edits during a scope upgrade.
- `/pipeline-finish` defines completion markers, deliverable checks and run verdicts.
