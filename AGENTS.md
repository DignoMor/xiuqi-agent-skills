# xp-agent-skills

## Behavior

- When referring to a file, always write its full absolute path as plain text. Never hyperlink it.

## Version control

Follow `docs/version-control.md`. In short:

- `main` and `dev` are persistent. Never delete, rename, or force-push either.
- Before starting each new feature, fetch the latest `dev` and create a fresh
  topic branch from `origin/dev`. When the change is ready, open a pull request
  targeting `dev`. All changes reach `dev` through pull requests.
- Cut a release only when asked: pull request from `dev` to `main`, then tag
  `vX.Y.Z` on `main` after the merge.

## Documentation

`README.md` holds the startup and contribution guides only. Put reference
documentation in `docs/` and link it from the README's Documentation table.
