# Version control

## Branches

Two branches are persistent. Never delete, rename, or force-push either.

| Branch | Holds | Receives changes from |
| --- | --- | --- |
| `main` | Released versions only. Installs and updates through `npx skills` and the plugin installers track it. | Release pull requests from `dev` |
| `dev` | The next release in progress | Topic pull requests and post-release fast-forwards |

- Before starting each new feature, fetch the latest `dev` and create a fresh
  topic branch from `origin/dev`. When the change is ready, open a pull request
  targeting `dev`. Changes to the contents of `dev` require a pull request.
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
5. Verify that the release PR passes the repository checks and installation
   smoke test. Merge it with a merge commit. Squashing or rebasing rewrites the commits
   and makes `main` and `dev` diverge.
6. Tag after the merge, never before. Tag the merge commit on `main` and push
   the tag:

   ```bash
   git switch main && git pull --ff-only
   git tag -a vX.Y.Z -m "vX.Y.Z"
   git push origin vX.Y.Z
   ```

7. Fast-forward `dev` directly to the tagged merge commit when the two trees
   are identical. Fetch first and use a normal push so a concurrent update
   to `dev` cannot be overwritten.

   ```bash
   release_commit=$(git rev-parse 'vX.Y.Z^{commit}') &&
     git fetch origin &&
     git merge-base --is-ancestor origin/dev "$release_commit" &&
     git diff --quiet origin/dev "$release_commit" -- &&
     git push origin "$release_commit:refs/heads/dev"
   ```

   If `dev` already contains the tagged commit, the sync is complete. If
   the branches have diverged or the trees differ, sync through a pull
   request from a topic branch at the tagged commit into `dev`.
