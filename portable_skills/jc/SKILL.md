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

## Build the talk

Open with the biological question, why it matters, what was unknown and
what the paper contributes. Introduce the approach in that context.
Cover every main figure by default, adding supplementary evidence as
needed or requested. Close with conclusions and limitations. Give each
slide a single purpose and default to a declarative title stating its
point. Follow the user's design preferences.

Match each step in the argument to the panel the audience will see as
they hear it. Moving from one example to a pattern across groups needs
the cross-group evidence on screen. Give it a separate slide if necessary.
Move the explanation with its panel or narrow the claim to what is shown.
Clearly identify any supporting result mentioned only as background.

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
  and visual keys. Explain shared features once. Before comparing panels,
  spell out any change in what colors encode, what is measured, which
  observations qualify or which groups are compared.
- Walk through one concrete point or bar for each new calculation. For a
  percentage, name the eligible denominator and the subset counted in the
  numerator. Read out the value and its comparator using each group's own
  denominator where applicable. For resampling, talk through one iteration
  as reconstructed above, then explain what the repeats tell us.
- Describe the visible result before interpreting it. State what the
  comparison supports and what remains uncertain. Let the finding stand
  or connect it to the next experiment in a statement. Use a spoken
  transition question only when the next slide directly addresses it
  with the same measure and comparison.

In this fictional example, the second panel changes the denominator.

> We started with 25 seeds in each group. On the left, blue marks the
> seeds that sprouted, 20 in sunlight and 10 in shade. On the right,
> we're following only those sprouts, and blue now means the plant
> flowered. In sunlight, 15 of the 20 sprouts flowered, or 75 percent.
> In shade, 5 of the 10 flowered, or 50 percent. So even among plants
> that sprouted, a larger share flowered in sunlight.

## Edit a rehearsal

If the presenter asks you to wait, collect the takes until they ask for edits.
Start from the current notes plus pending approved edits. Separate spoken
takes, editing instructions and side questions. Answer asides in chat and
include them in the talk only on request. “I'll skip the first paragraph”
sets the starting point for this take. Keep that paragraph verbatim.
Remove a passage only when explicitly asked. If intent is ambiguous, preserve
the passage and ask about just that edit.

Use the latest complete take only for the passage it covers. Keep all
untouched wording and paragraph order verbatim. Remove false starts and
transcription errors, preserving the presenter's order, emphasis, intentional
cuts and explicitly stated opinions. Preserve the speaker's degree of
certainty. Never infer a stance from tone, emphasis or a question.
Check numerical slips against the paper.
Keep proposed extensions distinct from published findings and preserve open
questions as questions.

Apply deck-wide instructions wherever they fit. For local feedback, flag
similar issues elsewhere separately and leave approved text intact.

Apply requested changes directly to the presentation when possible. Track
pending edits across turns so that a request to save all includes each one.
For timing estimates, count only spoken notes, state the assumed pace and
estimate discussion separately.

## Deliver and verify

Use the available presentation tools. For edits, compare the revised notes
with the starting version before saving and again on reopening. Verify each
requested change on its intended slide and restore any unintended changes
to surrounding passages. Check saved notes and slide placement for new decks
too. Render slides directly where possible. If rendering
requires PDF conversion and the user did not explicitly request it, skip
rendering and report that limitation.

Review the talk in order. Fix gaps within the requested scope and report
issues outside it without rewriting approved material.

- Can the presenter read the notes aloud without improvising explanations?
  Can a listener explain why each experiment follows and what it establishes?
  Can they reconstruct one value for each calculation from the notes?
- Does each transition lead to the analysis actually shown next? Can the
  audience see the evidence for each inference when it is made?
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
