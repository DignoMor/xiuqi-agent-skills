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
  takes precedence when requested. Pause for review only if asked.
- For new decks, honor the user's requested format. Otherwise, prefer a
  downloadable PowerPoint (.pptx) when you can reopen it and edit individual
  slides and their speaker notes without changing other slides. If that
  is not possible, prefer another format you can edit slide by slide,
  such as a ChatGPT Space presentation, when available.
- Do not convert presentations to PDF unless the user explicitly requests
  PDF conversion. This includes temporary files, previews, verification
  and final deliverables.
- For a reading question, answer it first. For a section summary, follow the
  paper's organization. Neither request implies a new deck.
- For rehearsal edits, locate the current slides by title and content before
  using slide numbers. Preserve approved visuals unless asked to change them.

## Read the evidence

Check the paper, captions, methods and relevant supplements together. For
each figure, identify the question, comparison, controls, axes, units, color
key and sample sizes where reported. Explain what the panels show, what the
authors infer and what the figure adds to the preceding evidence.

Check the unit being counted or measured. For example, distinguish unique
samples from augmented examples, a plotted subset from a full evaluation,
and prediction stride from output resolution. When describing a model,
check whether the authors reused an architecture or transferred trained
weights. Claim independent test data only when the methods establish it.

Verify figure numbers and panel letters against the source. If a supplement
or panel is missing, say which conclusion remains uncertain. Carry corrections
into both slides and notes.

## Build the talk

Open with the biological question, why it matters, what was unknown and
what the paper contributes. Introduce the approach in that context.
Cover every main figure by default, adding supplementary evidence as
needed or requested. Close with conclusions
and limitations. Give each slide a single purpose and a title that conveys
its point. Follow the user's design preferences.

Prefer original panels with legible labels and a paper, figure and panel
citation. Preserve shared axes, legends and scale bars when cropping. Split
crowded figures across slides. Use diagrams for workflows and comparisons,
labeling any redraw explicitly. Never invent a missing panel.

## Write the spoken talk

Write speaker notes the presenter can deliver verbatim. Explain the science
in complete sentences. Keep citations, stage directions and technical
reminders separate. Add pauses or discussion questions when requested.

Include personal opinions in new or revised notes only when the user
explicitly supplies them, including during rehearsal. Ground scientific
interpretations in the evidence and attribute the authors' views to them.

- Begin each results slide with what the experiment needs to establish and
  why the preceding evidence leaves that question open.
- For each displayed panel, explain how the experiment was designed, which
  groups and controls to compare and how to read the relevant axes, units
  and visual keys. Explain shared features once and flag changes.
- Describe the visible result before interpreting it. State what the
  comparison supports and what remains uncertain. Carry a concrete biological
  example or unresolved question into the next slide when it connects them.

Here is a fictional example of how to replace “Follow the left column”
with a scientific explanation.

> Does shade slow growth, or were the shaded plants smaller to begin with?
> The left column shows mean plant height in centimeters before the experiment.
> The shaded and full-sun groups both started at ten centimeters. Two weeks
> later, the shaded plants averaged twelve centimeters and the full-sun
> controls averaged sixteen. The shaded plants grew less over those two
> weeks. When did their growth rates begin to diverge?

## Edit a rehearsal

If the presenter asks you to wait, collect the takes until they ask for edits.
Use the latest complete take for each passage. Remove false starts and
transcription errors, preserving the presenter's order, emphasis, intentional
cuts and explicitly stated opinions. Preserve the speaker's degree of
certainty. Never infer a stance from tone, emphasis or a question.
Check numerical slips against the paper.
Keep proposed extensions distinct from published findings and preserve open
questions as questions.

When feedback identifies a recurring issue, check the entire deck and apply
the correction wherever it fits. Keep local preferences local. For example,
cutting one panel explanation for time does not imply cutting all of them.

Apply requested changes directly to the presentation when possible. Track
pending edits across turns so that a request to save all includes each one.
For timing estimates, count only spoken notes, state the assumed pace and
estimate discussion separately.

## Deliver and verify

Use the available presentation tools. Reopen saved notes to check substantive
text and slide placement. Render slides directly where possible. If rendering
requires PDF conversion and the user did not explicitly request it, skip
rendering and report that limitation.

Review the talk in order and fix any gaps before delivery.

- Can the presenter read the notes aloud without improvising explanations?
  Can a listener explain why each experiment follows and what it establishes?
- Can you trace every personal judgment to something the user explicitly
  said or wrote? Remove any you cannot trace.
- Does each visual cue match the actual slide crop, including panel position,
  labels and colors? Inspect rendered slides for legibility and clipping.
- Do the Methods and captions support the stated design, controls, units
  and comparisons? Does the visible evidence support the interpretation?

Return a working link or file for each deck. Report what you verified,
distinguishing saved content from rendered appearance, and identify any
checks you could not perform.

If deck creation or export fails, provide a slide-by-slide draft with panel
references and speaker notes, clearly identifying the export still needed.
If an edit fails, preserve the pending text and report what remains unsaved.
