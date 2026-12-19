# Scoped presentations

## Locate the presentation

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

The deck's registered path or URL identifies the deck to open and revise.
Pass it to assembly when generating slides. Follow the artifact lock's
explicit relocation rules for intentional replacements or host changes.

Keep local decks, briefs, plotting code, figures and provenance together in
the selected workspace folder. This is the canonical copy in every mode.
Preserve local edits and unrelated files. If required files are missing,
look for recoverable copies, including any registered legacy materials.
Confirm ambiguous versions before restoring missing files. Report remaining
gaps and continue independent work. A missing local file does not authorize
replacing a registered deck.

## Save verified materials

Save changes in the workspace and verify the requested outputs there.
Keep unresolved drafts local and report them. Workspace storage is complete
by default, even when the lock references an older data copy.

Follow these steps only if the user requests a data-side copy.

1. Resolve the registered `materials_path` or a user-selected destination
   through the workspace data rule. Otherwise use the presentation name
   under the scope's resolved data root and applicable run.
2. Copy verified materials with their relative layout intact. For revisions,
   update only the requested items. Inspect the destination first, reconcile
   conflicting edits with the user and recheck before overwriting.
3. Read back and compare each copied file. Report any failed or unverified
   copies separately and retain the workspace results and prior registration.

## Register verified deliverables

The coordinator uses the registration helper shipped with `scope-modeling`
to record each verified deliverable. Use `--materials-path` only when registering a
deck with a requested, verified data copy. Pass its abstract directory path.
Otherwise omit the option to preserve any existing metadata.
Reuse existing locators and preserve
unrelated registrations. For brief-only and plots-only changes, register
only the verified items and leave the deck entry unchanged.

Register an outline only when explicitly saved and verified as a deliverable.
Exclude temporary outlines from registration and data copies. Preserve prior
outline registrations when revising only the deck.
