# ADR-0001 — Adopt behavioral testing for skill development

- Status: Accepted
- Date: 2026-12-14

## Context

Repository checks verify skill metadata, installation and helper scripts.
They leave a central question unanswered. When a user asks for an outline
edit only, will the agent stop after editing and report that the deck is
stale? A working renderer tells us little about when the agent will use it.

## Decision

Use behavioral tests primarily to improve skill instructions. Retain useful
cases to detect regressions as a secondary goal.

Start with incidents from everyday use. Reproduce the unwanted behavior,
revise the skill and rerun the case to compare results. Also test
proactively when mistakes could be costly or hard to reverse, such as
submitting a job without authorization. Tests are optional for routine
skill changes.

A behavioral test has five parts.

1. Describe the initial environment, including the skills available.
2. Define the user prompt.
3. Specify expected behavior, including any actions the agent must avoid.
4. Run the prompt and record what the agent did and reported.
5. Assess the observations against the expectations.

Use Codex by default. Address compatibility with other agents when users
report concrete issues. Routine cross-agent comparison is outside the scope
of this practice.

## Rationale

Real incidents give us evidence that a problem matters and a concrete way
to judge whether revised instructions help. Waiting for an incident can
make the first failure expensive. Selective proactive testing covers that
risk while keeping the cost of developing and maintaining cases proportional
to their value.

## Consequences

Developers can compare behavior before and after a revision and revisit
past failures. Agent runs cost time and compute, and results can vary
across runs. One successful run offers limited confidence. Evidence can
also be incomplete. An unchanged deck alone cannot establish whether the
agent attempted to render it.

## Questions and resolutions

- How should we represent and store reusable cases?
- How should we observe and grade behavior when evidence is incomplete?
- Which parts of execution and assessment are worth automating?
