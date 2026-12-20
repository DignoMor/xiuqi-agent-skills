# Verification and updates

## Run checks

Run the skill's `scripts/validate_deck.py` with the selected `slide.md` as its
positional argument, using Python 3. Pass `--results-dir <output-folder>`
when using a temporary working outline. The script checks `index.html` and
creates a timestamped `verification/` subdirectory beside the deck. It copies the record to `verification/latest.json` and deletes
all but the newest two runs; `--keep N` changes the count and `--keep 0`
retains everything. `--output` selects a different, new directory inside
`verification/`; existing evidence directories are never overwritten.

Use `--browser` when the authoring environment has Playwright and Chromium.
Use the Python environment containing Playwright. If launching fails with a
missing executable, run `playwright install chromium` from that environment or
pass `--chromium-executable <path>` to an existing Chromium binary. Record the
command used. It
renders every slide through both direct-file and localhost HTTP loading at
1600 × 1000 and 800 × 600, exercises footer combinations and navigation, records
font fitting and overflow, and saves screenshots. An unavailable browser is a
failed requested check, never a visual pass. Structural-only runs explicitly
record browser checks as not run.

The structural parser accepts plain-text ATX slide titles, an optional opening
metadata block, Markdown comments, and fenced code blocks. It deliberately does
not implement a general Markdown renderer. Simplify unsupported outline syntax
with the user's agreement instead of silently changing its meaning.

Static rendering-dependency checks are conservative, not a JavaScript security
audit. Browser image decoding detects invalid embedded images that static checks
cannot. Automated checks do not establish scientific support or legible plot
labels; inspect the cited evidence and screenshots separately.

## Record review

`verification.json` records input paths and SHA-256 hashes for the outline,
complete self-contained deck, and validator, plus automated results, viewports,
slide numbers, visibility states, and screenshot paths. The complete deck hash
covers embedded figures, styles, and scripts. `visual_review.status` starts as
`pending` even when automated checks pass.

After inspecting screenshots, update `visual_review` with `status` (`passed`,
`failed`, or `partial`), the reviewed screenshot filenames, reviewer, timestamp,
and findings. Inspect every screenshot flagged by `review_required`; fitting
below 0.85 requires a readability decision rather than automatic acceptance.
Keep unresolved scientific evidence gaps in the handoff.

The bundled browser command reruns the entire deck. For bounded content edits,
other browser tooling may inspect affected slides only. Record its tool/version,
viewport sizes, inspected slides and visibility states, results, and screenshots
in the same evidence directory. For reused results, add entries to
`reused_results` naming the earlier record, covered slides, and why their content,
embedded assets, and shared rendering behavior are unchanged. A changed deck hash
requires that explicit comparison; an old record alone does not verify a new deck.
Shared layout, script, or template changes require a complete browser pass.

## Update existing decks

The bundled HTML declares `present-results-template-version` in a metadata element.
A missing version identifies a legacy or untracked template, not permission to
replace the deck. Before migration, compare the existing styles, script, and
content structure with the bundled template and describe consequential changes
in the working update. Use existing task authorization; ask only when a conflict
requires a new user choice.

For pre-v10 decks, add the theme control to the editor header and pair each
custom light color with a dark equivalent. Save in Dark and reopen the saved
HTML in Light. Confirm the original editor remains dark and on the same slide.

Preserve slide content, theme tokens, local styling, and custom behavior. Replace
only layout rules demonstrated to conflict with the required content structure
or verified rendering. Preserve the original in version control before
migration; backup copies are not allowed in the folder. Set the current template version only after required
structure and behavior are incorporated; document retained customizations in an
HTML authoring comment. Rerun structural and complete browser checks after a
migration, or report browser verification as unavailable.
