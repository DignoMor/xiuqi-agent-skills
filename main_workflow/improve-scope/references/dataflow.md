# Improve the data flow

Load `/scope-modeling` and `/xiuqi-engineering-guide`. Read the data flow of the
requested scope, then propose ways to simplify it by adjusting subscope
workflows and data handoff contracts. This review proposes; `/am-i-crazy`
decides and writes. Leave PLANs, local script API contracts, scripts, tests, workflow sources, data,
and Git state untouched. The only files this review writes are its own
**option files** under `<working scope>/.scratch/improve-scope/`:

- `options.html` — the option deck.
- `handoff.md` — the `/am-i-crazy` handoff, written only after the user picks.

Before writing the first option file, note whether `.scratch/` and
`.scratch/improve-scope/` already exist in the working scope, so a "none" choice can
restore exactly that state. If `.scratch/improve-scope/` already holds files
from an earlier session, show them and ask whether to replace them.

## Goals

A **dependency edge** is one producer scope or external source handing data to
one consumer scope. Several artifacts passing between the same pair are one
edge with several contracts.

- **Prefer fewer dependency edges.** Count the edges before and after each
  option.
- **Keep each scope's dependencies few.** Two kinds of scope may legitimately
  touch many edges:
  - a **raw data scope**, which holds original observations or source
    snapshots and feeds many consumers; and
  - a **summary scope**, which joins the results of parallel analysis branches
    into one comparison, table, or report.

  Any other scope that depends on many producers, or that many scopes depend
  on, is **crowded** and is a candidate for improvement. Judge "many" against
  the rest of the tree rather than a fixed number, and say why each crowded
  scope was flagged.

Fewer edges is the preference, not the proof. Reject a change that removes an
edge only by hiding it: widening a contract until it carries unrelated data,
merging scopes with different purposes or runtime environments, or making an
intermediate scope pass through files it does not use.

## Workflow

1. **Read the data flow.** Pin the root scope under the "Pin the scope"
   section of `/scope-modeling`. Read every `PLAN.md` at or below it, skipping
   sidecars, and every other PLAN under the top-level scope that hands data to
   or receives data from that tree. Build one edge list: producer, consumer,
   artifacts, handoff contract, and readiness condition. Record each scope's
   purpose, ordered actions, and role as raw data, summary, or neither. Use
   workflow sources only to test what the PLANs state. Keep contradictions and
   `OPEN:` handoffs as findings to carry forward; do not repair them.
   Done when: every scope and every edge in the tree has one evidence-backed
   entry.

2. **Confirm the final deliverables.** List the deliverables the PLANs name
   as the scope's end products: the figures, tables, reports, and datasets that
   answer its aims or that scopes outside the tree consume. For each, give the
   producing scope and the aim or outside consumer it serves. List separately
   the outputs that look intermediate. Ask the user to confirm or correct the
   final list, and wait. The confirmed deliverables, with their meaning and
   location rules, are fixed constraints for every option. Do not analyze
   options before this confirmation.

3. **Find improvements.** Trace each confirmed deliverable back to its
   sources. Look for:

   - an edge or output that no confirmed deliverable needs;
   - a consumer that reads both an artifact and something derived from it,
     where one handoff could carry what it needs;
   - several consumers repeating the same preparation of one input, which the
     producer could do once;
   - a chain of scopes with one producer and one consumer each, which could be
     one scope;
   - a crowded scope doing unrelated work that splits cleanly along its
     consumers;
   - a step that sits far from its inputs and could move into the scope that
     owns them; and
   - a late join of parallel branches spread over several scopes, which one
     summary scope could own.

   Shape the findings into two to four **options**. Each option is one
   coherent change set that stands alone, preserves every confirmed
   deliverable and aim, and follows the "Minimal design" section of
   `/xiuqi-engineering-guide`. Order them from smallest change to largest. If the
   flow already meets the goals, say so, show the evidence, and finish without
   writing a deck.

4. **Present the option deck.** Copy the saved [deck template](../assets/deck.html)
   to `options.html` and fill it. Keep its layout, navigation, styles, and
   script.

   - **Deliverables** — the confirmed list from step 2.
   - **Current** — the dependency graph, the edge count, and each crowded
     scope with the reason it was flagged.
   - **One slide per option** — repeat the option section. Give a one-sentence
     summary; edge counts before and after and the crowded scopes resolved;
     before and after graphs; each affected subscope's workflow change; each
     affected handoff contract as it is now and as proposed; and the cost: the
     PLANs, local script API contracts, scripts, and tests to revise, data to regenerate, and what
     could go wrong.
   - **Compare** — one table row per option plus a "Keep the current flow"
     row, with edge count, crowded scopes remaining, scopes touched, rework,
     and main risk. State which option you recommend and why.

   Draw each graph as inline SVG, left to right in dependency order, using the
   template's `flow-node`, `edge-line`, and `edge-label` classes. Add `raw` or
   `summary` to a node for its role, `crowded` or `changed` to mark it, and
   `removed` or `added` to an edge line. Repeat every marking in text with the
   `tag` classes, because color alone is not a label. Escape source text for
   HTML and write server-side paths as plain text. Keep the deck offline: inline
   code only, no libraries.

   Reopen the file and check that every placeholder is replaced, that each
   option's edge counts match its graphs, and that the navigation reaches every
   slide. Give the user the absolute path, and ask them to pick one option or
   none. Wait for the answer. If the user asks for a refinement or a different
   option, update the deck and ask again.

5. **Close out the choice.**

   - **The user picks an option.** Write `handoff.md` beside the deck with:
     - the root scope and top-level scope;
     - the confirmed final deliverables, marked as fixed;
     - the chosen option, in concrete terms;
     - every edge removed, added, or rerouted;
     - each affected subscope's workflow as it is now and as proposed;
     - each affected handoff contract as it is now and as proposed;
     - the PLANs, local script API contracts, scripts, tests, and existing data the change touches,
       including `Implemented` specs and finished runs that would need rework;
     - contradictions, `OPEN:` items, and unresolved facts from step 1;
     - the options not chosen, each with one line on why; and
     - a resume instruction: read this handoff, then grill the change before
       writing any plan.

     The handoff is a proposal, never the sole source of a requirement. Keep
     `options.html` beside it for reference. Give the user the absolute handoff
     path and ask them to start a clean `/am-i-crazy` session on the root scope
     with that path.

   - **The user picks none.** Delete the option files. Remove
     `.scratch/improve-scope/`, and `.scratch/` too if this skill created
     it and it is now empty. Delete nothing else. Confirm that the paths are
     gone and that `git status` in the top-level repository matches its state
     at the start, then report that nothing was changed.

Done when: the user has either an `/am-i-crazy` handoff path for the chosen
option, or confirmation that every option file is removed and the scope is as
it was.
