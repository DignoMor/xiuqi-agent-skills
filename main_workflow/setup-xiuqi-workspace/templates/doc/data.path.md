# Workspace data rule

This file is the single source of truth for locating pipeline data in this
workspace. Agent instructions and skills refer to it as the **workspace data
rule**, speak only of **abstract data paths** and **data setup changes**, and
leave the resolver mechanism to this file.

Data manager: **path**.

Data root: `{{DATA_ROOT}}`

## Abstract data paths

- An abstract data path is a machine-independent, `/`-separated path. A scope's data root is
  the abstract path identical to the scope path.
- An abstract data path `<path>` resolves to `{{DATA_ROOT}}/<path>`. There is
  no other mapping; do not look for a resolver tool.
- Discover paths by listing directories under the data root.
- Resolve in the Bash caller at runtime, for example
  `data_root='{{DATA_ROOT}}'` followed by `"${data_root}/<path>"`, and pass
  resolved paths to Python as arguments. Keep the data root in one variable
  per script; never scatter it through scripts or lists.
- For a run-keeping scope, append `/<run>` to the resolved scope root.
- Resolving a path does not prove it exists. Check existence separately.

## Data setup changes

Creating or removing a scope's data directory (for example `mkdir` or
`rm -r` of `{{DATA_ROOT}}/<scope path>`) changes the data setup. Ask for explicit confirmation before doing either,
unless the invoking skill carries that authorization. Writing outputs inside
an existing scope data directory is not a data setup change.
