---
name: present-results
description: Create or revise a presentation of analysis results in a selected results folder. Use for a native Google Slides or offline HTML deck or its individual components, including the slide outline, figure brief, and reproducible presentation figures.
---

# Present results

For a scoped analysis, resolve the owning top-level scope from the nearest
PLAN's `top_level_scope` or the scope repository root. Use a deck folder
under its shared, gitignored `.artifacts/` directory as the results folder.
Use the selected deck name, defaulting to `presentation/`. Resolve analysis
inputs from their original locations. For work outside a scope, use the
user-selected results folder.

For deck generation, honor the explicit destination or the workspace preference
in `.xp-agent-skills/doc/slides.md`. When neither exists, keep an existing
deck's host or ask which host to use. For scoped work, use the installed `scope-modeling` skill's artifact lock
contract to look up the existing deck locator before dispatching assembly. Route local HTML to `xiuqi-slide-deck` and native Google Slides to
`google-slide-deck`. Plot-only and brief-only work skips host selection.

## Combined HTML layout

```
<results folder>/
├── plot.md                      # figure brief, one ## section per plot
├── slide.md                     # outline; the only accepted name
├── render.sh                    # entrypoint: resolve inputs, run plot.py, validate
├── plot.py                      # aggregate entrypoint calling each plot_<id>.py
├── plot_<id>.py                 # one per ## section in plot.md
├── plot_<id>.provenance.json    # one per plot script
├── figures/<name>.png           # every output named in plot.md
├── index.html                   # self-contained deck, hand-edited from the template
├── serve.py                     # server from xiuqi-slide-deck; serves this folder, autosaves the editor
├── README.md                    # handoff: summary, changes, reproduce, open, verification
├── snapshots/                   # user-saved PDF snapshots of presented decks
└── verification/
    ├── latest.json              # latest full verification record
    └── <timestamp>/             # verification.json plus screenshots
```

For Google Slides the local results folder contains the briefs, handoff and
figure pipeline. HTML, the server, snapshots and HTML verification records
are local-deck outputs. For combined Google rendering, replace `--browser`
with `--google` in the default validation arguments. Verify the
native presentation separately through the connector.

Rules:

- Nothing else at the top level. No deck-builder scripts, notes files, baselines,
  or deck backups.
- For outline work, `slide.md` is the only outline name. Rename a legacy `slides.md` before
  continuing and note the rename in `README.md`. Never keep two outlines.
- Figures live in `figures/`. `plot.md` names each output by bare filename;
  scripts save to `figures/<name>`; `slide.md` references the bare filename.
- `render.sh` is the only machine-specific file. It resolves abstract data
  paths at run time, checks that they exist, and passes explicit arguments to
  `plot.py`; then it runs the validator. Start from
  [assets/render.sh](assets/render.sh). When creating or refreshing it, replace
  `{{PYTHON_COMMAND}}` with the workspace environment rule's Python command
  (shell-quote each argument) and `{{PRESENT_RESULTS_VALIDATOR}}` with the
  shell-quoted absolute path to this installed skill's
  [validator](scripts/validate_deck.py). For containers, mount the deck,
  inputs and required skills at their host paths. Refresh the renderer when
  the environment or installation moves.
- `serve.py` is an unmodified copy of the server bundled with `xiuqi-slide-deck`, shipped
  with every deck so the user can run `python serve.py` in the folder. Refresh it
  from the asset when updating a deck.
- `README.md` is the only handoff document. Start from
  [assets/README.md](assets/README.md) and keep its headings.
- `snapshots/` belongs to the user. It holds PDF exports of the deck as it was
  presented, named `YYYY-MM-DD_<label>.pdf`. Create the directory when setting
  up an HTML deck, but never write, rename, or delete files in it. Decks keep
  changing; snapshots record what an audience saw.
- The validator keeps the two newest `verification/` runs by default and
  refreshes `verification/latest.json`. Older runs are deleted.
- `scripts/validate_deck.py` enforces this layout and fails on stray files,
  missing or invalid [plot provenance](references/figures.md#plot-provenance),
  and missing, empty or incorrectly named figure references. Plot scripts
  require `render.sh`. Decks using only supplied figures can omit it.
  Pass `--no-layout` only while migrating an older folder, and finish the
  migration in the same task.

## Select the work

Infer the mode and whether to edit briefs or render artifacts from the request:

| Request | Work |
| --- | --- |
| Present results from a folder; create plots and slides | Update both briefs, generate figures, then build the deck |
| Plots only | Update `plot.md` as needed, generate `plot.py` and its figures |
| Slides only | Update `slide.md` as needed, build the deck using existing figures |
| Draft or edit either Markdown brief only | Save the requested brief edits and stop before rendering |
| Edit briefs and regenerate | Update the requested briefs, then regenerate affected artifacts within the requested mode |

Default to combined generation when the user asks to present a folder's results.
An explicit request to edit Markdown alone is brief-only. Clarify only when
the requested deliverable or a consequential scientific choice is unresolved.
In slides-only mode, record missing or stale figure dependencies and request
plot generation when needed; generating figures requires combined or plot scope.
Select validation explicitly from the request. Missing files never reduce the
default combined checks. Write the handoff before validating rendered work.

| Mode | Validation |
| --- | --- |
| Brief only | Review the requested Markdown for consistency, report open questions and stale outputs, then stop. Skip the handoff document and executable checks. |
| Plots only | Run `bash render.sh --plots-only` with any plot arguments after the flag. This runs the validator with `--plots-only <results-folder>`. Check the plot brief, scripts, provenance and outputs. Report any existing local or remote deck needing a rebuild. |
| Slides only | Pass `--slides-only` with the outline and the selected host flag. Check referenced figures and the deck. Leave plot generation and its metadata untouched. |
| Combined | Pass the outline and host flag without a partial mode. Validate both briefs, the deck and any plot pipeline. |

Use `--browser` for HTML browser checks and `--google` for local Google
evidence. HTML slides-only runs keep their own records and screenshots
under `verification-slides/`. Use its `latest.json` for that handoff.
Plots-only runs leave deck evidence untouched.

## Inspect the folder and settle the briefs

Establish the target directory from the request before writing. Inspect its
existing briefs, plotting scripts, deck, figures, and relevant evidence.
Resolve relative references
from this directory. Inspect related source folders only as needed for claims
and data provenance.

When editing the outline, use `slide.md`. If only a legacy `slides.md` exists, rename it.
If both exist, ask which is authoritative, then remove the other. Existing
Markdown need not match the templates.

For figure work, adapt [the plot brief](assets/plot.md) and read
[the figure guide](references/figures.md). When drafting or revising the outline, follow
[the outline drafting guide](references/outline.md). For deck assembly, use the
selected host's authoring skill.

`plot.md` owns data sources, transformations, scientific figure meaning, and
output filenames. `slide.md` owns slide order, titles, narrative, and placement
of those figures. Each generated figure used by a slide must be referenced by
its exact output filename. Cite underlying data or reports separately from the
image filename. External existing figures can be used with their provenance
without recreating them in `plot.md`.

In combined mode, collect slide figure needs into `plot.md` before coding.
Reuse a suitable existing figure across slides; add distinct outputs only when
the scientific comparison or requested presentation requires them. Preserve
figures requested independently of the deck. Resolve contradictory scientific
instructions with the user; infer ordinary layout and filename choices.

Apply user-requested changes to the authoritative brief before regenerating.
Synchronize renamed figures and changed claims across both briefs when within
the requested scope. For brief-only work, report affected generated artifacts
as needing regeneration. Keep unresolved evidence gaps explicit; use observed
data for results and distinguish hypotheses and planned work.

## Use domain skills when needed

The core workflow accepts ordinary folders, local data, and a suitable Python
environment selected from the project instructions or available dependencies.
Load these skills when the analysis calls for them:

- `/scope-modeling` when interpreting analysis scope
  ownership, specs, dependencies, or run evidence.
- `/xp-pipeline-tools` when
  generating pipeline wrappers. Resolve abstract data paths per the workspace
  data rule.

Let these skills own the domain conventions and tool/environment instructions.
Keep generated plotting code independent of path resolution: accept resolved
input paths as arguments. If a required domain skill is unavailable, report
that dependency for the affected work; ordinary presentation work can continue.
Deck assembly requires the selected host’s companion skill. Plot-only work can run independently.

## Delegate figure generation and slide assembly

The coordinating agent owns `plot.md`, `slide.md`, the output manifest, and
`plot.py`. Settle the requested brief changes before dispatch. Brief-only mode
ends with the briefs and does not spawn rendering workers.

For each requested plot, spawn one figure subagent. Run independent figures in
parallel within available concurrency. Give each worker:

- Its complete `##` plot section, inspected input schema and source paths,
  relevant evidence, environment, and any applicable domain-skill guidance.
- [references/figures.md](references/figures.md) and
  [assets/plot_template.py](assets/plot_template.py).
- Exclusive paths for `plot_<identifier>.py` and
  `plot_<identifier>.provenance.json` in the target folder, and its named
  figure outputs under `figures/`.
- The required command interface, including explicit input arguments, and
  required data checks and visual inspection.

Each worker writes and runs its independently runnable script, implements all
formats for its assigned plot, and returns commands, paths, provenance, checks,
and unresolved issues. Workers report necessary brief changes to the coordinator;
only the coordinator edits shared briefs and files. Follow the host's agent
and model-selection rules instead of hardcoding a provider or model here.
If subagents are unavailable, disclose the limitation and perform the same
bounded tasks sequentially.

Keep one reproducible `plot.py` entrypoint alongside the briefs. The coordinator
creates or updates it to invoke the per-plot scripts with the current Python
interpreter, explicit arguments, and paths anchored to its own directory.
Propagate failures. The coordinator also owns `render.sh`, which resolves data
paths and calls `plot.py`; document the `render.sh` command in `README.md`. Shared preparation may
be maintained by the coordinator in a separate local module before workers
start; workers treat that module as read-only. Existing monolithic scripts can
be split while preserving their supported inputs and outputs. Assign each
output to exactly one worker so parallel jobs cannot overwrite one another.

Review the returned scripts and figure checks, reconcile requested brief changes,
and run the integrated `plot.py` entrypoint. Check every final output against the
brief and each record against the [provenance schema](references/figures.md#plot-provenance).
Fix affected plots before slide assembly. Adapt the bundled plotting defaults
for explicit brief requirements or slide readability and record meaningful
changes per plot.

When the requested mode includes slides, spawn a slide-assembly subagent after
all required figures are verified. In slides-only mode, inspect existing figures
and their evidence first. Give the worker the selected outline, final figure
manifest and provenance, supporting evidence, and the selected authoring skill.
Pass the saved `Repo credit` preference from the workspace slide rule
along with the local output folder or existing Google presentation URL. For a
new Google deck, request creation and a verified URL in return. For either
Google operation, require native readback and figure checks. For local HTML, the worker follows xiuqi-slide-deck
for assembly and verification, using this skill’s validator entrypoint so the same
verification run includes results-folder checks. The worker owns the HTML and new verification records,
and reports proposed outline or figure changes to the coordinator. If a figure
needs revision, regenerate it only in combined mode and rebuild the embedded copy.

The coordinator checks that final slide claims and image selections agree with
the briefs and verified evidence, and reviews returned screenshots as available.
Regenerated images require rebuilding embedded copies in the self-contained
HTML. The `present-results-template-version` metadata tracks the bundled version.

## Verify and hand off

Brief-only completion requires saved, consistent briefs or explicitly marked
drafts with consequential open questions. End brief-only work here.
Plot completion requires a successful
run, every named output, and reported scientific and visual checks. Local deck
completion requires `index.html` and structural checks against the selected
outline using [scripts/validate_deck.py](scripts/validate_deck.py). Follow the
verification reference for browser checks, screenshots, and evidence records;
report unavailable checks accurately.

Adapt the handoff template to the selected mode. Return full paths
to changed briefs, `render.sh`, the plotting entrypoint and per-plot scripts,
final figures, deck, and current verification record as applicable, grouped by
output directory (or the owning analysis scope, if applicable). Report missing evidence,
assumptions affecting interpretation, and generated artifacts left stale by a
restricted mode. For a deck, include opening and navigation instructions from
the slide reference. Report which validation mode passed or failed. Never
claim a rendered result when only its brief or code was saved.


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
Adopt legacy artifacts when first used or revised. Keep figure inputs in their
provenance records beside the plotting scripts. Return the verified URL for
Google decks and disclose any incomplete connector checks.
