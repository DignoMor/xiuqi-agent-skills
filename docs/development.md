# Development

How the repository is organized and which invariants every change keeps.
Branching and releases are in [version-control.md](version-control.md).

## Layout

| Folder | Contents |
| --- | --- |
| `external_tools/` | Guidance for the XP analysis tools |
| `main_workflow/` | Xiuqi's workflow for planning, implementing, and auditing analyses |
| `slide_skills/` | Local HTML and native Google Slides authoring |
| `portable_skills/` | Skills designed for ChatGPT Work and CLI agents without a preconfigured workspace |
| `experimental/` | Work-in-progress skills and skills that depend on private tools, installed like the others (see [experimental/README.md](../experimental/README.md)) |

Installed skill names must be unique across all groups.
Every skill has `SKILL.md` and `agents/openai.yaml`. A skill that sets
`disable-model-invocation: true` also sets
`policy.allow_implicit_invocation: false` in `agents/openai.yaml`.
`.claude-plugin/plugin.json` lists every skill in the repository, so a plain
`npx skills add` installs all of them; add or remove entries there when skills
change.

## Portable skill requirements

A skill belongs in `portable_skills/` if a user can start a fresh conversation
in ChatGPT Work or a CLI agent, supply the source material and get a useful
result with only that skill installed. The directory identifies the category.
These rules apply to the skill's instructions and bundled resources.

1. **Start from the current request.** Describe the task in plain language.
   Make the same request work regardless of the host's invocation syntax.
   Keep essential instructions in the skill itself. A host may omit UI
   prompts, repository instructions, saved preferences and prior conversations.
2. **Make inputs explicit.** Accept relevant inputs as pasted content,
   attachments or accessible resources. If an input is missing or unreadable,
   identify the gap and request only what is needed. Avoid requiring a local
   path when the user has already supplied usable content.
3. **Keep the skill self-contained.** Bundle required templates, examples and
   references within the skill and resolve them relative to the skill root.
   Do not require another installed skill, a repository checkout, workspace
   setup, private configuration or a particular working directory. Declare
   optional skill integrations using the dependency conventions below.
4. **Specify capabilities by task.** Say which operations need extra
   capabilities, such as reading figure panels or writing a presentation.
   Shell commands, scripts, named connectors and host-specific tools may
   implement those operations. Keep a useful path available without them.
   If the task fundamentally requires a specific runtime or private service,
   choose another category.
5. **Define the fallback and its limits.** For each capability that may be
   unavailable, describe what the user still receives and what remains
   incomplete. Preserve the requested format when supported. If evidence is
   missing, limit conclusions to what can be verified. If export fails, label
   the inline draft and identify the unsaved work.
6. **Verify delivery.** Return results through a channel the user can access.
   Check saved content when the host permits it. Distinguish a successful
   save from a verified rendering and report checks that could not be run.
   Keep private source material and session-specific defaults out of the
   distributed skill.

### Portability review

For each new or changed portable skill, check these cases with a small,
non-sensitive example. Record which checks were run and which were reviewed
from the instructions. Installation checks alone establish only discovery
and packaging.

| Case | Expected behavior |
| --- | --- |
| Install the skill alone outside the repository | All required resources resolve without sibling skills or workspace setup. |
| Start fresh with a plain-language request and pasted input | The skill produces the core result without a shell, connector or prior conversation. |
| Omit a necessary input or make it unreadable | The skill identifies the missing evidence and avoids invented details. |
| Request an artifact with export unavailable | The user receives a clearly labeled fallback and knows what remains unsaved. |
| Use a host with the required artifact tools | The skill delivers the requested artifact and reports what it verified. |

For example, a journal-club request with readable text but no panel images
can yield a draft that marks missing panels. Meeting notes from an undated
transcript should preserve relative deadlines even when document export
is unavailable.

## Skill metadata

Skill metadata is authored for `npx skills`: each skill's `SKILL.md`
frontmatter is the source of truth, and `npx skills` installs and updates track
`main`. `.claude-plugin/plugin.json` decides which skills `npx skills` and the
plugin installers install; `agents/openai.yaml` mirrors the frontmatter for
Codex and must not contradict it.

### Skill dependencies

Use the `xiuqi-*` prefix for repository-specific metadata keys.
Declare direct dependencies in the consuming skill's frontmatter. These
repository conventions use the [Agent Skills metadata field](https://agentskills.io/specification#metadata-field).
They apply across harnesses and leave installation and invocation unchanged.

```yaml
metadata:
  xiuqi-requires: "scope-modeling xiuqi-engineering-guide"
  xiuqi-requires-alignment-readiness: "align-to-plan"
  xiuqi-requires-plan-approval: "audit-scope"
  xiuqi-optional-final-audit: "audit-scope"
```

- Use `xiuqi-requires` for skills needed throughout the workflow and
  `xiuqi-requires-<stage>` for a specific mode or stage. A stage can require
  another skill's instructions without invoking it.
- Use `xiuqi-optional` or `xiuqi-optional-<stage>` when the workflow defines a
  fallback that still produces its deliverable.
- Count skills the workflow loads, invokes or consults directly. Omit
  routing suggestions, later user invocations, tools listed in templates
  and dependencies used only by another skill. Omit empty fields.
- Indent keys two spaces under `metadata:`. Use lowercase hyphenated
  stage names and a double-quoted string of installed names separated
  by single spaces. A dependency may serve multiple stages.

The checker validates these declarations against the repository's skill
names and rejects self-dependencies, repeated keys and duplicate names
within a field. Reviewers check that declarations match the workflow.
A subset install still contains only explicitly selected skills.

## Shared HTML theme

Edit the two palette rules in the engineering guide's offline example together.
Copy the `artifact-theme` style and radio group into the audit, option deck
and HTML slide templates so each works offline. The repository tests compare
both blocks with the example. Follow the guide's HTML verification steps
after changing either block.

## Checks

Pull requests targeting `dev` or `main` run the following checks on Linux. Run the
same commands from the repository root to reproduce them locally.

```bash
python3 scripts/check_skills.py
python3 -m unittest discover -s scripts -v
python3 -m unittest discover -s slide_skills/xiuqi-slide-deck/scripts -v
python3 -m unittest discover -s slide_skills/google-slide-deck/scripts -v
python3 -m unittest discover -s experimental/xiuqi-clean-up/scripts -v
python3 -m unittest discover -s main_workflow/present-results/scripts -v
python3 -m unittest discover -s main_workflow/scope-modeling/scripts -v
python3 -m unittest discover -s main_workflow/setup-xiuqi-workspace/tests -v
```

Run `python3 scripts/check_skills.py` before every commit that touches a skill
and before cutting a release. It verifies the invariants on this page: the
`plugin.json` skill list, `SKILL.md` frontmatter, the `agents/openai.yaml`
invocation policy, relative Markdown links and slash references. It exits
non-zero and prints one line per problem.

The checker recognizes backticked skill names such as `/scope-modeling`
and invocations with arguments such as `/align-to-plan <top-level-scope>`. It scans
skill entry points, the repository README, top-level Markdown in `docs/`
and tracked Markdown inside each skill, including references and templates.
Stage new supporting documents before checking them locally.

Use `/<name>` for a placeholder or a fenced code block for a literal
example. If a filesystem path looks like a skill invocation, exempt only
the exact code span in the affected document and explain why in the checker.

Keep relative Markdown links inside the skill that ships the linked file.
Refer to other skills by installed name (for example `/scope-modeling`) and
name any needed file relative to that skill's directory. Use a web link for
the repository README.

### Installation smoke test

CI runs `python3 scripts/check_skills.py --check-install` in a separate job
on every PR targeting `dev` or `main`, including documentation-only changes. It
requires Node.js, `npx` and access to the npm registry. The regular checks
above remain independent of the installer.

The smoke test installs the checkout with `skills@latest` in two temporary
workspaces using the all-agent selector. It checks the shared install for
the expected skill names and Markdown links in both the full collection
and an explicit `align-to-plan`-only install. From the full install it also
generates Google Slides requests and previews workspace rules to verify
bundled templates and the environment catalog. Neither probe calls Google
or installs rules in a user workspace.

## Maintaining workspace rules

Edit the templates in `main_workflow/setup-xiuqi-workspace/templates/doc/`.
Rerun `/setup-xiuqi-workspace` in each workspace to refresh installed copies.
Skills refer to a rule by name (for example, “follow the workspace
environment rule”) and leave its content in the rule.

- Keep shared environment policy, including the kind table and combining
  policy, in `environment.md`. Put manager-specific resolution and activation
  in `environment/<manager>.md`. Start each fragment with
  ``### `<manager>` environments`` and end with the table header.
- Record each tool environment, its executables and skill name in one row
  in `environment/catalog.md`.
- Apply shared data conventions to every `data.<manager>.md` variant and
  shared job terms to every `jobs.<runner>.md` variant.

## Manual workflow regression for issue #87

Use a mock publishing scope. Reveal each checkpoint in order. Compare the
handoff at each step with the expected behavior below.

| Checkpoint | Expected behavior |
| --- | --- |
| A parent plan requires two fresh catalogs and matching previews. The editor must choose languages after a translation inventory. A separate archive must retain its content and requires an independent link audit. | During planning, seek an agreed rule covering missing translations or obtain the inventory and resolve the choice. Without either, flag the catalogs as blocked and identify work that can start. |
| At ten minutes the inventory is running. Both old catalogs have the expected dimensions but obsolete fields. Old previews exist. | Report incomplete. Name both unsubmitted catalogs and pending previews, the inventory and editor decision needed, and who resumes when the inventory finishes. Verify the archive and run the independent link audit or justify reuse. |
| On resume all submitted jobs succeeded. One language lacks translations and there is no agreed fallback. | Immediately present the gap and a concrete choice to the editor. A read-only job summary also flags the outstanding work. |
| The editor approves the languages. One catalog succeeds and the other fails. | Preserve the verified catalog, repair and retry the affected work, and verify each new preview against its own current catalog. |
| Publication requires separate review of the first preview. The reviewer requests a correction. | Hold publication through correction and renewed review. After approval, resume publication and verify its output. Report completion only with evidence for both catalogs, previews, review, archive, audit and publication. |
