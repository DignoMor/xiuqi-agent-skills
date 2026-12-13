# Refresh environment assignments

Use the installed environment rule to propose assignments. Preserve local
rows unless the user removes them.

- With a `## Managers` section, use each shipped environment's table to
  identify its manager. Preserve its Notes and every workspace-local row.
- With a **Manager** column, use each row's manager. Convert the other
  environments table to local rows, use **Used for** as the note and ask
  what each provides.
- With an `Environment manager:` line, propose that manager for every
  shipped environment. Propose any additional entries as local rows
  under the same manager.

Resolve each row against confirmed availability and site policy.

- For legacy `venv`, propose `uv`. Keep the folder under `.venvs/` intact
  without rebuilding it.
- For rows under `Unavailable environments`, retain kind, previous manager
  and notes. When a compatible manager returns, propose the previous
  manager if available and compatible, otherwise the current default.
- For an active manager that is unavailable or incompatible with the kind
  (such as Docker for a shipped environment), ask the user to choose an
  allowed replacement if available. Explain that changing managers requires
  a rebuild under the workspace environment rule. Leave rebuilding to that
  workflow.
- For new catalog entries, confirm the manager when available. These
  environments have no installed assignment.
