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

2. **Coordinate both reviews.** Hold the pending changes fixed across both
   passes. The coordinator directly assigns each axis to a separate fresh
   reviewer. Run them in parallel when capacity permits. With one slot,
   collect and release the first reviewer before starting the second.
   Give each the diff commands and paths. Reviewers report findings only,
   without editing files or delegating.

   - **Spec reviewer**: also give the spec path. Brief: "Report (a) spec
     requirements that are missing or partial; (b) behavior in the diff the
     spec does not ask for; (c) requirements that look implemented but
     wrongly; (d) acceptance criteria with no test at the spec's seam. Quote
     the spec line for each finding. Under 400 words."
   - **Standards reviewer**: also paste the Coding guidelines reference and the Minimal design section from
     `/xiuqi-engineering-guide`, the test failure modes
     from [test-first](test-first.md#failure-modes), and the smell list below.
     Brief: "Report (a) every breach of a guideline, citing the guideline and
     quoting the hunk; (b) any smell, named and quoted. Guideline breaches are
     violations; smells are judgement calls, and a guideline overrides a
     smell. Under 400 words."

   If slots are busy, collect finished work and retry before falling back.
   When independent reviewers remain unavailable, the coordinator performs
   each outstanding pass locally using the same brief and evidence. Keep
   completed independent reports. Label local passes as self-review and
   record why independence was unavailable. If evidence is inaccessible or
   a pass cannot be completed, report the review as unfinished.
   Done when: both axes have separate reports on the same changes.

3. **Resolve findings.** The coordinator routes corrections through the
   [implementation procedure](implementation.md). Fix every Spec finding and
   every guideline violation, keeping the tests green. For each smell, fix it or record one line on why
   it stays. A finding that needs a different contract returns to the
   specification workflow as the implementation procedure describes. Rerun the
   affected acceptance tests after the fixes; rerun the review when a fix
   changed behavior.
   Done when: every finding is fixed, justified, or returned as a contract
   gap, and the acceptance tests pass on the final diff.

4. **Report.** Return the two reports under `Spec` and `Standards` headings
   with the review method, any fallback reason, each finding's resolution
   and the finding count per axis. Include fallback disclosures from earlier
   rounds even when a later review was independent.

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
