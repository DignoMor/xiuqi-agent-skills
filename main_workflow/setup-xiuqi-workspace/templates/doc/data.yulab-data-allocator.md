# Workspace data rule

This file is the single source of truth for locating pipeline data in this
workspace. Agent instructions and skills refer to it as the **workspace data
rule**, speak only of **abstract data paths** and **data setup changes**, and
leave the resolver mechanism to this file.

Data manager: **yulab-data-allocator**.

Resolver: **`YuLabDataAllocator`**, in the `xp-pipeline-tools` environment
(see the workspace environment rule). Use the `YuLabDataAllocator`
entrypoint; `YuLabDataAllocator.py` is retired.

When `YUHOME` is unset or the allocator config
(`$YUHOME/.YuLabDataAllocator/config.json`) is missing or invalid, prompt the
user to set it up and follow the YuLabDataAllocator setup guide in
`/xp-pipeline-tools`.

## Abstract data paths

- An abstract data path is a machine-independent, `/`-separated path. A scope's data root is
  the abstract path identical to the scope path.
- Inspect `YuLabDataAllocator --help` and the subcommand help before building
  a workflow.
- Discover paths with `YuLabDataAllocator ls --root <root>`; resolve one with
  `YuLabDataAllocator get <path>`.
- Resolve in the Bash caller at runtime and pass resolved paths to Python as
  arguments. Never write machine-specific paths into scripts or lists.
- The resolver maps scope paths, not run folders. For a run-keeping scope,
  append `/<run>` to the resolved scope root.
- A successful `get` does not prove the resolved path exists. Check
  existence separately.

## Data setup changes

`YuLabDataAllocator allocate <path>` and `YuLabDataAllocator delete <path>`
change the data setup. Ask for explicit confirmation before running either,
unless the invoking skill carries that authorization.
Authorized data setup changes include the allocator metadata updates
required for those paths, even when stored outside the source workspace.
