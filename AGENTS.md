# xiuqi-agent-skills

## Behavior

- When referring to a file, always write its full absolute path as plain text. Never hyperlink it.

## Portable skills

When adding or changing a skill under `portable_skills/`, follow the
Portable skill requirements in `docs/development.md` and run its portability
review. Keep the skill usable on its own in ChatGPT Work and CLI agents.

## Version control

Follow `docs/version-control.md`. In short:

- `main` and `dev` are persistent. Never delete, rename, or force-push either.
- Before starting each new feature, fetch the latest `dev` and create a fresh
  topic branch from `origin/dev`. When the change is ready, open a pull request
  targeting `dev`. Changes to the contents of `dev` require a pull request.
- Cut a release only when asked: pull request from `dev` to `main`, then tag
  `vX.Y.Z` on `main` after the merge. You may fast-forward `dev` directly to the
  tagged merge commit when both commits have identical contents.

## Documentation

`README.md` holds the startup and contribution guides only. Put reference
documentation in `docs/` and link it from the README's Documentation table.
