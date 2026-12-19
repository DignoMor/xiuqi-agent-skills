# Coordinate figure generation

The coordinator owns `plot.py` and `render.sh`.
Assign each output to exactly one worker. Before dispatch, the coordinator
may prepare a shared module that workers treat as read-only. Preserve
supported inputs and outputs when splitting monolithic scripts.

## Dispatch workers

For each requested plot, spawn one figure subagent. Run independent figures in
parallel within available concurrency. Give each worker:

- Its complete `##` plot section, inspected input schema and source paths,
  relevant evidence, environment, and any applicable domain-skill guidance.
- [references/figures.md](figures.md) and
  [assets/plot_template.py](../assets/plot_template.py).
- Exclusive paths for `plot_<identifier>.py` and
  `plot_<identifier>.provenance.json` in the target folder, and its named
  figure outputs under `figures/`.
- The required command interface, including explicit input arguments, and
  required data checks and visual inspection.

Each worker writes and runs its independently runnable script, implements all
formats for its assigned plot, and returns commands, paths, provenance, checks,
and unresolved issues.
Only the coordinator edits shared files.

## Integrate and inspect

Keep one reproducible `plot.py` entrypoint alongside the briefs. The coordinator
creates or updates it to invoke the per-plot scripts with the current Python
interpreter, explicit arguments, and paths anchored to its own directory.
Propagate failures. Keep plotting code independent of path resolution.

Review the returned scripts and figure checks, reconcile requested brief changes,
and run the integrated `plot.py` entrypoint. Check every final output against the
brief and each record against the [provenance schema](figures.md#plot-provenance).
Fix affected plots before slide assembly. Adapt the bundled plotting defaults
for explicit brief requirements or slide readability and record meaningful
changes per plot.

## Prepare the renderer

Document the `render.sh` command in the handoff.

`render.sh` is the only machine-specific file. It resolves abstract data
paths at run time, checks that they exist, and passes explicit arguments to
`plot.py`; then it runs the validator. Start from
[assets/render.sh](../assets/render.sh). When creating or refreshing it, replace
`{{PYTHON_COMMAND}}` with the workspace environment rule's Python command
(shell-quote each argument) and `{{PRESENT_RESULTS_VALIDATOR}}` with the
shell-quoted absolute path to this installed skill's
[validator](../scripts/validate_deck.py). For containers, mount the deck,
inputs and required skills at their host paths. Refresh the renderer when
the environment or installation moves.

For combined Google rendering, replace `--browser` with `--google` in the
default validation arguments. Keep the plots-only branch intact.

Use `bash render.sh --plots-only` for repeatable figure regeneration.
For combined validation after assembly, use
`bash render.sh --outline <working-slide.md-path>` before any plot arguments.
Refresh older renderers that implicitly select a neighboring outline when
updating the plot pipeline. Recheck embedded figures after rerunning plots.
