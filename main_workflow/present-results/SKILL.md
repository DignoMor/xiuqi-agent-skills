---
name: present-results
description: Create or revise a presentation of analysis results in a selected results folder. Use for a native Google Slides or offline HTML deck or its individual components, including the slide outline, figure brief, and reproducible presentation figures.
metadata:
  xiuqi-requires-html: "xiuqi-slide-deck"
  xiuqi-requires-google: "google-slide-deck"
  xiuqi-requires-scoped: "scope-modeling"
  xiuqi-requires-pipeline-wrappers: "xp-pipeline-tools"
---

# Present results

## Select the work

Infer the mode and whether to edit briefs or render artifacts from the request:

| Request | Work |
| --- | --- |
| Present results from a folder; create plots and slides | Prepare the plot brief and working outline, generate figures, then build the deck |
| Plots only | Update `plot.md` as needed, generate `plot.py` and its figures |
| Slides only | Prepare the working outline, build the deck using existing figures |
| Draft or edit either Markdown brief only | Save the requested brief edits and stop before rendering |
| Edit briefs and regenerate | Update the requested briefs, then regenerate affected artifacts within the requested mode |

Default to combined generation when the user asks to present a folder's results.
An explicit request to edit Markdown alone is brief-only. Clarify only when
the requested deliverable or a consequential scientific choice is unresolved.
In slides-only mode, record missing or stale figure dependencies and request
plot generation when needed; generating figures requires combined or plot scope.
Select validation explicitly from the request. Missing files never reduce the
default combined checks.

## Locate the work

For scoped analyses, follow [scoped presentations](references/scoped.md)
to locate the workspace files and registered deck before editing in any
mode. Otherwise use the user-selected results folder.

Establish the target directory from the request before writing. Inspect its
existing briefs, plotting scripts, deck, figures, and relevant evidence.
Resolve relative references
from this directory. Inspect related source folders only as needed for claims
and data provenance.

For slides-only and combined generation, honor the explicit destination
or workspace slide preference in `.xiuqi-agent-skills/doc/slides.md`. If neither
exists, keep the existing deck's host or ask. Check the registered locator
for scoped decks. Read the selected guide before assembly and pass it to
the worker. Assembly requires the corresponding companion skill.

- [Local HTML](references/html.md) uses `xiuqi-slide-deck`.
- [Native Google Slides](references/google.md) uses `google-slide-deck`.

Plot-only and brief-only work skips host selection.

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
If a required domain skill is unavailable, report the dependency for the
affected work. Ordinary presentation work can continue independently.

## Settle the briefs

The coordinator owns the output manifest, plot brief and working outline.
For revisions, read the current deck before planning changes, including
when drafting an outline from it. Follow the host guide for readback.
Use its live titles, order, content and figure placement as the starting
point. If unavailable, report the gap and defer dependent edits.

Keep a working outline for assembly and verification. Save `slide.md` in
the results folder only for requested outline delivery, edits or review.
For pre-assembly review, wait for approval before building. Otherwise use
a temporary directory outside the results folder for the working `slide.md`
and clean it up after verification. Preserve existing drafts, including
legacy `slides.md`. See [outline reconciliation](references/outline.md).

For figure work, adapt [the plot brief](assets/plot.md) and read
[the figure guide](references/figures.md). When drafting or revising the outline, follow
[the outline drafting guide](references/outline.md).

`plot.md` owns data sources, transformations, scientific figure meaning, and
output filenames. The working outline records planned slide order, titles, narrative, and placement
of those figures. Each generated figure used by a slide must be referenced by
a separate `Figure: filename.png` line using its exact output filename. Cite underlying data or reports separately from the
image filename. External existing figures can be used with their provenance
without recreating them in `plot.md`.
Use bare filenames in both briefs. Scripts save outputs under `figures/`.

In combined mode, collect slide figure needs into `plot.md` before coding.
Reuse a suitable existing figure across slides; add distinct outputs only when
the scientific comparison or requested presentation requires them. Preserve
figures requested independently of the deck. Resolve contradictory scientific
instructions with the user; infer ordinary layout and filename choices.

Apply requested changes to the working outline or plot brief before regenerating.
Synchronize renamed figures and changed claims across both briefs when within
the requested scope. For brief-only work, report affected generated artifacts
as needing regeneration. Keep unresolved evidence gaps explicit; use observed
data for results and distinguish hypotheses and planned work.

**Brief only** — Review the requested Markdown for consistency. Save consistent
briefs or explicitly marked drafts with consequential open questions. Report
full paths, open questions, evidence gaps and stale outputs. For scoped work,
[save reviewed briefs](references/scoped.md#save-verified-materials) and
[register verified briefs](references/scoped.md#register-verified-deliverables).
Stop here. Skip rendering workers, the handoff document and executable checks.

## Coordinate rendering

Follow the host's agent and model-selection rules. If subagents are
unavailable, disclose the limitation and perform the same bounded tasks
sequentially. Workers report proposed brief changes to the coordinator.

**Plots only or combined** — Follow [plotting orchestration](references/plotting.md)
to dispatch one worker per requested plot, integrate scripts and verify
figures and provenance before assembly. Keep figure inputs in provenance
records beside the scripts.

**Slides only** — Inspect existing figures and their evidence. Leave plot
scripts, outputs and metadata untouched.

**Slides only or combined** — Once required figures are verified, spawn one
slide-assembly subagent. Supply the settled working outline, output folder, final figure manifest and
provenance, supporting evidence, selected authoring skill, destination and
saved `Repo credit` preference from the workspace slide rule. Have the
worker report proposed outline or figure changes. If figures need revision,
regenerate only in combined mode and rebuild embedded copies.

Compare the finished deck against the plan settled before assembly. Never
regenerate expected titles from the finished deck. Reconcile any approved
plan changes before rebuilding. The coordinator checks that final slide claims and image selections agree with
the briefs and verified evidence, and reviews returned screenshots as available.

## Verify and hand off

Before validating rendered work, write the sole handoff document
`README.md` from [the template](assets/README.md). Keep its headings and
adapt the contents to the mode.

Use [the validator](scripts/validate_deck.py). For deck checks pass the working
`slide.md` path and `--results-dir <results-folder>`. Keep only permitted outputs
at the top level. Exclude deck-builder scripts, notes files, baselines and
deck backups. Check for stray files, missing or invalid
[provenance](references/figures.md#plot-provenance) and missing, empty or
incorrectly named figure references. Plot scripts require `render.sh`.
Decks using only supplied figures can omit it. Use `--no-layout` only for
legacy migration and complete migration in the same task.

| Mode | Validation |
| --- | --- |
| Plots only | Run `bash render.sh --plots-only` with any plot arguments after the flag. This runs the validator with `--plots-only <results-folder>`. Check the plot brief, scripts, provenance and outputs. Leave deck evidence untouched. Report any existing local or remote deck needing a rebuild. |
| Slides only | Pass `--slides-only` with the outline and the selected host flag. Check referenced figures and the deck. Leave plot generation and its metadata untouched. |
| Combined | Pass the outline and host flag without a partial mode. Validate the plot brief and working outline, the deck and any plot pipeline. |

Plot completion requires a successful run, every named output and reported
scientific and visual checks. For decks, complete the selected host guide's
verification and report unavailable checks. For scoped work,
[save and check affected materials](references/scoped.md#save-verified-materials)
before [registering verified deliverables](references/scoped.md#register-verified-deliverables).

Return full paths to changed briefs, `render.sh`, the plotting entrypoint and per-plot scripts,
final figures, deck, and current verification record as applicable, grouped by
output directory (or the owning analysis scope, if applicable). Report missing evidence,
assumptions affecting interpretation, and generated artifacts left stale by a
restricted mode. For a deck, include opening and navigation instructions from
the selected authoring skill. Report which validation mode passed or failed. Never
claim a rendered result when only its brief or code was saved.
