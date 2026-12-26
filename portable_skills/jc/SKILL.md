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

## Draft or revise the presentation

For a new deck or an inline deck draft, follow both guides in order.
For revisions, read the guide for each part being changed and apply it
only within the requested scope.

1. Before planning or revising slides, read the [slide guide](references/slides.md).
   Choose the evidence for each slide and check that it will be legible.
2. Before writing or revising notes, including rehearsal edits, read the
   [speaker-note guide](references/speaker-notes.md). Write against the
   actual slides or the planned panels in an inline draft.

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

## Review before delivery

Run this cycle internally on each complete deck, including inline drafts,
before the first handoff. For scoped edits, read surrounding material for
context and limit changes to the requested scope. Use a separate reviewer
agent when available and permitted. Otherwise perform the same roles in
separate passes. Keep comments and decisions outside slides and notes.
Show the thread only on request.

### Reviewer — request changes

Read the actual slides and spoken notes together in presentation order.
At each claim, use only the intended audience's background and what they
have seen or heard up to that point. Check accuracy against the paper.
Neither the paper nor a later explanation fills an earlier gap. Accept
context established on a preceding slide without asking for repetition.

For each gap, send the author a **Changes requested** comment with the
slide number, location (such as opening notes or figure label), exact
quote, what the listener still needs to know and what the fix must
establish. For a gap spanning slides, identify both slides and locations.
Flag missing reasoning only when the context leaves a question unanswered.

- **Assumed context.** At “the main statistical problem,” can listeners name
  the analysis and what is being compared?
- **Ambiguous subject.** At “we want to identify,” can they distinguish a
  routine goal from the authors' aim or the presenter's own proposal?
- **Missing motivation.** Before hearing that an estimate is unreliable,
  do they know the task and why it needs that estimate? For example, explain
  how within-group variation helps assess a difference between groups
  before explaining why few replicates make that variation hard to estimate.
- **Rhetorical transition.** If “so how do we solve this?” leaves the link
  implicit, request a direct statement explaining how the next method
  addresses the specific limitation.

Include these checks in the same review.

- Read every slide title in sequence. Flag any question, even without a
  question mark. Require a statement supported by the slide.
- Can the presenter read the notes aloud without improvising explanations?
  Can a listener explain why each experiment follows and what it establishes?
  Can they reconstruct one value for each calculation from the notes?
- Does each transition lead to the analysis actually shown next? Can the
  audience see the evidence for each inference when it is made?
- Can you trace every personal judgment to something the user explicitly
  said or wrote? Request removal of unsupported judgments.
- Does each visual cue match the actual slide crop, including panel position,
  labels and colors? Inspect rendered slides for legibility and clipping.
- Do the Methods and captions support the stated design, controls, units
  and comparisons? Does the visible evidence support the interpretation?

### Author — revise and save

Address every comment in the slides and notes as applicable. Check the
whole talk for the same reasoning gap in different words and fix every
affected occurrence in scope. Preserve scientific meaning, uncertainty
and user-approved material. Report out-of-scope issues separately. If a
fix requires changing approved wording or choosing between conflicting
interpretations, preserve the passage and ask the user for that decision.

Use the available presentation tools. For edits, compare the revised notes
with the starting version before saving and again on reopening. Verify each
requested change on its intended slide and restore any unintended changes
to surrounding passages. Check saved notes and slide placement for new decks
too. Render slides directly where possible. If rendering
requires PDF conversion and the user did not explicitly request it, skip
rendering and report that limitation. Return the current deck and the
locations changed for each comment to the reviewer.

### Reviewer — verify and resolve

Reopen the saved revision and check each comment against the actual
slides and notes, including equivalent occurrences and transitions into
and out of every edit. Repeat affected evidence and visual checks. Mark
**Resolved** only when the listener has the missing context where needed.
Return remaining or new gaps to the author and repeat until all in-scope
comments are resolved. If export or readback is unavailable, review the
latest accessible draft and report which saved changes remain unverified.

## Deliver

Check that the deliverable contains no review markup.
Return a working link or file for each deck. Report what you verified,
distinguishing saved content from rendered appearance, and identify any
checks you could not perform.

If deck creation or export fails, provide a slide-by-slide draft with panel
references and speaker notes, clearly identifying the export still needed.
If an edit fails, preserve the pending text and report what remains unsaved.
