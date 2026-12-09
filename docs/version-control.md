# Version control

## Branches

Two branches are persistent. Never delete, rename, or force-push either.

| Branch | Holds | Receives changes from |
| --- | --- | --- |
| `main` | Released versions only. Installs and updates through `npx skills` and the plugin installers track it. | Release pull requests from `dev` |
| `dev` | The next release in progress | Pull requests from topic branches |

- Before starting each new feature, fetch the latest `dev` and create a fresh
  topic branch from `origin/dev`. When the change is ready, open a pull request
  targeting `dev`. All changes reach `dev` through pull requests.
- Commit to `main` only by merging a release pull request. A fix for a
  released version also goes through `dev` and a patch release.

## Release cut

A release is a pull request from `dev` to `main`, followed by an annotated
`vX.Y.Z` tag on the resulting merge commit. Cut one for each
behavior-changing change set.

1. Choose the number using semantic versioning:
   - **Major** (`X.0.0`): a breaking change, such as a skill removed or
     renamed, a changed handoff or artifact contract (for example
     `plan_contract`), or a workflow whose stages or inputs changed.
   - **Minor** (`0.X.0`): a new skill or a new backward-compatible
     capability.
   - **Patch** (`0.0.X`): wording, fixes, and clarifications that do not change
     behavior.
2. On `dev`, run `python3 scripts/check_skills.py` and fix every problem it
   reports (see [development.md](development.md#checks)).
3. On a topic branch from `dev`, set `version` in `.claude-plugin/plugin.json` to match, so plugin
   installs pick up the release. Commit that change alone as
   `chore(release): vX.Y.Z` and merge it through a pull request to `dev`.
4. Open a pull request from `dev` to `main` titled `Release vX.Y.Z`.
5. Merge it with a merge commit. Squashing or rebasing rewrites the commits
   and makes `main` and `dev` diverge.
6. Tag after the merge, never before. Tag the merge commit on `main` and push
   the tag:

   ```bash
   git switch main && git pull --ff-only
   git tag -a vX.Y.Z -m "vX.Y.Z"
   git push origin vX.Y.Z
   ```

7. Open a pull request from a topic branch at the tagged release commit to `dev` and merge it with a merge commit to bring the release history back into `dev`.
