---
name: improve-scope
description: Improve a project scope in two ways. Simplify its data flow by proposing subscope workflow and handoff contract changes with fewer dependency edges in an HTML deck, then writing an am-i-crazy handoff for the chosen option. Clean up outdated data and stale outputs by confirming a keep list and reviewing remaining items one at a time.
metadata:
  xp-requires-data-flow: "scope-modeling xiuqi-engineering-guide"
---

# Improve Scope

Resolve the requested scope directory from the path or conversation. Ask which scope to review if the target is ambiguous.

This skill has two reviews. Run the one the request names. If the request names neither, ask which the user wants: data flow, cleanup, or both.

- **Data flow** — follow the [data flow review](references/dataflow.md). It proposes changes and hands the chosen one to `/am-i-crazy`; it changes nothing in the scope beyond its own option files.
- **Cleanup** — follow the [cleanup review](references/cleanup.md). It deletes only items the user chose to remove.

For both, finish the data flow review first, then start cleanup. The deliverables and edge list confirmed in the first inform the keep list in the second.
