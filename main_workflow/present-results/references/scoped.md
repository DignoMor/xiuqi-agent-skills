# Scoped presentations

## Locate the working and saved copies

Resolve the owning top-level scope from the nearest PLAN's `top_level_scope`
or the scope repository root. Edit and render in the selected deck folder
under the scope's shared, gitignored `.artifacts/` directory. Default to
`presentation/`. Resolve analysis inputs at their original locations.

In every mode, follow the installed `scope-modeling` skill's artifact lock
contract. Look up the requested deliverables and the deck key before edits,
including for a brief or figure revision. Adopt legacy artifacts when first
used or revised. Use stable keys such as `presentation/deck`,
`presentation/plot.md` and `presentation/figures/survival.png`, substituting
the selected deck name.

- The deck's registered path or URL identifies the deck to open and revise.
  Pass it to assembly when generating slides. Follow the artifact lock's
  explicit relocation rules for intentional replacements or host changes.
- The deck's `materials_path` identifies the **canonical saved copy** of
  briefs, plotting code, generated figures and provenance. Resolve it
  through the workspace data rule. Keep the relative layout intact.
- When generating a deck without a registered materials directory, choose
  one named for the presentation beneath the scope's resolved data root
  and applicable run. Inspect existing contents before using it.
- For brief-only or plots-only work without a registered materials directory,
  keep the working files and register verified items individually. Skip the
  data-root copy until deck generation. Leave the deck entry unchanged.

## Prepare a revision

Compare the working and saved contents needed for this request before
editing. Include files the request could overwrite. Preserve unrelated files.

- **Missing working files.** Restore the needed materials from the saved
  copy, including on a fresh checkout. Restoring materials does not recover
  a missing HTML deck or authorize creating a replacement Google deck.
- **Matching files.** Use the working copies directly.
- **Different contents or unexpected gaps in the saved copy.** Preserve
  local edits. Inspect the differences and any evidence of interrupted work.
  If the intended revision is unclear, show the conflict and ask which
  changes to keep before overwriting either copy. Modification times alone
  cannot establish intent.
- **Inaccessible registered directory.** Report the access problem and
  pause affected work. Keep the registered location for recovery.

## Save verified materials

After the requested mode's checks, save the affected materials before
registration. On the first deck save, include all final briefs, plotting
code, generated figures and provenance. For revisions to an existing
saved set, update only materials changed within the requested mode.

- For brief-only edits to an existing saved set, save the reviewed briefs
  only. Keep unresolved drafts in the working folder and report them.
- For plots only, save the affected plot brief, code, figures and provenance.
  For slides-only revisions, save outline changes and leave the plot pipeline intact.
  Report stale outputs without rebuilding outside the requested mode.

Before overwriting, check that the saved files still match what you inspected.
Reconcile intervening changes first. Read back each saved file and compare
its contents and relative path with the intended working copy. If saving or
verification fails, keep the working files, report what was saved and what
remains pending, and withhold affected registrations. On retry, compare both
copies again and finish only outstanding work.

## Register verified deliverables

The coordinator uses the registration helper shipped with `scope-modeling`
to record each verified deliverable. For a deck, pass the verified directory's
abstract path as `--materials-path`. Reuse existing locators and preserve
unrelated registrations. For brief-only and plots-only changes, register
only the verified items and leave the deck entry unchanged.
