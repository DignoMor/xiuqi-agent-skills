# Figure briefs and generation

## Writing plot.md

Locate the target directory and read any existing `plot.md`. For a new brief,
start from [`assets/plot.md`](../assets/plot.md); adapt or remove sections as needed.
Use one level-two (`##`) heading per plot, with all specifications for that
plot beneath it. Reserve level-two headings for plots; place purpose, data,
processing, appearance, and output specifications within each plot section.
Each section must be independently interpretable, including any processing
also used by other plots. Python code may still reuse shared preparation.
When revising an older brief, organize the affected specifications this way
while preserving their meaning.

For each plot, state its purpose, input sources and specific files, processing,
output filename, and plot instructions. Include field
mappings, filters, aggregation, normalization, units, labels, and category
order when they affect the meaning. Inspect available inputs when their schema
or values are needed to write these details accurately. Use supplied evidence
rather than invented data or results. Ask about unresolved choices that change
scientific meaning; infer routine presentation choices. When no output filename
is supplied, choose a descriptive filename from the figure's purpose and record
it in `plot.md`, using the output format defaults below. Ask about naming only
when it affects a downstream contract, conflicts with an existing output, or
has multiple consequential interpretations. Honor explicit filenames; refreshing
a figure already assigned that filename by the brief is not a naming conflict.

Resolve relative source paths from the directory containing `plot.md`. For
abstract data paths, follow the workspace data rule; record the portable
source reference in the brief.

Finish when `plot.md` is saved with an unambiguous output filename and enough
detail to implement each requested figure. If consequential details remain
unknown, mark them as open questions in the brief and report it as a draft.
Report the full path to `plot.md`; writing mode does not require `plot.py` or
figure files.

## Generating plots

### 1. Read the plot brief and data

Locate the requested `plot.md`. If it does not exist, follow the writing mode
first. If several candidates exist and the target cannot be inferred, ask
which one to use.

Read the brief and identify:

- Plot type and intended comparison.
- Data sources, relevant columns, and mappings to axes, groups, and panels.
- Filters, aggregation, normalization, units, and any statistical summaries.
- Axis labels, category order, legend entries, and annotations.
- Output filename for each figure, plus any requested dimensions or additional formats.

Accept ordinary Markdown; a rigid schema is unnecessary. Ask for missing
information that changes scientific meaning, such as ambiguous normalization.
For missing output filenames, apply the naming rule in Writing plot.md and
record the selected names in the brief before generation. Infer routine
presentation choices from the data and these defaults. Inspect the actual input
schema and values before implementing the plot; use supplied data rather than invented
examples. Reuse schema and value inspections performed while writing the figure
brief when the inputs and requested transformations remain unchanged. Inspect
again when inputs change or the brief requires information not yet checked.
Final figure verification in step 3 remains required.

Resolve relative input paths against the directory containing `plot.md`.
Accept externally resolved inputs through explicit script arguments. Follow the
project's applicable data-access instructions; keep machine-specific source
paths out of the script. Reuse schema inspections supplied by the coordinator
when they cover the assigned plot and inputs remain unchanged.

This step is complete when the data, transformations, plot types, and output
filenames are unambiguous for every requested figure.

### 2. Write the assigned figure script

Create or update the assigned `plot_<identifier>.py` alongside `plot.md`, with
its `plot_<identifier>.provenance.json` next to it. The coordinator owns the
aggregate `plot.py` entrypoint and `render.sh`. Use Matplotlib and make the
script runnable without notebook state. Anchor local inputs and outputs to
`Path(__file__).resolve().parent` so execution does not depend on the working
directory. Use a noninteractive backend for execution without a display.

Keep data loading, transformations, and plotting readable. Validate required
columns and nonempty plot data; make invalid denominators or incompatible
values explicit errors rather than silently producing misleading output.
Implement the assigned plot and every requested format for it. Treat other
workers’ outputs and shared briefs as read-only; report needed changes to the
coordinator.

#### Plot provenance

Write one UTF-8 JSON object beside each plot script. For example:

```json
{
  "inputs": [
    {
      "path": "analysis/results.tsv",
      "sha256": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"
    }
  ],
  "transformations": ["Exclude rows with missing survival times"],
  "outputs": ["survival.png"],
  "command": "python plot_survival.py --input analysis/results.tsv"
}
```

All four fields are required. Record at least one input with its source path
and actual SHA-256 digest (64 hexadecimal digits). List transformations in
order as nonblank strings, using an empty list when none were applied.
Include every output format as a bare filename under `figures/` (at least
one), and the full generating command as a nonblank string. The layout check
verifies structure and nonempty output files. It does not recompute hashes.

When migrating a legacy record, verify the original inputs and command
before converting it. Report missing evidence and regenerate the plot when
authorized. Preserve historical records until the replacement is verified.

#### Styling defaults

When generating plots, read [assets/plot_template.py](../assets/plot_template.py)
and copy its backend setup, Matplotlib settings, and palette into the assigned script
before creating figures. For existing scripts, update the corresponding block
without duplicating it. Honor overrides in the user request or figure brief.
Generated scripts must remain independently runnable: copy the defaults rather
than importing the skill asset at runtime.

- Prefer this general palette, keeping category colors consistent across
  panels. Choose usable contrast against the background; palette order need
  not determine category order. Use a suitable ordered or diverging color map
  when the data require one.
- Use 5-point text for bar annotations. Keep annotations legible; reposition
  or selectively omit crowded labels when the brief permits it.
- Retain bottom and left spines for Cartesian plots. Hide all spines and
  ticks on auxiliary axes used only for layout.
- Start with a 3 by 2 inch figure for a compact single plot. Adapt dimensions
  to the requested panels and label density, preserving the text sizes.
- Call `fig.tight_layout()` after adding plot elements. Reserve room for
  an external legend when needed.
- Prefer Portable Network Graphics (`.png`) output unless the user specifies
  otherwise. Save at 300 dots per inch using `fig.savefig(...)`. For requested
  vector formats, preserve vector text and geometry and embed TrueType fonts
  in Portable Document Format output. Close each figure after saving.

Use each name supplied in `plot.md` as an output filename under the `figures/`
directory beside `plot.md`; create the directory if needed. Append `.png` when
a name has no extension. Honor explicitly requested formats, such as `.pdf`.
Reject a name containing a directory component; outputs live only in `figures/`.

### 3. Run and verify

Run the assigned script using the project-selected Python environment with
the required dependencies. Capture failures and fix the
script until it runs successfully, or report the specific missing input or
dependency that prevents completion.

Confirm that this run created or refreshed every expected nonempty output at
the exact paths derived from `plot.md`. Open each figure for visual inspection;
render Portable Document Format previews if needed. Inspect labels, units,
category order, colors, legend placement, clipping, and annotation overlap.
Check plotted values against the input and requested transformations. Correct
discrepancies and rerun before declaring success. If visual inspection is
unavailable, state that limitation rather than claiming visual verification.

Return full paths to the assigned script, provenance record, and every final
figure to the coordinator, plus the
execution and inspection outcome. Mention any assumptions affecting the
interpretation. Completion requires the script and every named figure on disk;
drafting code alone does not complete this workflow.
