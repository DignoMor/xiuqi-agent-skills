# xiuqi-agent-skills

Skills for planning, implementing, integrating, and auditing analyses,
plus guidance for the XP analysis tools.

## Getting started

### 1. Install the skills

Use one method per agent; installing through both the plugin and `npx skills`
installs every skill twice.

- Any agent: `npx skills@latest add DignoMor/xiuqi-agent-skills`. Add
  `--skill <name>` to install a subset. This installs only the named skills.
  If a workflow reports a missing skill, install it explicitly and resume at
  the affected stage.
- Codex: `codex plugin marketplace add DignoMor/xiuqi-agent-skills`, then
  `codex plugin add xiuqi-agent-skills@xiuqi-agent-skills`.
- Claude Code: `claude plugin marketplace add DignoMor/xiuqi-agent-skills`, then
  `claude plugin install xiuqi-agent-skills@xiuqi-agent-skills`.

**Experimental skills are not ready for public use.** A full install includes
the skills in `experimental/`. These skills are still in development or depend
on private tools.

### 2. Set up the workspace

If upgrading an existing workspace, wait for active jobs to finish, then
rename the previous hidden skills directory to `.xiuqi-agent-skills/` to keep
your settings and run history. If both directories exist, reconcile their
contents before continuing. Update any custom scripts that use the old path.

Run `/setup-xiuqi-workspace` once in each workspace. It installs the shared
rule documents (environment, data, jobs, temporary files) that the other
skills read and points the workspace `AGENTS.md` at them.

### 3. Ask Xiuqi

Run `/ask-xiuqi` and describe your situation. It names the workflow to use
and where to join it. The main flow is:

1. `/am-i-crazy` stress-tests the analysis, writes the PLANs, and commits
   local script API contracts.
2. `/align-to-plan <top-level-scope>` implements the local script API contracts, integrates the
   scope, and submits the jobs.
3. `/present-results <results-folder>` builds a slide deck from the finished
   results.

## Documentation

| Document | Contents |
| --- | --- |
| [Specs](docs/specs.md) | The PLAN and local script API contract as human–agent handoffs |
| [Workflows](docs/workflows.md) | Every workflow entry point, the shared skills, and the tool skills |
| [Development](docs/development.md) | Repository layout, skill metadata, and checks |
| [Architecture decisions](docs/decisions/README.md) | Decision index, ADR template, and maintenance conventions |
| [Version control](docs/version-control.md) | Branches and the release cut |

## Contributing

Run `/give-xiuqi-feedback` in your agent from any workspace. Name the skill and describe your suggestion.
For a bug, include what you ran, what happened, and what you expected.

> /give-xiuqi-feedback Submit a feature request for /present-results to include slide numbers in exported decks.

With the GitHub CLI signed in (`gh auth login`), the skill files a [GitHub issue](https://github.com/DignoMor/xiuqi-agent-skills/issues)
and returns its URL. Without the CLI, it gives you a title and body to paste into
the [new issue form](https://github.com/DignoMor/xiuqi-agent-skills/issues/new).
To review the wording first, ask for a draft.

Submit changes to repository contents on a topic branch through a pull request to `dev`. For a version release, open a pull request from `dev` to `main`. See [version control](docs/version-control.md).

## License

Released under the [MIT License](LICENSE).

## Acknowledgments

Four references are adapted from skills in
[mattpocock/skills](https://github.com/mattpocock/skills), used under the MIT
License (Copyright (c) 2026 Matt Pocock), and rewritten for these workflows, so
the workflows need none of the four skills installed.

| Reference | Adapted from |
| --- | --- |
| `main_workflow/am-i-crazy/references/interview.md` | [`grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) |
| `main_workflow/align-to-plan/references/test-first.md` | [`tdd`](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd) |
| `main_workflow/align-to-plan/references/review.md` | [`code-review`](https://github.com/mattpocock/skills/tree/main/skills/engineering/code-review) |
| `main_workflow/xiuqi-engineering-guide/references/interface-design.md` | [`codebase-design`](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design) |
