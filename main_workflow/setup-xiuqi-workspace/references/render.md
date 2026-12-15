# Preview generic workspace rules

From the installed skill directory, run
`python3 scripts/render.py "<workspace>"` with one JSON object on standard
input. Use the confirmed workspace directory. The CLI reads bundled templates
and installed files and writes JSON to standard output. It never installs
files, probes managers or chooses settings.

## Prepare the input

Use only confirmed decisions. This example assumes the user accepted the
Python default for every shipped environment except PyGV.

```json
{
  "managers": ["uv", "conda", "docker"],
  "python": "uv",
  "binary": "docker",
  "shipped": {"PyGV": {"manager": "conda", "notes": "pin v2"}},
  "local": [
    {"name": "align", "kind": "binary", "provides": "`align`",
     "skills": "—", "notes": "local aligner"}
  ],
  "data": "path",
  "root": "/data/example",
  "runner": "bash",
  "host": "local slide deck",
  "credit": false
}
```

- List all available managers. Set each kind's default to `null` only when
  no compatible manager is available.
- The helper reads the [catalog](../templates/doc/environment/catalog.md).
  Omit a shipped name only if its confirmed assignment matches the default
  and it has no notes or history to retain. Use bare names as keys.
- Pass all retained local rows in their intended order. Use single-line
  Markdown cells for provides, skills and notes. Escape literal pipes.
  Omitted managers inherit the kind default. For unavailable rows supply
  `"previous": "conda"` or the actual previous manager, omitting the field
  for new rows. Omitted notes and missing history render as `—`.
- Set `data` to `path` with the expanded absolute `root`, or use
  `yulab-data-allocator` and omit `root`. Set `runner` to `bash` or `slurm`.
  Use the confirmed host label and set `credit` to true only on opt-in.

## Review the preview

Keys are paths relative to the workspace's `.xiuqi-agent-skills/`. Each has
`content` and a `status` of `new`, `unchanged` or `changed`. Changed files
also have a unified `diff`. Resolve errors before proceeding.

Installed copies are comparison inputs only. Check for lost notes, omitted
rows and local edits. Correct the input and rerun as needed. If custom edits
require changes beyond template settings, compare the final adjusted content
again before asking for approval. Check for extra files and review harness
instructions separately as directed in [Render and compare](../SKILL.md#render-and-compare).
