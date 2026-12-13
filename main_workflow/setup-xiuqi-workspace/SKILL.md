---
name: setup-xiuqi-workspace
description: >-
  Install or refresh the workspace rule documents under
  `<workspace>/.xp-agent-skills/doc/` from this skill's templates and write the
  AGENTS.md section that directs agents to read them. Use when setting up a new
  workspace for the XP agent skills, or when a rule document (for example the
  workspace environment rule) changed and the workspace copy must be updated.
disable-model-invocation: true
---

# Setup Xiuqi workspace

Install or refresh shared rules from [templates](templates/doc/) under
`.xp-agent-skills/doc/` and point the workspace's `AGENTS.md` at them.

## Procedure

### Choose the site and workspace

Before manager checks or installation proposals, ask “Do you want Cornell BioHPC setup?”
On refresh, propose the recorded site from the installed environment rule
(`Site setup: Cornell BioHPC`). Never rely on the hostname alone.

For Cornell, read [BioHPC setup](references/cornell-biohpc.md) now and
apply its overrides throughout. Otherwise follow the generic procedure.
When leaving Cornell, follow [Persist and review](references/cornell-biohpc.md#persist-and-review)
to resolve site-specific changes.

Confirm the directory holding `AGENTS.md` (default to the working directory)
with the user before writing anything. For Cornell, [choose the job runner](#choose-the-job-runner)
now, then return here to configure environments.

### Configure environments

On every run, follow [environment setup](references/environment.md) to check
managers, offer eligible installs and confirm availability, both defaults
and environment assignments. On refresh, apply the
[migration rules](references/environment-refresh.md) before proposing assignments.
Keep unavailable rows and continue setup. Never create or rebuild environments.

### Confirm data management

Ask which data manager the workspace uses.

- `yulab-data-allocator` — use `YuLabDataAllocator` as the resolver.
- `path` — use one plain data root directory. Ask for its absolute path,
  expand `~` and environment variables, and check that it exists. When it
  is missing, report that and ask whether to use it anyway. Create it
  only with confirmation.

When `.xp-agent-skills/doc/data.md` is already installed, read its
`Data manager:` line (and `Data root:` line for `path`) and propose those
values as the default. An installed copy without a `Data manager:` line
is the older YuLabDataAllocator rule.

### Choose the job runner

If Cornell setup already confirmed a runner, proceed to slide preferences.
Otherwise ask the user how the workspace runs jobs.

- `slurm` — submit to a Slurm cluster.
- `bash` — run detached on this machine, with no scheduler.

When `.xp-agent-skills/doc/jobs.md` is already installed, read its
`Job runner:` line and propose that value as the default. If no runner
is recorded, propose `slurm`. When switching
runners, explain that each leaf keeps its old generator and generated-job
folder until its next `/align-to-plan` pass.

### Confirm slide preferences

Ask which slide host to use: **Google Slides** or **local slide deck**.
On refresh propose the installed preference. Fill `{{SLIDE_HOST}}` in
the slides rule with the confirmed label. Then ask exactly:

> Can I add a mark crediting the skill repo in all slides? (´・ω・)

Show the proposed corner text, `Made with DignoMor/xiuqi-agent-skills`.
Fill `{{REPO_CREDIT}}` with `yes` only on opt-in, otherwise `no`. On
refresh, show the saved choice. Include both preferences in the comparison.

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
| `templates/doc/environment.md` + `templates/doc/environment/<manager>.md` | `.xp-agent-skills/doc/environment.md` | the **workspace environment rule** |
| `templates/doc/data.<manager>.md` | `.xp-agent-skills/doc/data.md` | the **workspace data rule** |
| `templates/doc/jobs.<runner>.md` | `.xp-agent-skills/doc/jobs.md` | the **workspace job rule** |
| `templates/doc/slides.md` | `.xp-agent-skills/doc/slides.md` | the **workspace slide host** |
| `templates/doc/tmp.md` | `.xp-agent-skills/doc/tmp.md` | the **workspace temporary file rule** |

Compare other standalone templates under their own names. Never install
fragments separately. For Bash only, also compare the
[chain driver](templates/bin/run-chain.sh) with `.xp-agent-skills/bin/run-chain.sh`.

Report new, unchanged and differing files. Show each diff and ask before
overwriting. Carry local edits into the template or workspace-local rows
as needed. Show and explicitly confirm every change of data manager, job
runner, default manager or individual environment manager.

Report files in `.xp-agent-skills/doc/` or `.xp-agent-skills/bin/` that no
chosen template produces. Ask before removing any. For each retained custom
rule, ask whether to list it in the workspace pointer. Preserve prior
explicit choices on refresh.

Include the proposed [workspace instructions](#update-workspace-instructions)
in the same diff package. Check files that harnesses load as instructions
(for example `AGENTS.md`, `CLAUDE.md`, and `.cursor/rules/`) outside
`.xp-agent-skills/doc/` for passages that repeat the proposed rules.
For each match, show an optional cleanup hunk alongside the path to
the rule document that covers it. Preserve local exceptions, narrower
scopes, and instructions the document does not cover, including in an
existing `## Workspace rules` section. Where the file needs a reference,
propose a short pointer. If there are cleanup hunks, ask “Would you like
to apply these duplicate-rule cleanups?” Allow setup to proceed if the
user declines.

### Install approved files

Create `.xp-agent-skills/doc/` and write only approved outputs to the
paths above. For Bash, install the driver at
`.xp-agent-skills/bin/run-chain.sh` and make it executable. Preserve
job records in `.xp-agent-skills/runs/` and `.xp-agent-skills/runs.tsv`.
Create the temporary folder `.xp-agent-skills/tmp/` and, when it is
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
  `setsid`, `flock` and an executable `.xp-agent-skills/bin/run-chain.sh`.
- Check the temporary folder and its `.gitignore`.

Keep checks read-only. Do not create, install or pull anything. Tool
environments are checked on first use. Report unavailable environments by
name. If the allocator environment is unavailable, mark its checks pending
and skip its configuration prompt. Otherwise, for the allocator only, if
`YUHOME` is unset or the config is missing or invalid, offer to configure
it now and follow the guide only on approval.

### Update workspace instructions

List the actual paths of accepted, installed rules and selected custom
rules in `AGENTS.md`. Include any existing version the user kept active.
Replace an existing `## Workspace rules` pointer in place, preserving
surrounding guidance. Otherwise insert it after `## Instruction priority`
or, if absent, right after the title.

```markdown
## Workspace rules

- At session start, read and apply the workspace rules in
  `.xp-agent-skills/doc/environment.md`, `.xp-agent-skills/doc/data.md`,
  `.xp-agent-skills/doc/jobs.md`, `.xp-agent-skills/doc/tmp.md`, and `.xp-agent-skills/doc/slides.md`.
- Use `/ask-xiuqi` to choose the appropriate pipeline workflow.
```

Merge the following rule into the workspace's existing behavior section,
matching its heading and list style. If the rule is already present, keep
it. If there is no behavior section, add one after the workspace rules.
Preserve the workspace's other instructions.

```markdown
## Behavior

- When referring to a file, always write its full absolute path as plain text. Never hyperlink it.
```

Apply only cleanup hunks selected during comparison, using installed rules
as the source of truth. Skip hunks whose rule was declined or changed
during review.

### Verify the test slide and report

Follow [test-slide instructions](references/test-slide.md) for the installed
host on every run, including refresh and interrupted setup. Delegate to one
slide author and record the actual outcome.

Report installed files, setup checks and harness instruction changes grouped
by workspace. Do not commit. The workspace owner decides whether to version
`.xp-agent-skills/` and `AGENTS.md`.
