# Scoped presentations

For a scoped analysis, resolve the owning top-level scope from the nearest
PLAN's `top_level_scope` or the scope repository root. Use a deck folder
under its shared, gitignored `.artifacts/` directory as the results folder.
Use the selected deck name, defaulting to `presentation/`. Resolve analysis
inputs from their original locations.
Adopt legacy artifacts when first used or revised. For deck generation,
use the installed `scope-modeling` skill's artifact lock contract to look
up the existing deck locator before dispatching assembly.

## Register verified deliverables

For scoped work, the coordinator uses the registration helper shipped with
`scope-modeling` to record each verified brief, figure, deck or other
deliverable. Use stable keys such as `presentation/deck`, `presentation/plot.md`
and `presentation/figures/survival.png`, substituting the chosen deck name.

For a scoped deck, reuse the registered materials directory or select one
beneath the scope's resolved data root (and run, when applicable), named for
the presentation. Follow the workspace data rule for resolving that root.
Save the final briefs, plotting code, generated figures and provenance there,
preserving their relative layout. On revision, update the affected materials
and preserve unrelated files. Check the saved materials before passing their
abstract directory as `--materials-path` on the deck's registration. A
standalone figure or brief can still be registered individually.
