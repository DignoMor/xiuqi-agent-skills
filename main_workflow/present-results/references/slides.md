# Slide authoring and generation

## Establish scope and context

Before drafting content, establish the output directory containing `slide.md`
and `index.html`, the deck's audience, and its purpose from the request and
available context.

Use supplied reports, data, and relevant project documentation to support
claims. When claims depend on analysis scope ownership, contracts, dependencies,
or run evidence, use the conditional domain skills named in `../SKILL.md`.
Read only the related PLANs and local script API contracts needed for the presentation.
For ordinary presentations, work directly from the supplied content and
established audience and purpose.

Keep planned work distinct from observed results. Surface missing plans,
contradictory contracts, and unresolved context that affect slide claims. This
context step supports the presentation; creating or revising analysis plans
requires a corresponding user request.

## Collect the outline and evidence

Read the user-selected `slide.md`, or the one in the requested output directory.
If several files are plausible, ask which to use. If absent, draft one from the
settled conversation; ask for the topic, audience, or source material only when
those missing details prevent useful content creation.

An optional opening `---` metadata block holds deck-wide `audience`, `purpose`,
`presenter`, and `date` fields. Keep slide-specific instructions beneath their
heading. Use plain-text titles and explicit ATX headings (`#`, `##`, `###`);
Setext headings are unsupported. The metadata is an authoring input only.

Interpret heading levels as follows:

- Each level-one heading creates a title slide.
- Each level-two heading creates a section-header slide.
- Each level-three heading (`###`) creates a normal content slide.
- Each slide's title is its heading text. Everything beneath that heading,
  until the next level-one, level-two, or level-three heading, is instruction
  for that slide. Apply it when composing the slide; it is not automatically
  visible slide text. Bullet points have no special meaning and are simply
  part of these instructions, as are paragraphs and deeper headings.
  If instructions appear before the first slide heading, ask which slide they
  should govern.
- Blank lines and Markdown comments create no slides. Ignore heading-like text
  inside fenced code blocks. Ask about unsupported structural constructs rather
  than silently interpreting them as new slides.

Preserve outline order and titles. Do not add, split, merge, or remove slides
without updating the outline within the user's requested scope. When a content slide is
too dense, condense its visible content and retain detail in HTML comments.

Example outline:

```markdown
---
audience: lab meeting
purpose: Present the current evidence and next decisions
---
# Experiment update
## Results
### Library quality passes the planned checks
Show the QC figure and explain the acceptance criteria.
- Source: supplied QC report and its figure.
### The treatment effect remains uncertain
Explain uncertainty using the supplied analysis.
## Next steps
### Repeat the limiting measurement
```

This example produces six slides. Gather the information needed for each slide
from the conversation and relevant local reports, figures, or analysis files.
Use primary sources when external research is needed. Distinguish supported
results from hypotheses; request missing evidence or label it as unavailable.
Keep source links or local file references with the claims they support (in a figure caption, body text, or speaker notes). Never
invent measurements or use illustrative graphics as experimental results.

## Resolve figure references

Use the figure filenames recorded in the selected outline; each resolves to
`figures/<name>` beside `slide.md`. Follow the mode and
figure synchronization rules in `../SKILL.md` for missing or changed figures.
Use the delegated figure workflow in `../SKILL.md`; report missing or changed
figure needs to the coordinator before assembly.
Inspect generated figures before embedding them, and check readability again
inside the deck at both verification viewports and all footer visibility states.
Cite the underlying evidence near each claim.

## Build with the fixed template

Set the output path to `index.html` in the directory containing the selected
`slide.md`. For a new deck, copy `assets/index.html` to that exact output path
and edit the copy; also copy `assets/serve.py` beside it unmodified. For an existing deck, preserve its local template edits and
write the revised deck to that same output path. Read
[references/verification.md](verification.md) for the versioned update
policy before migrating an existing deck. An older `slides.html` may be
read as input, but it must be removed once `index.html` replaces it; the fixed
folder layout in `../SKILL.md` allows no second deck file or backup copy.

Replace the example slide elements inside `main` with
one `section.slide` per outline entry, using `title`, `section`, or `content`
classes. Set the document title and write the gathered content into ordinary HTML.
Escape literal text and attribute values appropriately.

Read the template's authoring comments before editing. Its CSS, example markup,
and JavaScript own the design and behavior: palette, typography, canvas, content
regions, font fitting, navigation, and footer toggles. Reuse those structures;
change the design when requested by the user. Body content can use prose, lists,
tables, inline SVG, or images.

When updating an older deck, migrate content slides to the documented structure
using the update policy; preserve local design-token and behavior edits unless they
conflict with the requested result. Condense content flagged by the template's
overflow detection and retain
extra detail in HTML comments. Use one `<!-- Speaker notes: ... -->` comment
inside each slide for supporting detail and presenter guidance; escape comment
content so it contains no `--` sequence. These notes are source-only, with no
presenter interface.

Use inline CSS and plain JavaScript, system fonts, and embedded images/SVG so the
delivered HTML is self-contained. No packages, CDNs, remote fonts, runtime fetch,
module imports, or build step. Source hyperlinks may point outward; rendering
must not depend on network access. The outline is an authoring input, not a file
the browser loads at runtime; outline edits require updating the HTML.

## Verify and deliver

Verify that the completed deck exists at the selected outline directory's
`index.html` and link to that file in the handoff.

Read [references/verification.md](verification.md) and run the bundled
[scripts/validate_deck.py](../scripts/validate_deck.py) on the selected outline.
It writes a new verification record on every run. Structural checks require only
Python's standard library; `--browser` uses an already available Playwright and
Chromium installation. Authoring dependencies do not belong in the delivered HTML.

Check that slide types, titles, counts, and order match every structural entry
in `slide.md`, all content is supported, and no external rendering dependencies
remain. Run these structural checks across the complete deck on every revision.

If browser tooling is available, select visual checks by the change:

- For a new deck, template or shared layout changes, or a deck without prior
  verification evidence, inspect every slide at a desktop and a smaller viewport.
- For content edits to a previously verified deck, inspect affected slides at
  both viewports. Include every slide using a changed shared asset; expand to
  the whole deck when the effects cannot be bounded. Reuse earlier verification
  only for unchanged content and rendering behavior.
- Check keyboard/buttons and direct-file and HTTP loading for new or previously
  unverified decks, and recheck them when navigation, loading behavior, the
  template, or shared assets change.

For each slide selected for inspection, wait for fonts and images to finish
loading, reveal the slide, and measure its heading, body, and caption. Require non-overlapping
content regions, descendants contained within their allotted regions, and no
scroll-size overflow or text clipped by the slide's `overflow: hidden`. Inspect
screenshots too, including labels inside embedded plots that DOM measurements
cannot check. Check navigation at narrow
widths. Review any slide with `data-fit` below `0.85` even if it passes overflow
checks. Exercise a wrapped heading and a long caption
when changing the template. Fix overflow by shortening content or resizing its
figure within the template; keep text readable rather than shrinking it until it
fits. Report which checks were run and which prior results were reused. Report
any browser checks that could not be performed, and do not describe an unrendered
deck as visually verified.

Record the handoff in `README.md`, return links to the outline and deck, state
any missing evidence, and explain:

- Open `index.html` directly in a browser to view or edit; Save then downloads a copy.
- To autosave edits into the folder, run `python serve.py [--port N]` in the
  results folder and open `http://localhost:7676/index.html`. `serve.py` serves
  its own folder and lets the page overwrite `index.html` and `slide.md` (no other file).
- `index.html` is also a slide editor: click slide text to edit and use the toolbar
  and slide rail to add, duplicate, reorder, or delete slides. Save (Ctrl/Cmd+S)
  writes immediately; edits also autosave when served by `serve.py`.
  Edit slide.md opens a full-screen workspace: the outline editor on the left (Vim
  keys optional via the Vim button: modes, motions, d/c/y operators, p, u, `/`, `:w`,
  `:q`) and slide.md rendered as Markdown on the right, split by a draggable divider.
  It autosaves `slide.md` through `serve.py`. The outline instructs the author;
  changing it does not change the slides, so revise the deck from it afterward.
  Without `serve.py` the workspace is unavailable.
- Export PPTX downloads an editable `.pptx` built in the browser (text, tables,
  fills; images and SVG as PNG). Speaker notes are not exported.
- ▶ Present runs the deck full screen; Esc exits.
- Use arrow keys, Space, Home/End, or the Previous/Next buttons to navigate.
- Edit the HTML content and CSS variables directly; use `slide.md` to control
  the outline on subsequent revisions.
- To keep a record of a presented deck, print it to PDF from the browser and
  save it as `snapshots/YYYY-MM-DD_<label>.pdf`. The skill never modifies
  `snapshots/`.
