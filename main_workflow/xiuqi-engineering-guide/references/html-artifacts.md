# Offline HTML artifacts

## Required behavior

1. Deliver a self-contained file. Open in Light every time, independently
   of app and browser preferences. Keep a visible, keyboard-accessible
   Light / Dark control at the top with a clear selected state and focus ring.
2. Change the theme in place. Keep filters, selections, edits, decisions
   and the active view intact. Save the Light default even while viewing Dark.
3. Keep text, controls, tables and figures readable in both themes.
   Pair color with labels, symbols or line patterns.

## Choose and embed the design

Resolve each design choice in order. Follow explicit user preferences,
preserve intentional styling in an existing artifact, then use the shared
defaults. Use your judgment for missing components or unavailable defaults.
A requested accent color, for example, leaves the other defaults in place.

The [offline example](../assets/html-example.html) is the source of the
defaults. Its Palette tab previews color changes and checks sample contrast.
Fill these two slots in the **output copy** before preview or delivery.

1. Replace `<!-- ARTIFACT_STYLES -->` with the complete
   `<style id="artifact-theme">` element from the example, or equivalent
   inline CSS. Define every color variable the template uses in both themes.
2. Replace `<!-- THEME_SWITCH -->` with the example's
   `<div class="artifact-theme">` radio group or a matching custom control.
   Keep it outside editable content. Exclude it from navigation shortcuts.
   The default CSS selects Dark from the checked radio using `:has()`.
3. For a new format, put the style in the head and the control in the
   header. When revising a finished file, update equivalent elements in
   place. Keep the example's palette editor and sample data out of deliveries.

## Layout defaults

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

## Palette defaults

1. Adjust colors by role in both palette rules. Use paper for the page,
   surface for raised content, ink and muted for text, wash for banners,
   accent for emphasis, amber for attention and red for errors. Use line for
   decorative dividers and stronger colors for control boundaries.
2. Apply the roles to dialogs, tables, SVG labels and arrowheads. Preserve
   scientific color encodings. Give fixed-color figures a compatible backing
   when transparent areas would hide labels. Avoid global inversion.

## Verify the delivered file

1. Check that both insertion markers are gone and all CSS variables resolve.
   Open offline with a dark browser preference. Confirm Light starts selected.
   Tab to the switch and use arrow keys. Check visible focus, selected states,
   links, table headers, figure labels and legends in both themes. Aim for
   at least 4.5:1 text contrast and 3:1 for large text and meaningful graphics
   and controls. The example checks sample pairs only.
2. Change a filter, selection, review decision or slide where available.
   Switch twice. Confirm the active view, edits and decisions survive without
   a reload. Save from Dark where supported and reopen in Light.
3. Inspect a narrow window and normal viewing size for clipped controls,
   overlapping labels and unreadable figures. Report any unverified behavior.
