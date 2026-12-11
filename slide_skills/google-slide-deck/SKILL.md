---
name: google-slide-deck
description: Create native editable Google Slides presentations from supplied material or revise an existing presentation in place using the connected Google account.
---

# Google slide deck

Resolve the destination from the supplied URL or the owning scope's artifact lock.
For a new deck, create a native presentation with the connected Slides or Drive
connector and retain its returned ID immediately. On ambiguous creation failure,
look up the intended file before retrying. Keep existing sharing settings.

Read an existing presentation before editing. Match the requested changes to
slide and element IDs, preserve unrelated edits and speaker notes, and use the
read revision ID as a write precondition when available. On conflict or an
interrupted batch, reread and apply only outstanding changes. Use native text
and shapes for editable narrative. Embed the verified figures at their original
aspect ratios. With the Drive batch-update connector, supply local image paths
in image_uris and matching createImage URL placeholders in request order. If private local
figures cannot be embedded with the available connector, report the affected
slides and retain their provenance. Do not publish inputs to obtain an image URL.

Read back the presentation by ID and compare slide order, text and figure
elements against the outline. Inspect rendered slides for fit and legibility
when available. Return the verified presentation URL and report any incomplete
writes, missing figures or unavailable visual checks.
