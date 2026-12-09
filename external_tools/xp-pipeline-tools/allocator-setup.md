# YuLabDataAllocator setup

Guided setup of the YuLabDataAllocator config on the current machine. The
[config documentation](https://dignomor.github.io/xp-pipeline-tools-doc/yulab-config/)
is the source of truth for locations and shape; check it when the installed
version differs from the one this guide was written for (0.1.0a2).

| File | Location | Who creates it |
| --- | --- | --- |
| Config | `$YUHOME/.YuLabDataAllocator/config.json` | the user, through this guide |
| SQLite DB | `~/.YuLabDataAllocator/YuLabDataAllocator.db` (under `$HOME`, not `$YUHOME`) | the tool, on first use |

The config is a JSON object with a required `drives` map from drive name to an
absolute directory path that exists:

```json
{
  "drives": {
    "YU01": "/data/drive1",
    "YU02": "/data/drive2"
  }
}
```

The DB records each allocation by drive name, so a drive name the DB already
uses must stay in the config with the same meaning.

## Procedure

Every command runs in the `xp-pipeline-tools` environment (see the workspace
environment rule).

1. **Diagnose.** Load the config the way the tool does:

   ```bash
   python -c 'from YuLabDataAllocator import ConfigHandler, default_config_path; p = default_config_path(); ConfigHandler(p); print(p)'
   ```

   A printed path means the config is valid and setup is done. Otherwise
   name the failing requirement from the error: `YUHOME` unset, config file
   missing, config not valid JSON or wrong shape, or a drive path that is
   not absolute or does not exist.
2. **Prompt the user.** Report the failing requirement and ask whether to
   set up the config now. When the user declines, stop and report that
   `allocate`, `get`, and `delete` stay unavailable until it is set up.
3. **Set `YUHOME`** when it is unset. Ask the user for the directory, then
   ask them to add `export YUHOME=<dir>` to their shell profile and start a
   new shell, or offer to append the line to the profile they name. Append
   only with explicit confirmation. For the rest of this session, prefix the
   remaining commands with `YUHOME=<dir>`.
4. **Collect drive names from the DB.** When the DB exists, read the drive
   names it already records, read-only:

   ```bash
   python -c 'import sqlite3; from YuLabDataAllocator import default_db_path; c = sqlite3.connect(f"file:{default_db_path()}?mode=ro", uri=True); print(sorted(r[0] for r in c.execute("SELECT DISTINCT drive_name FROM data_location")))'
   ```

   Every name it prints must appear in the new config.
5. **Collect drives.** Ask the user for each drive's name and directory,
   proposing the DB names from step 4 and the entries of any existing
   config. Expand `~` and environment variables to absolute paths and check
   that each directory exists. For a missing directory, report it and ask
   whether to create it; create it only on confirmation.
6. **Write the config.** Show the complete JSON, and for an existing config
   the diff against it, and ask for confirmation. Then create
   `$YUHOME/.YuLabDataAllocator/` and write `config.json`.
7. **Verify.** Rerun the step 1 check and `YuLabDataAllocator ls`. Setup is
   done when the check prints the config path and `ls` exits successfully.
   Report the config path, its drives, and whether the `YUHOME` export
   still has to be added to the shell profile.
