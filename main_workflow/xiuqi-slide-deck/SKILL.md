---
name: xiuqi-slide-deck
description: Draft or revise a slide outline or build an editable, offline HTML presentation from supplied material and existing visuals.
---

# Xiuqi Slide Deck

Establish the audience, purpose, source material, and output folder from the request.
Use [the slide authoring guide](references/slides.md) for outline structure,
content, template behavior, and delivery. Start a new outline from
[the outline template](assets/slide.md). For an outline-only request, deliver
the outline and identify any unresolved content decisions.

For a rendered deck, edit the [HTML template](assets/index.html) or the existing
deck in place and include the [local editor server](assets/serve.py). Embed
supplied figures and cite their sources. When a claim needs a missing or
revised figure, describe the comparison needed to the requester or results
coordinator. Preserve user-saved PDF snapshots across revisions.

Run the [deck validator](scripts/validate_deck.py) against the outline and
follow the [verification guide](references/verification.md) for browser checks
and visual review. Deliver the deck, outline, verification results, and opening
instructions. When called by a results coordinator, return these details to
the coordinator for the combined handoff.
