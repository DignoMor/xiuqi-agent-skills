# Clean up the scope

Remove outdated data and stale outputs, one confirmed decision at a time.

## Confirm the keep list

Inventory the scope and consult its PLAN, job records, and input and output references. Propose actual scope-relative paths for the following categories, with a brief reason for keeping each.

- **Scope plan and decisions.** Keep the current PLAN, success criteria, and notes explaining decisions.
- **Original or irreplaceable data.** Keep raw observations, manual annotations, and source snapshots that would be difficult to recover.
- **Inputs with active consumers.** Keep versions, references, and intermediate results used by active jobs or downstream scopes.
- **Materials needed to reproduce accepted results.** Keep scripts, configurations, environment specifications, and records connecting outputs to their inputs and run settings.
- **Accepted deliverables.** Keep accepted figures, tables, and reports, including exact versions already shared, cited, or published. Final deliverables the user confirmed earlier in this session belong here.
- **Work in progress and explicit keeps.** Keep unfinished edits, checkpoints needed to resume work, and paths the user marked to keep.

If the data flow review ran in this session, reuse its edge list as the evidence for active consumers. Keep its option files. When the user picked an option there, the change is still only a proposal: keep everything the current flow uses, including items the option would retire.

Ask the user to confirm or adjust the proposed paths. Wait for confirmation before starting cleanup. Moving a path off the keep list makes it eligible for review.

## Review remaining items individually

For each item outside the confirmed keep list, show its exact path, what it contains, and the likely impact of removal. Cite a replacement or superseding run when known. Call out uncertainty about usage or recoverability. Age alone does not establish staleness.

Ask **Keep, Remove, or Skip for now?** Wait for the answer before presenting the next item. Add a Keep choice to the keep list for this review. Leave skipped and unanswered items in place.

For an explicit Remove choice, recheck the path and dependencies. If either changed, present the change for a fresh decision. Delete only the reviewed entry inside the scope, without following symlinks or recursively deleting unreviewed contents. Verify removal before continuing.

At the end, summarize what was kept, removed, skipped, or failed. If the confirmed keep list covers everything, report that and finish.
