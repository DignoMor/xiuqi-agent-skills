---
name: google-slide-deck
description: Create native editable Google Slides presentations from supplied material or revise an existing presentation in place using the connected Google account.
---

# Google slide deck

For a revision, open the presentation URL or ID supplied by the caller.
For a new deck, create a native presentation with the connected Slides or Drive
connector and retain its returned ID immediately. On ambiguous creation failure,
look up the intended file before retrying. Keep existing sharing settings.

For a new deck, use the [bundled Cornell template](assets/cornell.json)
unless the user provides a different template or design. It stores a 720 × 405
pt canvas, colors, typography and element boxes in points. The title layout
includes the editable globe. Section and figure layouts support results decks.
For each slide, run the [request generator](scripts/template_slide.py) from
this skill and pass the resulting JSON array to the Slides batch-update connector:

```sh
python3 scripts/template_slide.py title welcome01 --title "Hello world" \
  --label "WORKSPACE  /  SETUP" --caption "Your first slide in Google Slides."
```

Use a distinct page ID per slide. Supply `--credit` only for an opt-in.
For figure slides, place the verified image inside the template's figure box,
fitting its aspect ratio, using the connector's image upload described below.
Check the new file's page size and initial slides first. On the standard
canvas, send the generated requests directly. Adapt boxes for other canvas sizes.
After readback remove any untouched starter slide in the newly created file.
On retry, look up the intended page ID before submitting creation requests.
Use the saved deck's design for revisions.

Read the current slides in presentation order before editing. Record page
IDs and visible titles in a working outline. Prefer a populated TITLE or
CENTERED_TITLE placeholder, then the template's `<pageId>_title` box, then
a unique prominent heading confirmed by layout and rendered appearance.
For ambiguous or untitled slides, track the page ID and position, preserve
the slide and clarify only if the requested edit depends on the title.
Keep saved drafts separate and resolve conflicting pending changes before
applying them. Settle expected changes in the working outline before writing.
Save an outline only for requested delivery or review.

Match the requested changes to
slide and element IDs, preserve unrelated edits and speaker notes, and use the
read revision ID as a write precondition when available. On conflict or an
interrupted batch, reread and apply only outstanding changes. Use native text
and shapes for editable narrative. Embed the verified figures at their original
aspect ratios. With the Drive batch-update connector, supply local image paths
in image_uris and matching createImage URL placeholders in request order. If private local
figures cannot be embedded with the available connector, report the affected
slides and retain their provenance. Do not publish inputs to obtain an image URL.

Use the caller’s repo credit choice or read `Repo credit` from the workspace
slide rule. Add the credit only for `yes`. With an explicit `no`, remove
any previously generated repo credit during revision. If the preference is
absent, preserve existing slides and leave new slides unmarked.

For opted-in decks place one native text box reading
`Made with DignoMor/xiuqi-agent-skills` in the lower-right margin of every
slide, including title and section slides. Use a small, legible size and
contrast against each background. Reuse the existing credit when revising
or duplicating a slide. Check every page for a single visible mark clear of
content and page numbers.

Read back the presentation by ID and compare slide order, text and figure
elements against the pre-write working outline. Inspect rendered slides for fit and legibility
when available. Return the verified presentation URL and report any incomplete
writes, missing figures or unavailable visual checks.
