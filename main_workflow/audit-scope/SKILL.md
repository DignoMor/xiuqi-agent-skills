---
name: audit-scope
description: Review PLANs and recursively audit job execution, completion evidence and deliverables, including detached runs. Generate a standalone HTML review or report job status alone.
metadata:
  xiuqi-optional-html: "xiuqi-engineering-guide"
  xiuqi-requires-job-audit: "scope-modeling pipeline-finish"
---

# Audit Scope

Default to a full HTML review with a recursive [job audit](references/job-audit.md).
For an explicit plan-only review, skip the job audit and live artifact checks.
For a jobs-only request or a workflow requesting just the audit record, run
the same job audit and return the requested status or record without writing
HTML. Keep job execution and data read-only in all modes.

## HTML report location

Save the report in the owning top-level scope's gitignored `.artifacts/`
directory, shared by all its subscopes. Resolve the top-level scope from
the nearest PLAN's `top_level_scope`, using the scope repository root for
older PLANs without that field. Create the directory as needed. Name the
report `<scope_name>_audit_<YYYYMMDD>.html` using the reviewed scope's
directory name and the local audit date, for example `5-MRE_audit_20261209.html`.

Use the requested scope directory or PLAN file. For a directory, read its PLAN
and active descendant PLANs, skipping `.archive/`, `.artifacts/`, and
`.scratch/`. For a file, review that PLAN and use its parent as the job scope.
For a subscope review, also read the top-level PLAN for project context
and follow referenced leaf contracts as needed. Keep the requested scope
for job checks and deliverables. In mixed trees resolve each PLAN by its version.
Read older PLAN layouts and plans without frontmatter as written.
Read PLANs from the working tree, so uncommitted edits awaiting approval
appear on the page.

## Plan review

Use plain scope-relative paths when citing sources. If no PLAN is available,
state that in the review.

Use the four tabs in template order. Show only the flowcharts on startup.
Keep other panels hidden until the reviewer activates a tab or an inline
link. Hover, focus and arrow keys alone must never switch panels.

- **Data flow** shows scopes in dependency order, with inputs and their sources,
  outputs and their consumers, and any stated readiness or version requirements.
  Group all artifacts from the same producer to the same consumer into one
  handoff. A transfer in the opposite direction is a separate handoff.
  Number handoffs from 1 in dependency order. Use the same number on the
  graph edge, in its detail title, and for every artifact in that handoff
  in the fallback table.
  For older PLANs, look for the same information under Scopes, Dependency graph,
  Data flow, Per scope workflow, Input contracts, Artifacts, and Deliverables.
- **Glossary** (`AUDIT_GLOSSARY`) shows the top-level terms once with their
  original numbers. For legacy plans include additional terms from Execution
  notes or standalone glossaries, group identical definitions and attribute
  conflicting definitions to their scopes.
- **Research proposal** (`AUDIT_PROPOSAL`) shows the top-level Proposal once,
  including Rationale, numbered Aims and Approaches in aim order. Preserve
  prose, tradeoffs and qualifications. Include legacy proposals or partial
  aims under their own scope headings when present.
- **Execution model** keeps Workflow and data flow and Glossary as inline
  links to their tabs. Fill the remaining sections below. Group entries
  under scope headings when reviewing multiple PLANs.

For contract 4, read Boundaries from the project and Artifacts, Local Scripts
and External dependencies from leaves. Match parent handoffs to child flows
without counting a transfer twice. Collect open questions from their owners.
Show an empty tab as having no entries. Only flag missing required information
as undocumented. Preserve legacy `None`, source conflicts and relevant `OPEN:` items.

## Execution model

Use bullet lists. For artifacts, scripts and job scopes, put one closed
`details` in each `li`. Everything beyond the specified summary belongs
inside the disclosure. For example:

```html
<ul>
  <li><details>
    <summary>Scores <span class="state yellow">Yellow · 2026-12-09</span></summary>
    <p>Responses changed on 2026-12-10, after the scores were generated.</p>
  </details></li>
</ul>
```

- **Artifacts** (`AUDIT_ARTIFACTS`): list each intermediate or final
  deliverable once under its producer. Show only the name and a dated
  status tag. Expand to show meaning, location, format contract, selected
  run, inputs, verification evidence and reasons for the status. Keep
  external inputs in the flow and relevant details.
- **Local Scripts** (`AUDIT_SCRIPTS`): show only the script name. Expand
  for the path, capability, artifact contracts, runtime constraints and
  supporting spec.
- **External dependencies**, **Boundaries** and **Open questions**
  (`AUDIT_DEPENDENCIES`, `AUDIT_BOUNDARIES`, `AUDIT_QUESTIONS`): use plain
  bullets without disclosures. Keep each question's owner and blocked step.

### Artifact checks

Check the selected run against the PLAN and owning specs. Use recorded
generation times, falling back to output modification times identified as
estimates in the details. Compare full timestamps, including time zones,
against the latest change to each actual input version. For multi-file
deliverables check each required component against its inputs and show
the latest component date for the complete set. Show the generation date
as YYYY-MM-DD, or “Not generated” or “Date unknown” as
applicable. Apply the first matching rule:

1. Red (`state red`) for a missing output, contract mismatch, corruption
   or other confirmed defect.
2. Yellow (`state yellow`) if any input is newer than its output or evidence
   is insufficient to verify the contract or freshness.
3. Green (`state green`) when the output matches its contract and is current.

For explicit plan-only reviews skip live checks and omit Job status. Keep
artifact and script disclosures with names only and planned details inside.

### Job status

For full reviews follow the job audit reference through scope completeness
and status rollup, independently of artifact tags. Reuse
applicable caller results and job record snapshots, completing missing checks.
In `AUDIT_JOBS` show the overall labeled color followed by one expandable
bullet per audited scope, including the root. The summary contains only the
scope title, labeled color tag and last data edit date (`<time>`, YYYY-MM-DD).
Use the latest verified modification of the selected run's output data
across the scope and its children. Use “Date unknown” if unavailable.
Never substitute a PLAN edit, log time or audit date. Inside, show the
unique scope path, date source and corresponding job record, including
verdict reasons, warnings, gaps and supporting timestamps.

## Dependency graph

Adapt the [inline SVG example](assets/graph-example.html) for `AUDIT_GRAPH`.
Draw each scope or external source once in a connected left-to-right flowchart.
Branch from shared producers and join at consumers. Route long connections
above or below the main chain, with distinct entry points and an arrowhead
at each consumer. Give each chart a unique marker ID. Draw one numbered
edge per handoff, regardless of how many artifacts it carries.

Make each node and edge a keyboard-accessible link. Label each edge with its
direction and artifact count for screen readers. Center its `edge-number` badge on
a clear straight segment away from crossings and arrowheads.
Node details show the scope or external source, purpose, inputs, actions,
tools, settings, cutoffs, outputs and supporting PLAN.
Show the producer and consumer once in the edge dialog. List every artifact
with its own contract, including any recorded readiness condition, version
requirement, or unresolved decision. Put detail templates in `AUDIT_FLOW`
alongside a fallback data-flow table wrapped in `<noscript>` so the table
stays off the interactive page.

The template includes a native dialog. Give each graph link a
`data-flow-title` and an `href` pointing to the ID of its detail `<template>`.
Use the template's `flow-graph`, `flow-node`, and `flow-edge` styles.
Keep the graph and details usable offline with inline code and no libraries.
Set `--flow-width` to keep labels readable as the chart scrolls horizontally.
Inspect the rendered report at desktop and narrow widths. Check both ends
of the chart for clipping, keep paths clear of nodes and unrelated badges,
and widen nodes or wrap long labels to prevent overlaps.
Check that each node and edge opens its own details and that each handoff
lists all its artifacts. Verify that Escape closes the dialog and keyboard
focus returns to the selected graph item.

## HTML output

Fill the [HTML template](assets/audit.html), including `ARTIFACT_STYLES` and
`THEME_SWITCH`. Use the HTML guidance in `/xiuqi-engineering-guide` when
available. Otherwise supply inline styles for both themes and a keyboard
switch that starts in Light and preserves the active view. Keep the layout,
navigation, tab and dialog behavior. For plan-only reviews remove `section#jobs`.
Write the resulting HTML to the agreed location. Keep source PLANs, job files,
and run state untouched.
Escape source text for HTML. Render server-side file references as plain text
so the report works when its output directory is served over HTTP. Use
same-page anchors for section navigation and graph details.
Use readable status text and wrap wide tables in `class="table-scroll"`.
Reopen offline and switch themes on a selected tab. Verify the flowchart-only
landing view, manual activation of all four tabs, both execution links, closed summaries and expanded details.
Check coverage, internal links, consistent handoff numbers across the fallback
table, graph and details, and replacement of all placeholders.
Return the absolute HTML path as plain text.
