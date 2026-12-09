# xp-agent-skills

## Behavior

- When referring to a file, always write its full absolute path as plain text. Never hyperlink it.

## Version control

Follow `docs/version-control.md`. In short:

- `main` and `dev` are persistent. Never delete, rename, or force-push either.
- Commit work to `dev` or to a topic branch that merges into `dev`. Never
  commit directly to `main`.
- Cut a release only when asked: pull request from `dev` to `main`, then tag
  `vX.Y.Z` on `main` after the merge.

## Documentation

`README.md` holds the startup and contribution guides only. Put reference
documentation in `docs/` and link it from the README's Documentation table.
