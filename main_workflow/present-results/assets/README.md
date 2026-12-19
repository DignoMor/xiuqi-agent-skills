# [Results title]

## Summary

[What this folder presents, the owning scope or source folders, and the date
of the latest regeneration. State what changed since the previous version.]

## Changed artifacts

- [Full path of each brief, script, figure, deck, or record changed in this run]

## Reproduce

[For repeatable figure generation, use the command below.
For slides only, describe how to rebuild using supplied figures. Omit
inapplicable commands and opening instructions.]

If the workspace data rule resolves paths through a tool, activate that
tool's environment first. Then run:

```bash
bash [full path]/render.sh --plots-only
```

`render.sh` resolves input paths at run time, runs `plot.py`, and runs the
bundled plot checks. Rebuild slides separately to refresh embedded figures. Per-plot provenance records sit beside their scripts.

## Open

Open `index.html` directly in a browser, or run
`python serve.py` (default port 7676, change with `--port`) in this directory and open
`http://localhost:7676/index.html` (edits then autosave to `index.html`). Export
PPTX downloads a PowerPoint copy. Navigate with
arrow keys, Space, Home/End, or the Previous/Next buttons.

## Snapshots

[PDF exports in `snapshots/`, one line each: date, audience, and what differed
from the current deck. Write "None yet." when the folder is empty.]

## Verification

[Name the mode. For HTML use `verification/latest.json` for combined runs or
`verification-slides/latest.json` for slides only. For plots only, report
output and provenance checks and any stale decks. State which structural and browser
checks ran, which were reused and why, the visual review status, and any
checks that could not be performed.]

## Open questions

[Missing evidence, assumptions affecting interpretation, and artifacts left
stale by a restricted mode. Write "None." when there are none.]
