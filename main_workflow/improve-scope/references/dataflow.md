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
   purpose, ordered actions, and role as raw data, summary, or neither. Apply
   the handoff review in `/improve-scope`. Carry forward contradictions and
   `OPEN:` handoffs as findings without repairing them.
   Done when: every scope and every edge in the tree has one evidence-backed
   entry.

2. **Confirm the final deliverables.** List the deliverables the PLANs name
   as the scope's end products: the figures, tables, reports, and datasets that
   answer the top-level PLAN’s aims or that scopes outside the tree consume. For each, give the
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

4. **Present the option deck.** Copy the [deck template](../assets/deck.html)
   to `options.html`. Fill `ARTIFACT_STYLES` and `THEME_SWITCH` following
   the HTML guidance in `/xiuqi-engineering-guide`. Preserve slide navigation
   and verify that changing themes keeps the current slide.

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

   Adapt the [inline SVG example](../assets/graph-example.html) for
   `CURRENT_GRAPH` and each option's Before and After panels. Draw each scope
   or external source once per chart in dependency order from left to right.
   Branch from shared producers and join at consumers. Route shared inputs
   above or below the main chain. End each `edge-line` with an arrowhead at
   the consumer, using a unique marker ID per chart. Place short `edge-label`
   text beside clear segments, away from connectors and nodes.

   Stack the two full-width charts. Lay out the union of their nodes first,
   then reuse the same viewBox, `--flow-width` and positions in both charts.
   Leave gaps for absent nodes. Mark affected `flow-node` elements as `changed`
   in both views where present. Use `external`, `raw`, `summary` and `crowded`
   where applicable. Mark edges `removed` in Before and `added` in After.
   Repeat markings in text with the `tag` classes. Escape source text for
   HTML and write server-side paths as plain text. Keep all code inline
   and offline.

   Inspect every rendered chart at desktop and narrow widths. Scroll to both
   ends and check for clipped labels, overlaps and paths through nodes or text.
   Widen nodes, wrap labels or increase `--flow-width` as needed. Check that
   every placeholder is replaced, each option's edge counts match its graphs,
   and the navigation reaches every slide. Give the user the absolute path,
   and ask them to pick one option or none. Wait for the answer. If the user
   asks for a refinement or a different option, update the deck and ask again.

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
