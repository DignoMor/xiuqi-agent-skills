# Native Google Slides

Use `google-slide-deck`. Give the worker the existing presentation URL
for revisions. For a new deck, request creation and a verified URL.

Keep briefs, the handoff and any figure pipeline locally. HTML, the server,
snapshots and HTML verification records belong only to local decks.

Use `--google` for local evidence. Verify the native presentation separately
through the connector. Require native readback and figure checks for both
creation and revision. Return the verified URL and disclose incomplete
connector checks.

Use the native title identification rules in `google-slide-deck` before
planning revisions. Compare the final readback with the pre-assembly working
outline, including slide count, titles, order and figure placement. Local
validation alone cannot verify remote slides.
