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

Workspace rules that several skills share live outside any one skill, in
`<workspace>/.xp-agent-skills/doc/*.md`. This skill installs them from
[templates/doc/](templates/doc/) and makes `AGENTS.md` point at them, so that
`AGENTS.md` stays short and skills can refer to a rule by name instead of
repeating it.

Rule documents currently shipped:

| Template | Installed path | Referred to as |
| --- | --- | --- |
| `templates/doc/environment.md` + `templates/doc/environment/<manager>.md` | `.xp-agent-skills/doc/environment.md` | the **workspace environment rule** |
| `templates/doc/data.<manager>.md` | `.xp-agent-skills/doc/data.md` | the **workspace data rule** |
| `templates/doc/jobs.<runner>.md` | `.xp-agent-skills/doc/jobs.md` | the **workspace job rule** |
| `templates/doc/slides.md` | `.xp-agent-skills/doc/slides.md` | the **workspace slide host** |
| `templates/doc/tmp.md` | `.xp-agent-skills/doc/tmp.md` | the **workspace temporary file rule** |

Templates follow three naming patterns:

- `<rule>.<manager>.md` — a complete variant of one rule. Exactly one variant
  per rule is installed, as `<rule>.md`.
- `<rule>.md` with a `<rule>/` folder beside it — a shared body whose
  placeholders are filled from the files in `<rule>/`. The result is
  installed as `<rule>.md`; the files in the folder are never installed on
  their own.
- Any other `<name>.md` — installed under its own name.

The environment rule is one shared body, `environment.md`, holding the
manager policy, the default environment, the environments grouped by the
manager that owns each, and the policies for combining and missing
environments. Supported managers are `uv`, `conda`, and `docker`. They
work side by side: one workspace can hold environments under all three.
What an environment holds limits its manager, and the workspace picks one
default manager per kind:

| Kind | Managers | Default when available |
| --- | --- | --- |
| `python` | `uv`, `conda` | `uv` |
| `binary` | `docker`, `conda` | `docker` |

The body's placeholders are `{{AVAILABLE_MANAGERS}}` (the available
managers as a comma-separated list of code spans, in the order `uv`,
`conda`, `docker`), `{{PYTHON_DEFAULT}}` and `{{BINARY_DEFAULT}}` (the
confirmed default manager for each kind, or `none`), and
`{{ENVIRONMENTS}}`, which is filled from two sources:

- [templates/doc/environment/catalog.md](templates/doc/environment/catalog.md)
  — the **shipped environments**: one row per environment a tool skill
  uses, with the executables it provides and its skill. All are `python`.
- `templates/doc/environment/<manager>.md` — one section per manager,
  saying how its environments are resolved and activated and ending with
  the header of its environment table
  (`| Environment | Provides | Skills | Notes |`).

To render it, write the manager sections in the order `uv`, `conda`,
`docker`, separated by a blank line, and append each manager's rows
directly under its table header: shipped rows first, in catalog order, then
workspace-local rows. A shipped row takes **Provides** and **Skills** from
the catalog. A manager with no rows is left out.

Tool skills name only an environment (for example `xp-pipeline-tools`); the
installed rule says whether that name is a `uv` virtual environment under
`.venvs/`, a Conda environment, or a Docker image, and what it provides.

The data rule says how abstract data paths map to paths on the current
machine and which operations change the data setup. Skills speak only of
abstract data paths and data setup changes. It has one template per data
manager:

- `yulab-data-allocator` — paths resolve through `YuLabDataAllocator`
  (`get`, `ls`, `allocate`, `delete`).
- `path` — paths resolve as `<data root>/<abstract path>` under one fixed
  directory; the template's `{{DATA_ROOT}}` placeholder is filled with that
  directory at install time.

The job rule says how a leaf's jobs are generated, submitted with their
dependency edges, and tracked. Skills speak only of the job generator,
generated jobs, submission, job IDs, and job records. It has one template per
job runner:

- `slurm` — `gen_slurm.sh` generates `slurm/*.slurm`; jobs go to Slurm with
  `afterok` dependencies and are tracked with `squeue` and `sacct`.
- `bash` — `gen_bash.sh` generates `bash/*.sh`; jobs run as detached chains on
  this machine through the chain driver
  [templates/bin/run-chain.sh](templates/bin/run-chain.sh), installed as
  `.xp-agent-skills/bin/run-chain.sh`, which records every job in the run
  ledger `.xp-agent-skills/runs.tsv`. The driver is installed only for this
  runner.

The temporary file rule says what a temporary file is and sends every one
to the temporary folder `.xp-agent-skills/tmp/`, one subfolder per task, so
that cleanup is one directory. Skills speak only of temporary files and the
temporary folder. It has one template, `tmp.md`, with no variants and no
placeholders. Files that another rule or skill owns, such as job records
and scope sidecars, are listed there as not temporary.

## Procedure

0. **Choose the site setup.** Ask: "Do you want Cornell BioHPC setup?"
   - **No:** follow the usual procedure below unchanged.
   - **Yes:** read [references/cornell-biohpc.md](references/cornell-biohpc.md)
     and apply its site-specific adjustments to the procedure below.
   Ask this before manager checks or installation proposals. On refresh,
   propose the previously recorded choice from the installed environment
   rule (`Site setup: Cornell BioHPC`); do not infer the choice solely from
   the machine hostname.

1. **Define the workspace.** Use the directory that holds `AGENTS.md` (the
   current working directory by default). Confirm the path with the user
   before writing anything.
2. **Check the managers and confirm the defaults.** Run `uv --version`,
   `conda --version`, and `docker info`, and report each manager as
   available or missing. For a missing `uv` or `conda`, offer to install it
   now, showing the command and the install location. On yes, install it
   for the current user without root, then rerun its check; on no, it
   stays missing. Download installers into a task subfolder of
   `<workspace>/.xp-agent-skills/tmp/`, as the workspace temporary file
   rule template describes, and delete it afterwards. Follow the
   installer's current documentation; at the time of writing:
   - `uv`: `curl -LsSf https://astral.sh/uv/install.sh | sh`, which
     installs into `~/.local/bin`.
   - `conda`: Miniforge, with a prefix the user confirms (default
     `~/miniforge3`):
     `curl -LO "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"`
     then `bash Miniforge3-$(uname)-$(uname -m).sh -b -p <prefix>`. Ask
     separately before running `conda init`, which edits the user's shell
     startup files.

   A missing Docker is only reported: installing it needs root and is left
   to the machine's administrator. Installing a manager never creates the
   default `.venv` or any environment.

   Then confirm the result with the user; never settle it silently: the
   list of available managers, the default `python` manager (`uv` or
   `conda`), and the default `binary` manager (`docker` or `conda`). A
   default must be available. Propose the defaults of an installed current
   rule when they are still available, otherwise `uv` and `docker` when
   available, otherwise `conda`. When no manager of a kind is available,
   record its default as `none` and report that environments of that kind
   cannot be used until one is installed.
   The default `.venv` is always a `uv` environment, so when `uv` stays
   missing, also report that the default environment cannot be created or
   changed. Plain `venv` is not a supported manager.

   Repeat this whole step on every rerun. An installed rule's available
   managers and defaults are only proposals: rerun the three checks, report
   what changed since the installed copy (a manager that appeared or
   disappeared), and ask the user to confirm the list and both defaults
   again, even when nothing changed.
3. **Choose the environments.** Record a manager for every shipped
   environment with an available manager for its kind: propose the default `python` manager for each and ask
   which use the other one instead.
   Then ask whether the workspace uses other environments that no skill
   ships, and record for each its name, what it holds (`python` or
   `binary`), the executables it provides, the skills that use it if any,
   a note on what it is used for, and its manager, proposing the default
   manager for its kind. Never record a manager that the kind does not
   allow or that is not available.
   Also ask for a note on any shipped environment, such as a pinned
   version. An installed `.xp-agent-skills/doc/environment.md` overrides
   those proposals:
   - a current rule (it has a `## Managers` section): the table each
     shipped environment sits in, its **Notes**, and every workspace-local
     row, which is always carried forward unless the user removes it;
   - an older rule with a **Manager** column: each row's manager. Rows of
     its other-environments table become workspace-local rows, with **Used
     for** as the note; ask what each provides;
   - an older rule with an `Environment manager:` line: that manager for
     every shipped environment. Any environments it lists beyond the
     shipped ones (local edits) are proposed as workspace-local rows with
     that manager;
   - a `venv` manager in either: propose `uv`. The environment folder under
     `.venvs/` is the same and is kept as it is, with no rebuild;
   - a row under `Unavailable environments`: carry its kind, previous manager,
     and notes forward. When a compatible manager returns, propose restoring
     the previous manager if available, otherwise the current default;
   - a manager that its kind does not allow, such as `docker` for a
     shipped environment, or that is no longer available: ask the user to
     pick an allowed replacement if available, and report that the
     environment must then be rebuilt under the workspace environment rule.
     This skill never rebuilds it.

   When no manager is available for a kind, continue with data and job setup.
   Append a `### Unavailable environments` table to `{{ENVIRONMENTS}}` for
   affected rows, retaining Environment, Provides, Skills, and Notes and
   adding Kind and Previous manager (use `—` for a new row). These rows
   have no active manager. Render an empty available-manager list as `none`.

   A shipped environment added to the catalog since the installed copy has
   no installed default; confirm its manager when available instead of adding it silently.
4. **Confirm how data is managed.** Ask the user which data manager the
   workspace uses; never pick one silently:
   - `yulab-data-allocator` — use `YuLabDataAllocator` as the resolver.
   - `path` — use one plain data root directory. Ask for its absolute path,
     expand `~` and environment variables, and check that it exists. When it
     is missing, report that and ask whether to use it anyway; do not create
     it without confirmation.

   When `.xp-agent-skills/doc/data.md` is already installed, read its
   `Data manager:` line (and `Data root:` line for `path`) and propose those
   values as the default. An installed copy without a `Data manager:` line
   is the older YuLabDataAllocator rule.
5. **Choose the job runner.** Ask the user how the workspace runs jobs; never
   pick one silently:
   - `slurm` — submit to a Slurm cluster.
   - `bash` — run detached on this machine, with no scheduler.

   When `.xp-agent-skills/doc/jobs.md` is already installed, read its
   `Job runner:` line and propose that value as the default. A workspace
   without one has been running Slurm; propose `slurm`. Switching runner
   leaves existing leaves with the old job generator and generated-job
   folder: report that each leaf is migrated on its next `/align-to-plan`
   pass.
   Ask which slide host to use: **Google Slides** or **local slide deck**.
   On refresh propose the installed preference. Fill `{{SLIDE_HOST}}` in
   the slides rule with the confirmed label and include it in the comparison.

6. **Render and compare.** Render `environment.md` by filling its
   placeholders as described above. Render the chosen data variant (replace every
   `{{DATA_ROOT}}` in `data.path.md` with the confirmed data root). Check
   that no `{{...}}` placeholder remains. Compare each rendered rule, the
   chosen `jobs.<runner>.md`, and for `bash` the chain driver with their
   installed copies, and every other template with the installed file of
   the same name. Never install a variant that was not chosen, or a file
   from a `<rule>/` folder on its own.
   Also report any installed file in `.xp-agent-skills/doc/` or
   `.xp-agent-skills/bin/` that no chosen template produces, and ask before
   removing it. Report new, unchanged, and differing files; for differing
   files show the diff and ask whether to overwrite it, since the user may
   have local edits that must be carried into the template, or into the
   workspace-local rows, instead of being lost. Switching data manager,
   job runner, a default manager, or any environment's manager always shows as a difference;
   confirm the switch explicitly.

   Include the proposed behavior and workspace rules edits from step 9 in the same diff
   package. For each retained custom rule, ask whether to include its path
   in the pointer. Preserve prior explicit choices on refresh. Check workspace files that LLM harnesses load as instructions
   (for example `AGENTS.md`, `CLAUDE.md`, and `.cursor/rules/`) outside
   `.xp-agent-skills/doc/` for passages that repeat the proposed rules.
   For each match, show an optional cleanup hunk alongside the path to
   the rule document that covers it. Preserve local exceptions, narrower
   scopes, and instructions the document does not cover, including in an
   existing `## Workspace rules` section. Where the file needs a reference,
   propose a short pointer. If there are cleanup hunks, ask “Would you like
   to apply these duplicate-rule cleanups?” Allow setup to proceed if the
   user declines.
7. **Install.** Create `<workspace>/.xp-agent-skills/doc/` and write the
   approved files: the rendered environment rule as `environment.md`, the
   chosen (rendered) `data.<manager>.md` as `data.md`, the chosen
   `jobs.<runner>.md` as `jobs.md`, and other templates under their own
   names. For `bash`, also write the chain driver to
   `.xp-agent-skills/bin/run-chain.sh` and make it executable. Leave
   `.xp-agent-skills/runs/` and `runs.tsv` alone: they are job records.
   Create the temporary folder `.xp-agent-skills/tmp/` and, when it is
   missing, its `.gitignore` holding the single line `*`. Leave whatever
   the folder already holds alone.
8. **Check the setup.** Without changing anything, check what the installed
   rules themselves depend on and report each as present or missing: the
   default `.venv` at the workspace root; every manager that owns an
   environment (it must be among the available managers from step 2; for
   `slurm`, report Docker on compute nodes as unchecked);
   the data resolver —
   `YuLabDataAllocator --help` and its config check (the Diagnose step of
   the YuLabDataAllocator setup guide in `/xp-pipeline-tools`) in the
   `xp-pipeline-tools` environment for `yulab-data-allocator`, or the data
   root for `path`; and the job runner — `sbatch --version`, `squeue`, and
   `sacct` for `slurm`, or `setsid`, `flock`, and an executable
   `.xp-agent-skills/bin/run-chain.sh` for `bash`; and the temporary
   folder with its `.gitignore`. Do not create, install,
   or pull anything; tool environments are checked when a skill first uses
   them. The one exception is the allocator config: when `YUHOME` is unset
   or the config is missing or invalid, prompt the user to set it up now
   and, on yes, follow that guide.
   Report unavailable environments by name. If the allocator environment is
   unavailable, mark its checks as pending and skip its configuration prompt.
9. **Point AGENTS.md at the rules.** Ensure `AGENTS.md` contains the section
   illustrated below, listing the actual paths of the accepted, installed
   rules and any custom rules selected in step 6. Reconcile the list after
   review, including an existing version if the user keeps it active. Insert it after the `## Instruction priority` section when one
   exists, otherwise right after the title. Replace an existing
   `## Workspace rules` pointer in place, preserving surrounding guidance.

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

10. Apply the cleanup hunks the user selected in step 6, using the rule
    documents actually installed as the source of truth. Skip any hunk
    whose matching rule was declined or changed during review.
11. **Delegate the test slide.** Spawn one slide-authoring subagent for the
    installed host. Give it the matching skill below, the workspace path,
    and the matching entry from `<workspace>/artifact_lock.json` if present.
    Use stable keys `setup/hello-world/local` and `setup/hello-world/google`.
    Each value is an object with exactly one locator: `{"path": "..."}`
    relative to the workspace root, or `{"url": "..."}` for Google Drive.
    If an older setup has only a host-specific test record, adopt its
    existing locator before dispatch. Ask it to invoke that skill
    and deliver one presentation-ready welcome slide titled “Hello world”.
    The worker owns composition, authoring and visual review. Ask it to
    inspect the rendered slide at presentation size and correct any visible
    layout issues before returning the locator and verification results.

    - **local slide deck** — invoke `xiuqi-slide-deck` with the destination
      `.xp-agent-skills/slide-tests/local/` under this workspace. Return the
      editable deck path and the companion deck validator's results.
      Record the workspace-relative path to the HTML entry point. In Git
      workspaces ensure the local payload is ignored and untracked.
    - **Google Slides** — invoke `google-slide-deck` with the connected
      account. Give the worker the workspace lock path and its Google key
      so it can record the returned URL as soon as the presentation exists. Have it reopen that URL and verify
      the editable title after authoring.

    To save a locator, lock the workspace root directory with an exclusive
    flock, read the latest JSON object (start with an empty object for a new
    lock), update only the selected key, and atomically replace the file
    before releasing the lock. Surface invalid JSON without overwriting it.
    In a Git workspace, stage the lock for the owner's normal commit
    workflow. Setup also works before the workspace has a Git repository.

    On refresh, give the worker a verification-only assignment for the
    recorded deck. Preserve user edits. After an interrupted setup, ask it
    to inspect the saved artifact and finish only missing work. Confirm
    replacement before recreating a missing test. Keep the locator and
    preference if access fails. Keep verification status in a separate host-specific note under
    `.xp-agent-skills/slide-tests/` for the chosen host and report any
    connector, delegation or rendering checks that could not run.
12. **Report** the installed files, setup check results, and harness
    instruction file changes grouped by workspace. Do not commit; the workspace
    owner decides whether `.xp-agent-skills/` and `AGENTS.md` are versioned.

## Maintaining rule documents

Edit the template in this skill, then rerun the skill in every workspace to
refresh the installed copies. Manager-independent environment text, such as
the kind table and the combining policy, lives once in `environment.md`;
only how one manager resolves and activates an environment belongs in
`environment/<manager>.md`, which starts with its
``### `<manager>` environments`` heading and ends with the table header. A
tool skill's environment, its executables, and its skill name are recorded
as one row in `environment/catalog.md`. Data
rule changes that do
not depend on the manager, such as the abstract data path conventions, must
be made in every `data.<manager>.md` variant, and job rule changes that do not
depend on the runner, such as the terms it defines, in every
`jobs.<runner>.md` variant. Skills that depend on a rule name it (for example
"follow the workspace environment rule") and never copy its content.
