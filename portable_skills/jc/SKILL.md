---
name: jc
description: Prepare journal-club decks from research papers, explain main and supplementary figures, or refine speaker notes from rehearsals. Use for journal club (JC), close reading of a paper, or rehearsal edits for a paper presentation.
---

# Journal club

Use pasted excerpts, attachments or accessible links. If essential evidence
is missing, try to download the relevant paper or supplement yourself.
If you cannot retrieve it, explain what you need and ask the user to upload
that PDF. Include the direct PDF download link when available. Otherwise,
link to the article or supplement page if you can find it. If no link is
available, say so. Ask for a title or link if you cannot identify the source.

With text alone, explain supported findings and mark any panel details that
require visual inspection. Leave labeled spaces for missing images in a deck.

## Choose the deliverable

- When the user invokes JC with papers and gives no narrower request, create
  **one complete slide deck per paper**. A combined talk or a selected subset
  takes precedence when requested. Pause for user review only if asked.
- For new decks, honor the user's requested format. Otherwise, prefer a
  downloadable PowerPoint (.pptx) when you can reopen it and edit individual
  slides and their speaker notes without changing other slides. If that
  is not possible, prefer another format you can edit slide by slide,
  such as a ChatGPT Space presentation, when available.
- Do not convert presentations to PDF unless the user explicitly requests
  PDF conversion. This includes temporary files, previews, verification
  and final deliverables.
- Keep screenshots private unless the user explicitly asks for them. This
  applies to progress updates, previews and final replies, including inline
  images, attachments and links.
- For a reading question, answer it first. For a section summary, follow the
  paper's organization. Neither request implies a new deck.
- For rehearsal edits, locate the current slides by title and content before
  using slide numbers. Preserve approved visuals unless asked to change them.
  Separate takes, instructions and side questions. Answer asides in chat.
  If asked to wait, collect takes until the presenter requests edits.
  Track pending edits across turns and include each one when asked to save all.

## Read the evidence

Check the paper, captions, methods and relevant supplements together. For
each figure, identify the question, comparison, controls, axes, units, color
key and sample sizes where reported. Explain what the panels show, what the
authors infer and what the figure adds to the preceding evidence.

Trace each distinct plotted quantity from the observations to one value.
Distinguish biological replicates from repeated measurements within them.
For resampling, reconstruct one iteration. Identify the sampling unit and
pool, replacement rule, draw size and why it was chosen, what stays fixed
and what is recomputed. Check how repeated estimates produce the display.
Mark unreported steps as unknown.

Distinguish unique samples from augmented examples, a plotted subset from a
full evaluation, and prediction stride from output resolution. When describing
a model, check whether the authors reused an architecture or transferred
trained weights. Claim independent test data only when the methods establish it.

Verify figure numbers and panel letters against the source. If a supplement
or panel is missing, say which conclusion remains uncertain. Carry corrections
into both slides and notes.

## Coordinate presentation work

For each deck, inline draft or presentation edit, dispatch two distinct
subagents. You coordinate the work and handle user decisions. Only the
author edits the presentation. Only the reviewer can approve it.

Give both subagents the audience, request, scope, approved material,
accessible source evidence, format constraints and evidence checks above.
Include the current presentation and rehearsal instructions when relevant.
Send each subagent its own guide and any resources it needs.

1. Dispatch the [author](references/author.md) to create or edit the slides
   and notes. Wait for the complete saved deck or inline draft.
2. Dispatch a different [reviewer](references/reviewer.md) to inspect that
   version in presentation order. Supply the actual slides and notes, using
   a fresh readback if the reviewer cannot open the deck directly.
3. Relay all comments to the author. Return each revised version and the
   changed locations to the reviewer with the open comments. Repeat until
   the reviewer approves the version to deliver. Keep the thread private
   unless requested. Surface conflicts requiring user judgment and report
   out-of-scope issues separately.

If the host cannot run two distinct subagents, provide the best available
draft using the author guide. Check it against the reviewer guide and
disclose that independent review remains incomplete. Never count self-review as approval.

## Deliver

Check that the deliverable contains no review markup.
Return a working link or file for each deck. Report what you verified,
distinguishing saved content from rendered appearance, and identify any
checks you could not perform.

If deck creation or export fails, provide a slide-by-slide draft with panel
references and speaker notes, clearly identifying the export still needed.
If an edit fails, preserve the pending text and report what remains unsaved.
