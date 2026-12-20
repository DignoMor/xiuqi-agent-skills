---
name: audit-scope
description: Create a standalone HTML review of a scope's PLAN aims, data flow, glossary, and job status. Use with existing PLANs, or from am-i-crazy for plan approval and the final audit.
metadata:
  xiuqi-optional-job-status: "summarize-job"
---

# Audit Scope

Save the report in the owning top-level scope's gitignored `.artifacts/`
directory, shared by all its subscopes. Resolve the top-level scope from
the nearest PLAN's `top_level_scope`, using the scope repository root for
older PLANs without that field. Create the directory as needed. Name the
report `<scope_name>_audit_<YYYYMMDD>.html` using the reviewed scope's
directory name and the local audit date, for example `5-MRE_audit_20261209.html`.

Use the requested scope directory or PLAN file. For a directory, read its PLAN
and active descendant PLANs, skipping `.archive/`, `.artifacts/`, and
`.scratch/`. For a file, review that PLAN and use its parent as the job scope.
Read older PLAN layouts and plans without frontmatter as written.
Read PLANs from the working tree, so uncommitted edits awaiting approval
appear on the page.

## Plan review

Summarize existing PLANs in the relevant review sections. Use plain
scope-relative paths when citing sources. If no PLAN is available, state that
in the review.

- **Aims** preserves the numbered aims and their order.
- **Data flow** shows scopes in dependency order, with inputs and their sources,
  outputs and their consumers, and any stated readiness or version requirements.
  Group all artifacts from the same producer to the same consumer into one
  handoff. A transfer in the opposite direction is a separate handoff.
  Number handoffs from 1 in dependency order. Use the same number on the
  graph edge, in its detail title, and for every artifact in that handoff
  in the data-flow table.
  For older PLANs, look for the same information under Scopes, Dependency graph,
  Data flow, Per scope workflow, Input contracts, Artifacts, and Deliverables.
- **Glossary** is the last section. Find terms under Execution notes or a
  standalone Glossary. Put identical term-definition pairs from multiple scopes
  in one numbered shared list. Keep scope-specific definitions in numbered
  lists under their owning scope and indent child scopes under their parents.
  For each scope, use compact references to the relevant shared term numbers.
  Preserve differing definitions under their own scopes and preserve explicit
  `None`. Keep aims and contracts in their own sections.

Include relevant `OPEN:` items. Label missing information as undocumented and
attribute conflicting claims to their sources.

## Job status

For an explicit plan-only request, omit the job audit. Otherwise load
`/summarize-job` and follow its full audit and Report rules for the selected
runs. Reuse applicable caller results and job record snapshots, completing
any missing checks. Render only the overall status and one labeled color
per scope by default. Include details on the page only when requested.

Still produce the page if `/summarize-job` is unavailable. Use verified
caller statuses where available, mark uncovered scopes yellow and take the
worst status overall (red, then yellow, then green). Explain unavailable
checks in requested details.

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
Node details show the scope or
external source, its role, inputs and outputs, and the supporting PLAN.
Show the producer and consumer once in the edge dialog. List every artifact
with its own contract, including any recorded readiness condition, version
requirement, or unresolved decision. Preserve
the data-flow table in `AUDIT_FLOW` as a readable fallback alongside the
detail templates.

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

Generate each report from the saved [HTML template](assets/audit.html).
Fill its title and section placeholders and retain its layout, navigation,
styles, and dialog code. For an explicit plan-only request, remove the
Job status section and its navigation link. Write the resulting HTML to the
agreed location. Keep source PLANs, job files, and run state untouched.
Escape source text for HTML. Render server-side file references as plain text
so the report works when its output directory is served over HTTP. Use
same-page anchors for section navigation and graph details.
Use readable status text and wrap wide tables in `class="table-scroll"`.
Reopen the generated file and check coverage, internal links, that handoff
numbers agree between the table, graph, and details, and that all
template placeholders were replaced. Return the absolute HTML path as plain
text.
