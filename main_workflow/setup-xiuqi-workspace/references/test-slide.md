# Delegate the test slide

Spawn one slide-authoring subagent for the installed host. Give it the
installed repo credit choice, matching skill, workspace path and existing
test record if present. Select the assignment before dispatch.

## Assignment

For a fresh setup, ask the worker to invoke the matching skill and deliver
one presentation-ready welcome slide titled “Hello world”.

On refresh, give the worker a verification-only assignment for the
recorded deck. If the credit choice changed, apply just that footer change
to the test deck before checking it. Preserve user edits. After an interrupted setup, ask it
to inspect the saved artifact and finish only missing work. Confirm
replacement before recreating a missing test. Keep the locator and
preference if access fails.

## Verification

The worker owns composition, authoring and visual review. Have it inspect
the rendered slide at presentation size, correct visible layout issues
during authoring and return the locator and verification results.

- **local slide deck** — invoke `xiuqi-slide-deck` with the destination
  `.xiuqi-agent-skills/slide-tests/local/` under this workspace. Return the
  editable deck path and the companion deck validator's results.
- **Google Slides** — invoke `google-slide-deck` with the connected
  account. Give the worker the workspace record
  `.xiuqi-agent-skills/slide-tests/google.md` so it can save the URL as
  soon as the presentation exists. Have it reopen that URL and verify
  the editable title after authoring.

Record the worker's actual outcome under
`.xiuqi-agent-skills/slide-tests/` for the chosen host and report any
connector, delegation or rendering checks that could not run.
