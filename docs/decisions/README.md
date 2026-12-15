# Architecture decisions

Use an Architecture Decision Record (ADR) to preserve the reasoning behind a
consequential decision when future maintainers would struggle to reconstruct
it from the repository. This includes development practices, testing
strategies, and deliberate scope boundaries.

## Decision index

| Number | Title | Date | Status |
| --- | --- | --- | --- |
| 0001 | [Adopt behavioral testing for skill development](0001-behavioral-testing.md) | 2026-12-14 | Accepted |

## Record a decision

1. Develop proposals in discussions or pull requests. Once a decision is
   accepted, copy the [ADR template](0000-template.md) into this directory.
   Use one record per independently reversible decision.
2. Name the copy `NNNN-short-descriptive-title.md`. Reserve `0000` for the
   template and assign consecutive four-digit numbers starting at `0001`.
   Never reuse a number or renumber a record.
3. Replace `XXXX` with the assigned number and enter the acceptance date
   in `YYYY-MM-DD` format. Follow the comments in each section.
4. Add a row to the index with the title linked to the record. Keep the
   status in both places up to date.

## Maintain a record

Preserve the original context, decision, rationale, and consequences.
Editorial corrections are fine. Keep the acceptance date unchanged.

- **Accepted** means the decision is in effect. Track implementation progress
  separately in issues and pull requests.
- **Superseded by ADR-XXXX** means another decision replaced it. Link the
  status to the replacement. In the new ADR, link back to the old one and
  explain what changed and why.
- **Retired** means the decision no longer applies and has no replacement.
  Append a dated retirement note explaining why.

### Resolve questions

Include **Questions and resolutions** only when there are questions to
record. Leave out the resolution line until the question is settled.
Keep the original question and append the date, answer, and reasoning
beneath it. If the answer warrants its own ADR, link to that record
from the dated resolution.
