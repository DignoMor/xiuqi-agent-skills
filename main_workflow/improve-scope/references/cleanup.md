# Clean up the scope

Review the keep list and all proposed batches together so the user can decide in one reply.

## Build the keep list

Inventory the scope and consult its PLAN, job records, and input and output references. Propose actual scope-relative paths for the following categories, with a brief reason for keeping each.

- **Scope plan and decisions.** Keep the current PLAN, success criteria, and notes explaining decisions.
- **Original or irreplaceable data.** Keep raw observations, manual annotations, and source snapshots that would be difficult to recover.
- **Current execution records.** Keep current job logs, status records and run ledgers. Check job IDs and run state because later attempts can reuse log paths.
- **Inputs with active consumers.** Keep versions, references, and intermediate results used by active jobs or downstream scopes.
- **Materials needed to reproduce accepted results.** Keep scripts, configurations, environment specifications, and records connecting outputs to their inputs and run settings.
- **Accepted deliverables.** Keep accepted figures, tables, and reports, including exact versions already shared, cited, or published. Final deliverables the user confirmed earlier in this session belong here.
- **Work in progress and explicit keeps.** Keep unfinished edits, checkpoints needed to resume work, and paths the user marked to keep.

If the data flow review ran in this session, reuse its edge list as the evidence for active consumers. Keep its option files. When the user picked an option there, the change is still only a proposal: keep everything the current flow uses, including items the option would retire.

## Review batches

Group remaining entries by purpose, evidence of staleness and impact of removal. For example, offer all superseded job logs as one batch and caches that can be rebuilt as another. Use job records to identify superseded attempts. Age alone does not establish staleness.

Give each batch a name and count. Show its exact scope-relative paths (use a compact list for repeated prefixes), what they contain, why removal is reasonable, any replacement or superseding run, and the impact of removal. Show what related paths will stay and why. List exceptions separately. Show the same details for each and explain any uncertainty about usage, recoverability or risk.

If everything is protected, report that and finish. Otherwise, ask once for keep-list confirmation or corrections and **Keep, Remove, or Skip for now** for any number of batches. Wait for the reply before deleting anything. Accept a reply such as “Remove historical logs except job 42, keep caches.” Honor exclusions and add explicit keeps to the keep list. Leave skipped and unanswered entries untouched. Moving a path off the keep list only makes it eligible for review.

## Apply approved removals

Require an explicit Remove decision for each selected batch or individual exception. Batch approval covers only the displayed members minus exclusions. Ask separately only for exceptions or changes since review. Never expand approval to new matches.

Immediately before deleting each approved entry, recheck its identity, contents, job status and dependencies against the review. Set aside changed entries, explain the differences and obtain fresh approval before removing them. Continue with unchanged approved entries without reconfirmation. Preserve current execution records and other protected paths throughout.

Delete only reviewed entries inside the scope, without following symlinks or recursively deleting unreviewed contents. Verify each removal. Summarize kept, removed, skipped and failed entries by batch, identifying exceptions and failures.
