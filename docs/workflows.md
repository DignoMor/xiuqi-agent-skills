# Workflows

`/ask-xiuqi` routes a situation to one of the entry points below. This page
lists them all in one place. For the two version-controlled handoff documents, see [Specs](specs.md).

## Entry points

| Situation | Entry point | Result |
| --- | --- | --- |
| Stress-test a new analysis or changes to existing plans, write plans, and specify local scripts | `/am-i-crazy` | HTML scope audit, committed PLANs and local script API contracts |
| View existing PLANs and job status together | `/audit-scope <scope-or-PLAN> --output <html-path>` | Standalone HTML review at the supplied path |
| Simplify a scope's data flow and handoff contracts | `/improve-scope <scope>` (data flow) | HTML option deck, then a handoff for `/am-i-crazy` on the chosen option |
| Clean up outdated data and stale outputs | `/improve-scope <scope>` (cleanup) | Keep or remove decisions for each candidate |
| Implement or repair one committed local script API contract | `/align-to-plan <spec-path>` | Reviewed implementation and updated spec committed together |
| Implement ready local script API contracts, integrate, and submit work | `/align-to-plan <scope>` | Delegated implementation and integration commits, submitted job IDs, a ten-minute job check, and detached audit handoff |
| Check a run whenever ready | `/summarize-job <scope>` | Current job states and required-deliverable verdicts |
| Review jobs that ended yesterday and today | `/morning-brief` | Scope discovery, parallel scope audits, and a combined brief |
| Turn supplied material into slides | `/xiuqi-slide-deck` | Slide outline or editable offline HTML deck |
| Create or revise native Google Slides | `/google-slide-deck` | Editable Google Slides presentation |
| Review the results of a finished run | `/present-results <results-folder>` | Workspace-selected slide host with reproducible figures |
| Flatten a top-level scope's nested repositories | `/migrate-scope-git <scope>` | One repository per top-level scope with annotated PLANs |

Planning continues in one conversation through interface decisions and specification commits. Alignment delegates implementation from those contracts, integrates and submits independent ready branches, and checks submitted jobs after ten minutes. Demonstrated script defects go back through implementation, tests, and review before affected jobs are resubmitted. Resume run monitoring with `/summarize-job`. Once results exist, invoke `/present-results` yourself to build the results deck; no workflow starts it.

## Slide artifact locations

Both setup and scoped presentations use a root-level `artifact_lock.json`.
Workspace setup owns its entry in the workspace root. Analysis results own
their entries in the scope repository root. When those roots coincide, their
entries share one file. A workspace can record its setup deck before it has
any scopes. Track the lock in Git and ignore local payloads.

The JSON object maps each stable artifact key to exactly one locator. A
`path` resolves relative to the directory containing the lock. A `url`
opens the Google-hosted artifact. A `datapath` locates a deliverable stored
under the workspace data rule. Resolve the scope data root using that rule,
append the run and artifact suffix when applicable, and check that the
payload exists before registration. For example, this workspace is also the
scope root, and both setup hosts have previously been verified:

```json
{
  "setup/hello-world/google": {
    "url": "https://docs.google.com/presentation/d/EXAMPLE_SETUP_ID/edit"
  },
  "setup/hello-world/local": {
    "path": ".xp-agent-skills/slide-tests/local/index.html"
  },
  "presentation/deck": {
    "url": "https://docs.google.com/presentation/d/EXAMPLE_RESULTS_ID/edit"
  },
  "presentation/survival-table": {
    "datapath": "cohort/survival/run-01/tables/survival.tsv"
  },
  "presentation/figures/survival.png": {
    "path": ".artifacts/presentation/figures/survival.png"
  }
}
```

Revisions reuse the existing locator. Registering one artifact preserves the
other keys. Verification status stays with the workflow's check records, and
figure provenance stays beside its plot script.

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
