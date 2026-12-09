# Review

Two-axis review of one local script's pending changes, run before the
completion commit.

- **Spec**: does the change implement the local spec faithfully?
- **Standards**: does the change follow the coding guidelines?

The axes stay separate from dispatch to report, because a change can pass one
and fail the other, and a merged list lets one axis mask the other.

## Steps

1. **Pin the diff.** The fixed point is the HEAD recorded when the work was
   pinned. The diff is `git diff <fixed-point>` in the top-level repository,
   limited to the script's implementation, test, and spec paths, plus
   untracked files under those paths.
   Done when: the fixed point resolves and the diff is non-empty.

2. **Dispatch both reviewers.** Start one subagent per axis, each with a fresh
   context, in parallel. Give each the diff commands and paths, and tell it to
   report findings only, without editing files or delegating further.

   - **Spec reviewer**: also give the spec path. Brief: "Report (a) spec
     requirements that are missing or partial; (b) behavior in the diff the
     spec does not ask for; (c) requirements that look implemented but
     wrongly; (d) acceptance criteria with no test at the spec's seam. Quote
     the spec line for each finding. Under 400 words."
   - **Standards reviewer**: also paste the "Coding guidelines" section of
     `/xiuqi-engineering-guide`, the "Minimal design" section of `/formulating-plan`, the test failure modes
     from [test-first](test-first.md#failure-modes), and the smell list below.
     Brief: "Report (a) every breach of a guideline, citing the guideline and
     quoting the hunk; (b) any smell, named and quoted. Guideline breaches are
     violations; smells are judgement calls, and a guideline overrides a
     smell. Under 400 words."

   Every report comes from a fresh-context reviewer. When a spawn is refused,
   such as on the harness's agent limit, wait for a slot and retry. If a
   reviewer still cannot start, stop and return the review as unfinished with
   the refusal text.
   Done when: both axes have a report from their own reviewer.

3. **Resolve findings.** Fix every Spec finding and every guideline violation,
   keeping the tests green. For each smell, fix it or record one line on why
   it stays. A finding that needs a different contract returns to the
   specification workflow as the implementation procedure describes. Rerun the
   affected acceptance tests after the fixes; rerun the review when a fix
   changed behavior.
   Done when: every finding is fixed, justified, or returned as a contract
   gap, and the acceptance tests pass on the final diff.

4. **Report.** Return the two reports under `Spec` and `Standards` headings
   with each finding's resolution, and the finding count per axis.

## Smell list

Each is a labelled judgement call, such as "possible Duplicated Code".

- **Mysterious Name**: a name that hides what the thing does or holds.
- **Duplicated Code**: the same logic in more than one place in the change.
- **Data Clumps**: the same few arguments travelling together through
  several functions.
- **Primitive Obsession**: a bare string or number standing in for a concept
  with its own rules, such as a genomic interval.
- **Speculative Generality**: options, parameters, or abstractions the spec
  has no use for.
- **Divergent Change**: one module edited for several unrelated reasons.
- **Shotgun Surgery**: one logical change scattered across many files.
- **Middle Man**: a function that only forwards to another.
