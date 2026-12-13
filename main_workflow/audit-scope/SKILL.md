---
name: audit-scope
description: Create a standalone HTML review of a scope's PLAN aims, data flow, glossary, and job status. Use with existing PLANs, or from am-i-crazy for plan approval and the final audit.
metadata:
  xp-optional-job-status: "summarize-job"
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
  Number the handoffs from 1 in dependency order, one number per
  producer-consumer-artifact edge, so a reviewer can say "handoff 5". Show
  that number wherever the handoff appears: the data-flow table, the graph
  edge, and its detail title.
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

Reuse any applicable audit results supplied by the caller. For missing
evidence, load `/summarize-job` by name and follow steps 1–4
with the requested run selection and any caller-supplied job record snapshot.
Render the job tree, job state, and per-script audit verdict on the same page.
Include run labels, job IDs, observation times, warnings, and coverage gaps
where available.
Show queued and running jobs immediately. If some or all status evidence is
unavailable, including when `/summarize-job` is missing, give the reason and
still produce the page. If the audit found no job scripts, say so. For an
explicit plan-only request, omit the job audit.

## Dependency graph

Render documented dependencies as a directed graph. Make every node and edge
keyboard-operable and label edge direction. Draw each edge's handoff number
on it with the template's `edge-number` style. Node details show the scope or
external source, its role, inputs and outputs, and the supporting PLAN.
Edge details show the producer, consumer, artifact, and handoff contract,
including any recorded readiness condition or unresolved decision. Preserve
the data-flow table as a readable fallback.

The template includes a native dialog. Give each graph link a
`data-flow-title` and an `href` pointing to the ID of its detail `<template>`.
Use the template's `flow-graph`, `flow-node`, and `flow-edge` styles.
Keep the graph and details usable offline with inline code and no libraries.
Check that each node and edge opens its own details, that Escape closes the
dialog, and that keyboard focus returns to the selected graph item.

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
