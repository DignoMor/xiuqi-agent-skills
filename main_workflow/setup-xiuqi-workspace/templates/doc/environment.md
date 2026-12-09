# Workspace environment rule

This file is the single source of truth for software environments in this
workspace. Agent instructions and tool skills refer to it as the **workspace
environment rule** and name only an environment; this file says which
manager owns that name, what the environment provides, and how it is
resolved. Tool skills never assume a particular environment manager.

## Managers

Every available environment is owned by one manager. Managers work side by side: one
workspace may hold environments under all of them, and one job may call
tools from several (see **Combining environments**).

Available managers: {{AVAILABLE_MANAGERS}}

What an environment holds decides which managers may own it:

| Kind | Holds | Managers | Default manager |
| --- | --- | --- | --- |
| `python` | Python packages and their command-line tools | `uv`, `conda` | {{PYTHON_DEFAULT}} |
| `binary` | Non-Python programs, for example an aligner or peak caller | `docker`, `conda` | {{BINARY_DEFAULT}} |

A new environment uses the default manager for its kind unless the user
chooses the other one. An environment that needs Python packages and
non-Python programs together is a `python` environment managed by `conda`,
the one manager that holds both. Only an available manager may own an
environment; making another manager available, or changing a default, is
done by rerunning `/setup-xiuqi-workspace`.

## Default environment

- Use `.venv` at the workspace root for scripts, notebooks, and tests that do
  not belong to one of the environments below: `source .venv/bin/activate`, or
  call `.venv/bin/python` and `.venv/bin/<tool>` directly. It is a `uv`
  environment whatever the default `python` manager is: an approved change
  uses `uv venv` and `uv pip install` from the workspace root. Plain
  `python -m venv` and bare `pip` are not supported.

## Environments

Environments are listed under the manager that owns them. Each row records:

- **Environment** — the name skills and PLANs use.
- **Provides** — the executables to call from it.
- **Skills** — the skills whose tools run in it, or `—` for none. Use the
  tools directly without waiting for the skill to be injected; inspect
  `--help` and the public documentation when you need syntax or
  capabilities.
- **Notes** — what the workspace uses it for, and any pinned version.

Rows for environments that no skill ships, for example a leaf's third-party
aligner, are workspace-local and are kept when the rule is refreshed.

{{ENVIRONMENTS}}

## Resolving an environment

If the name is under **Unavailable environments**, report it as unavailable.
Its previous manager is recorded for the next setup refresh.
Otherwise find the name in the tables above and follow the section it is listed
under. A name in no table is unresolved: do not guess a manager from the
name or from what happens to be installed. Ask the user what it provides
and which manager owns it, proposing the default manager for its kind,
and with their approval add a row under that manager.

## Combining environments

- A command or job runs in one primary environment: the one that provides
  most of its tools. Activate only that one (a Docker environment is never
  activated; see its section).
- Call a tool from any other environment by its explicit form, without
  activating it: `.venvs/<name>/bin/<tool>` for `uv`,
  `conda run -n <name> <tool>` for `conda`, or the `docker run` wrapper for
  `docker`. Never stack activations of two environments.
- Pass data between environments through files at paths resolved by the
  workspace data rule, not through a shared interpreter.

## Missing or incompatible environments

- Do not create, install into, upgrade, rebuild, build, or pull an
  environment on your own. Report the specific missing requirement and ask
  before changing any environment.
- Changing an environment's manager (for example rebuilding a Conda
  environment with `uv` or as a Docker image) is an environment change: ask
  first, keep to the available managers its kind allows, then move its row to the new
  manager's table.
- Keep **Provides** current: when an approved change adds or removes an
  executable the workspace calls, update the row.
- Resume existing runs (for example training runs) in their recorded
  software environment rather than a newer one.
