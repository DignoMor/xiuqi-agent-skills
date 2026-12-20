# Local HTML decks

Give the worker the local output folder. The worker follows
`xiuqi-slide-deck` for assembly and verification and owns the HTML and
new verification records. Rebuild embedded copies when figures change.
The `present-results-template-version` metadata tracks the bundled version.

## Combined HTML layout

```
<results folder>/
├── plot.md                      # figure brief, one ## section per plot
├── slide.md                     # optional requested outline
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

For slides-only work, use existing figures and leave plot metadata untouched.
Decks using only supplied figures can omit the plot pipeline.

- `serve.py` is an unmodified copy of the server bundled with `xiuqi-slide-deck`, shipped
  with every deck so the user can run `python serve.py` in the folder. Refresh it
  from the asset when updating a deck.
- `snapshots/` belongs to the user. It holds PDF exports of the deck as it was
  presented, named `YYYY-MM-DD_<label>.pdf`. Create the directory when setting
  up an HTML deck, but never write, rename, or delete files in it. Decks keep
  changing; snapshots record what an audience saw.
- The validator keeps the two newest `verification/` runs by default and
  refreshes `verification/latest.json`. Older runs are deleted.

## Verification

Use this skill's [validator](../scripts/validate_deck.py) with `--browser`
so the same run includes results-folder checks. Require `index.html` and
structural checks against the selected outline. Follow the verification
guide in `xiuqi-slide-deck` for browser checks, screenshots and evidence.
For slides-only runs, keep records and screenshots under
`verification-slides/` and use its `latest.json` for the handoff.

For revisions, read `main > section.slide` in document order. Use the direct
`h1` for title and section slides and `h2` for content slides. Inspect the
current body and embedded visuals before matching them to local figures.
