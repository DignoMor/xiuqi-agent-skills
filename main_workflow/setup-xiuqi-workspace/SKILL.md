---
name: setup-xiuqi-workspace
description: >-
  Install or refresh the workspace rule documents under
  `<workspace>/.xiuqi-agent-skills/doc/` from this skill's templates and write the
  AGENTS.md section that directs agents to read them. Use when setting up a new
  workspace for xiuqi-agent-skills, or when a rule document (for example the
  workspace environment rule) changed and the workspace copy must be updated.
disable-model-invocation: true
metadata:
  xiuqi-requires-local-slide-test: "xiuqi-slide-deck"
  xiuqi-requires-google-slide-test: "google-slide-deck"
  xiuqi-requires-allocator-check: "xp-pipeline-tools"
---

# Setup Xiuqi workspace

Install or refresh shared rules from [templates](templates/doc/) under
`.xiuqi-agent-skills/doc/` and point the workspace's `AGENTS.md` at them.

## Procedure

### Choose the site and workspace

Locate the directory holding `AGENTS.md` (default to the working directory).
Read existing rules and setup records there without changing anything.
Confirm the path and site together before manager checks, proposals or writes.
Ask “Do you want Cornell BioHPC setup?” Propose the recorded site on refresh
(`Site setup: Cornell BioHPC`). Never rely on the hostname alone. If the
path changes, repeat discovery there and resolve any site conflict first.

For Cornell, read [BioHPC setup](references/cornell-biohpc.md) now and
apply its overrides throughout. [Choose the job runner](#choose-the-job-runner)
before manager checks. When leaving Cornell, follow
[Persist and review](references/cornell-biohpc.md#persist-and-review)
to resolve site-specific changes.

### Prepare one setup proposal

Use the sections below to gather choices before asking routine questions.
Check available managers first. Group any install offers, get explicit
approval for each install and recheck availability before proposing defaults.

Show current and proposed settings together. On refresh, summarize unchanged
settings in one block and highlight changes. Include availability, both
defaults, shipped assignments grouped by manager, local and unavailable
rows, data settings, runner, interface and slide preferences. Reuse decisions already
made during this run.

Ask for confirmation of routine settings as a group and collect unresolved
choices in the same message. Let the user accept the group with exceptions.
Ask only about remaining gaps or choices affected by new answers. Keep
slide credit a distinct opt-in. Review switches and file changes against
the final diff before applying them.

#### Configure environments

On every run, follow [environment setup](references/environment.md) to check
managers, offer eligible installs and confirm availability, both defaults
and environment assignments. On refresh, apply the
[migration rules](references/environment-refresh.md) before proposing assignments.
Keep unavailable rows and continue setup. Never create or rebuild environments.

#### Confirm data management

Include the data manager and any required root in the proposal.

- `yulab-data-allocator` — use `YuLabDataAllocator` as the resolver.
- `path` — use one plain data root directory. Ask for its absolute path,
  expand `~` and environment variables, and check that it exists. When it
  is missing, report that and ask whether to use it anyway. Create it
  only with confirmation.

When `.xiuqi-agent-skills/doc/data.md` is already installed, read its
`Data manager:` line (and `Data root:` line for `path`) and propose those
values as the default. An installed copy without a `Data manager:` line
is the older YuLabDataAllocator rule.

#### Choose the job runner

For Cornell, confirm the runner early and reuse it in the proposal.
Otherwise include the runner choice with the other settings.

- `slurm` — submit to a Slurm cluster.
- `bash` — run detached on this machine, with no scheduler.

When `.xiuqi-agent-skills/doc/jobs.md` is already installed, read its
`Job runner:` line and propose that value as the default. If no runner
is recorded, propose `slurm`. When switching
runners, explain that each leaf keeps its old generator and generated-job
folder until its next `/align-to-plan` pass.

#### Choose the interface

Ask “Do you prefer the CLI or the app?” in the setup proposal, including
on refresh. Explain that the CLI choice adds a plain-text file path rule
and the app choice leaves file links to the app. Wait for an explicit choice
before proposing changes to file references.

#### Confirm slide preferences

Offer **Google Slides** or **local slide deck** in the proposal.
On refresh propose the installed preference. Fill `{{SLIDE_HOST}}` in
the slides rule with the confirmed label. Include this separate question verbatim.

> Can I add a mark crediting the skill repo in all slides? (´・ω・)

Show the proposed corner text, `Made with DignoMor/xiuqi-agent-skills`.
Fill `{{REPO_CREDIT}}` with `yes` only on opt-in, otherwise `no`. On
refresh, show the saved choice. Group acceptance alone never grants credit.
If the answer is unclear, resolve it before changing a saved opt-in.
Include both preferences in the comparison.

### Render and compare

For generic setup, [preview the rules](references/render.md) with the
[read-only renderer](scripts/render.py). Pass the confirmed choices,
including retained local rows and notes.

For Cornell, render manually using the [site guidance](references/cornell-biohpc.md)
and [environment rendering rules](references/environment.md#render-the-rule).
Use the chosen variants, substitute the confirmed root for every `{{DATA_ROOT}}`
in the path variant and fill both slide preferences.

For either path, check that no `{{...}}` placeholders remain and compare
the final candidates with installed copies.

| Template | Installed path | Referred to as |
| --- | --- | --- |
| `templates/doc/environment.md` + `templates/doc/environment/<manager>.md` | `.xiuqi-agent-skills/doc/environment.md` | the **workspace environment rule** |
| `templates/doc/data.<manager>.md` | `.xiuqi-agent-skills/doc/data.md` | the **workspace data rule** |
| `templates/doc/jobs.<runner>.md` | `.xiuqi-agent-skills/doc/jobs.md` | the **workspace job rule** |
| `templates/doc/slides.md` | `.xiuqi-agent-skills/doc/slides.md` | the **workspace slide host** |
| `templates/doc/tmp.md` | `.xiuqi-agent-skills/doc/tmp.md` | the **workspace temporary file rule** |

Compare other standalone templates under their own names. Never install
fragments separately. For Bash only, also compare the
[chain driver](templates/bin/run-chain.sh) with `.xiuqi-agent-skills/bin/run-chain.sh`.

Report new, unchanged and differing files. Present all diffs in one review.
Request approval for new files and instruction edits together. Identify each
overwrite, removal and switch and require explicit approval for each. Allow
any subset in one reply. Routine settings approval grants no file changes.
Skip unchanged writes. Carry local edits into the template or workspace-local rows
as needed. Show and explicitly confirm every change of data manager, job
runner, default manager or individual environment manager.

Report files in `.xiuqi-agent-skills/doc/` or `.xiuqi-agent-skills/bin/` that no
chosen template produces. For retained custom rules, preserve prior explicit
pointer choices and group undecided inclusions in the review.

Include the proposed [workspace instructions](#update-workspace-instructions)
in the same diff package. Check files that harnesses load as instructions
(for example `AGENTS.md`, `CLAUDE.md`, and `.cursor/rules/`) outside
`.xiuqi-agent-skills/doc/` for passages that repeat the proposed rules.
For each match, show an optional cleanup hunk alongside the path to
the rule document that covers it. Preserve local exceptions, narrower
scopes, and instructions the document does not cover, including in an
existing `## Workspace rules` section. Where the file needs a reference,
propose a short pointer. If there are cleanup hunks, ask “Would you like
to apply these duplicate-rule cleanups?” Allow setup to proceed if the
user declines.

### Install approved files

Create `.xiuqi-agent-skills/doc/` and write only approved outputs to the
paths above. For Bash, install the driver at
`.xiuqi-agent-skills/bin/run-chain.sh` and make it executable. Preserve
job records in `.xiuqi-agent-skills/runs/` and `.xiuqi-agent-skills/runs.tsv`.
Create the temporary folder `.xiuqi-agent-skills/tmp/` and, when it is
missing, its `.gitignore` holding the single line `*`. Leave whatever
the folder already holds alone.

### Check the setup

Report each dependency of the installed rules as present or missing.

- Check for `.venv` at the workspace root. Verify that every manager owning
  an environment is on the confirmed list. For Slurm, report Docker on compute nodes
  as unchecked.
- For `path`, check the data root. For `yulab-data-allocator` with an available
  environment, run
  `YuLabDataAllocator --help` and the config check from the Diagnose step
  of the YuLabDataAllocator setup guide in `/xp-pipeline-tools`, in the
  `xp-pipeline-tools` environment.
- For Slurm, check `sbatch --version`, `squeue` and `sacct`. For Bash, check
  `setsid`, `flock` and an executable `.xiuqi-agent-skills/bin/run-chain.sh`.
- Check the temporary folder and its `.gitignore`.

Keep checks read-only. Do not create, install or pull anything. Tool
environments are checked on first use. Report unavailable environments by
name. If the allocator environment is unavailable, mark its checks pending
and skip its configuration prompt. Otherwise, for the allocator only, if
`YUHOME` is unset or the config is missing or invalid, offer to configure
it now and follow the guide only on approval.

### Update workspace instructions

Apply approved edits only. If review changed the proposed instructions,
show the revised diff for approval first. List accepted, installed rules and selected custom
rules by their actual paths in `AGENTS.md`. Include any existing version the user kept active.
Replace an existing `## Workspace rules` pointer in place, preserving
surrounding guidance. Otherwise insert it after `## Instruction priority`
or, if absent, right after the title.

If existing instructions make paths outside the pipeline directory read-only,
propose the alignment exception below alongside that restriction in the same
approval diff. Keep a single copy and preserve any stricter local exceptions.

```markdown
## Workspace rules

- At session start, read and apply the workspace rules in
  `.xiuqi-agent-skills/doc/environment.md`, `.xiuqi-agent-skills/doc/data.md`,
  `.xiuqi-agent-skills/doc/jobs.md`, `.xiuqi-agent-skills/doc/tmp.md`, and `.xiuqi-agent-skills/doc/slides.md`.
- Use `/ask-xiuqi` to choose the appropriate pipeline workflow.
- A valid `/align-to-plan <top-level-scope>` invocation authorizes required
  data setup changes under the workspace data rule, output writes under the
  configured data roots and per-job scratch for that scope's active tree,
  even outside the source workspace. Proceed without asking again. Keep
  unrelated external paths read-only. A script contract alone grants no such access.
```

Only for **CLI**, merge the following rule into the workspace's behavior
section, matching its heading and list style. Keep a single copy. If the
section is missing, add it after the workspace rules.

```markdown
## Behavior

- When referring to a file, always write its full absolute path as plain text. Never hyperlink it.
```

For **app**, skip this rule and its heading. If the exact rule already
exists, offer to remove it in the review and require explicit approval.
Preserve custom wording and all other workspace instructions.

Apply only cleanup hunks selected during comparison, using installed rules
as the source of truth. Skip hunks whose rule was declined or changed
during review.

### Verify the test slide and report

Follow [test-slide instructions](references/test-slide.md) for the installed
host on every run, including refresh and interrupted setup. Delegate to one
slide author and record the actual outcome.

Report installed files, setup checks and harness instruction changes grouped
by workspace. Do not commit. The workspace owner decides whether to version
`.xiuqi-agent-skills/` and `AGENTS.md`.
