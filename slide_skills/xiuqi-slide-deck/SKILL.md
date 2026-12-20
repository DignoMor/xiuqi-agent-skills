---
name: xiuqi-slide-deck
description: Draft or revise a slide outline or build an editable, offline HTML presentation from supplied material and existing visuals.
metadata:
  xiuqi-optional-html: "xiuqi-engineering-guide"
---

# Xiuqi Slide Deck

Establish the audience, purpose, source material, and output folder from the request.
Use [the slide authoring guide](references/slides.md) for outline structure,
content, template behavior, and delivery. Start a new outline from
[the outline template](assets/slide.md). For an outline-only request, deliver
the outline and identify any unresolved content decisions. For deck work,
save an outline only for requested delivery or review. Otherwise keep the
working `slide.md` in a temporary directory through verification, then remove
the temporary copy. Use the coordinator's working outline when supplied.

For a rendered deck, use the HTML guidance in `/xiuqi-engineering-guide` when
available. Edit the [HTML template](assets/index.html) or the existing deck
in place and include the [local editor server](assets/serve.py). Embed
supplied figures and cite their sources. When a claim needs a missing or
revised figure, describe the comparison needed to the requester or results
coordinator. Preserve user-saved PDF snapshots across revisions.

Use the caller’s repo credit choice or read `Repo credit` from the workspace
slide rule. Add the credit only for `yes`. With an explicit `no`, remove
any previously generated repo credit during revision. If the preference is
absent, preserve existing slides and leave new slides unmarked.

For opted-in decks set `data-repo-credit="yes"` on the template's `main`
element; remove the attribute for an explicit opt-out. The template places
one credit in the lower-right margin on every slide. When updating older
HTML, carry over the credit rendering and export support from the template.
Check the mark remains legible and clear of slide content.

Run the [deck validator](scripts/validate_deck.py) against the outline and
follow the [verification guide](references/verification.md) for browser checks
and visual review. Deliver the deck, any requested outline, verification results, and opening
instructions. When called by a results coordinator, return these details to
the coordinator for the combined handoff.
