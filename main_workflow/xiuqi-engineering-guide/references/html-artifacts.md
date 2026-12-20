# Offline HTML artifacts

Use the [working report](../assets/html-example.html) as the design reference.
Open its Palette tab to try changes and check contrast. The palette editor,
transit illustration and sample decisions belong to the example.

## Compose the page

1. Put the artifact type and Light / Dark control in the top row. Follow
   with a tinted banner containing a descriptive title and one line of context
   such as scope, date or sample size. Use a short label, a large serif title
   and system sans-serif body text. Reserve decoration for meaningful context.
2. For peer sections, place a single row of tabs under the banner. Keep
   labels short, underline the active tab and connect each tab to its panel.
   Support arrow keys, Home and End. For sequential decks, keep slide
   navigation and use the existing toolbar and title slide for the same roles.
3. Lead with the finding. Prefer numbered lists for findings, options and
   steps so readers can refer to an item by number. Keep established status
   and tree structures. Pair each claim with its evidence, label units and
   denominators, and align comparable values. Stack columns on narrow screens
   and confine scrolling to wide tables and diagrams.

## Apply the palette

1. Start with the producer's bundled template. For a new format, copy the
   example's `artifact-theme` style and radio group inline. Keep everything
   usable offline. Light is checked in the markup. Native radio selection
   changes CSS only, independently of browser preferences. Keep the switch
   outside editable content and exclude it from slide navigation shortcuts.
2. Change colors by role in the two palette rules together. Use paper for
   the page, surface for raised content, ink and muted for text, wash for
   banners, accent for emphasis, amber for attention and red for errors.
   Use line for decorative dividers and stronger colors for control boundaries.
   Pair color with labels, symbols or line patterns.
3. Apply the roles to controls, dialogs, tables, SVG labels and arrowheads.
   Preserve scientific color encodings. Give fixed-color figures a compatible
   backing when transparent areas would hide labels. Avoid global inversion.
   When revising a custom artifact, retain its identity and supply missing
   theme counterparts.

## Verify the delivered file

1. Open offline with a dark browser preference. Confirm Light starts selected.
   Tab to the switch and use arrow keys. Check visible focus, selected states,
   links, table headers, figure labels and legends in both themes. Aim for
   at least 4.5:1 text contrast and 3:1 for large text and meaningful graphics
   and controls. The example checks sample pairs only.
2. Change a filter, selection, review decision or slide where available.
   Switch twice. Confirm the active view, edits and decisions survive without
   a reload. Save from Dark where supported and reopen in Light.
3. Inspect a narrow window and normal viewing size for clipped controls,
   overlapping labels and unreadable figures. Report any unverified behavior.
