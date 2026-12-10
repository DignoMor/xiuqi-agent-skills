---
name: give-xiuqi-feedback
description: Submit feedback about Xiuqi’s agent skills as a GitHub issue when the user wants to report a bug, request an improvement, or share a suggestion with the maintainer.
---

# Give Xiuqi feedback

File feedback in `DignoMor/xiuqi-agent-skills` from any working directory. If the user invokes the skill without describing the feedback, ask what they want to report.

Write a specific title and a short body in the user's words. Identify the affected skill when known. For a bug, include the observed and expected behavior and any reproduction steps the user supplied. For a suggestion, describe the requested change and why it would help. Include only details intended for the issue audience. Omit credentials and private workspace data.

An explicit request to submit the feedback authorizes filing it. If the user asks for a draft, return the title and body for review.

Before submitting, check for the GitHub CLI with `command -v gh`. If it is missing, return the title and body with a link to the [new issue form](https://github.com/DignoMor/xiuqi-agent-skills/issues/new). Tell the user to paste the draft there and submit it.

When the CLI is available, write the Markdown body to a temporary file and run:

```bash
gh issue create --repo github.com/DignoMor/xiuqi-agent-skills --title "$title" --body-file "$body_file"
```

Return the issue URL. If the result is ambiguous, check recent issues in the same repository for the submitted title and body before retrying. If creation cannot be confirmed, report the blocker and return the draft.
