# Configure the workspace environment rule

Apply the selected site's overrides throughout, including on refresh.

## Check managers

Run `uv --version`,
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

## Confirm defaults

Confirm the result with the user; never settle it silently: the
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

Repeat manager checks and confirmation on every rerun. An installed rule's available
managers and defaults are only proposals: rerun the three checks, report
what changed since the installed copy (a manager that appeared or
disappeared), and ask the user to confirm the list and both defaults
again, even when nothing changed.

## Choose environments

Use the [catalog](../templates/doc/environment/catalog.md) for shipped
environments (all Python). If an environment rule exists, read
[refresh and migration](environment-refresh.md) before proposing assignments.
Installed choices override the following defaults where compatible.

Record a manager for every shipped environment with a compatible manager
available. Propose the default Python manager and ask which environments
should use the other available Python manager, if any.

Then ask whether the workspace uses other environments that no skill
ships, and record for each its name, what it holds (`python` or
`binary`), the executables it provides, the skills that use it if any,
a note on what it is used for, and its manager, proposing the default
manager for its kind. Never record a manager that the kind does not
allow or that is not available.
Also ask for a note on any shipped environment, such as a pinned
version.

When no manager is available for a kind, continue with data and job setup.

## Render the rule

Fill [the shared template](../templates/doc/environment.md) using the
confirmed choices. Resolve template paths relative to the skill directory.

The body's placeholders are `{{AVAILABLE_MANAGERS}}` (the available
managers as a comma-separated list of code spans, in the order `uv`,
`conda`, `docker`), `{{PYTHON_DEFAULT}}` and `{{BINARY_DEFAULT}}` (the
confirmed default manager for each kind, or `none`), and
`{{ENVIRONMENTS}}`, which is filled from two sources:

- [templates/doc/environment/catalog.md](../templates/doc/environment/catalog.md)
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

Append a `### Unavailable environments` table to `{{ENVIRONMENTS}}` for
affected rows, retaining Environment, Provides, Skills, and Notes and
adding Kind and Previous manager (use `—` for a new row). These rows
have no active manager. Render an empty available-manager list as `none`.
