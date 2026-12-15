# Workspace job rule

This file is the single source of truth for how pipeline jobs are generated,
submitted, and tracked in this workspace. Agent instructions and skills refer
to it as the **workspace job rule** and speak only of the **job generator**,
**generated jobs**, **submission**, **dependency edges**, **job IDs**, and
**job records**; this file says what each one is here.

Job runner: **bash**. Jobs run as detached processes on this machine; there is
no scheduler.

## Leaf layout

| Term | In this workspace |
| --- | --- |
| Job generator | `gen_bash.sh` in the leaf, invoking `buddingScripts bash` |
| Generated-job folder | `bash/` in the leaf |
| Generated job | `bash/<job>.sh` |
| Job logs | `bash/<job>.out` and `bash/<job>.err`, written by the chain driver |
| Ignored generated files | `bash/*.sh`, `bash/*.out`, `bash/*.err` |

Generated jobs are regenerated from the template `.sh`, `lists/`, and the job
generator, never edited by hand. `buddingScripts bash` adds no environment
activation, so the template itself activates or wraps the leaf's tool
environment as the workspace environment rule's section for its manager
describes, before any tool runs.

## Submission

A submission is one **chain**: a batch of generated jobs run by
`.xiuqi-agent-skills/bin/run-chain.sh` in dependency order. Run every command
below from the workspace root.

1. Pick a batch name `YYYYMMDD-HHMMSS` and write
   `.xiuqi-agent-skills/runs/<batch>/chain.tsv`, one tab-separated row per job:

   ```text
   <id>	<scope>	<absolute path of the leaf's bash/ folder>	<job>.sh	<deps>
   ```

   `<id>` matches `[A-Za-z0-9._-]+` and is unique in the chain; `<deps>` is a
   comma-separated list of producer IDs in the same chain, or `-`.
2. Launch the chain detached:

   ```bash
   setsid nohup .xiuqi-agent-skills/bin/run-chain.sh -j <max parallel> \
     .xiuqi-agent-skills/runs/<batch>/chain.tsv \
     > .xiuqi-agent-skills/runs/<batch>/driver.log 2>&1 < /dev/null &
   ```

   `-j` defaults to 1. Raise it only as far as this machine's cores and memory
   hold that many of the chain's jobs at once, judged from the PLAN resources.
3. Read `driver.log`: a validation error there means nothing launched.
   A ledger failure identifies the batch, job, and event. The driver stops
   launching jobs, cancels outstanding work, and exits nonzero. Consult the
   driver log for events the ledger could not record.

- The job ID is `<batch>/<id>`.
- A dependency edge is a `<deps>` entry. A job starts only after every
  producer exits 0; dependents of a failed, skipped, or cancelled producer are
  skipped. Edges reach only jobs in the same chain: when a required producer
  is still active in an earlier chain, submit its dependents as a new chain
  once it has ended with exit 0.
- Each job runs `bash <job>.sh` with `bash/` as its working directory and
  `XP_JOB_ID` set to its job ID.
- Cancel a whole chain with `kill -TERM -- -<driver pid>` (the `pid` on its
  `submit` rows). Killing one job's `pid` fails that job and skips its
  dependents.

## Recovering a failed branch

1. Use the original chain.tsv and run ledger to identify the failed producer
   and its downstream consumers. Let the driver record their skips and keep
   independent jobs running. Before retrying a job, verify its old attempt is
   terminal and copy any existing stdout and stderr to the original batch
   directory under its job ID within that chain. The driver reuses the log paths.
2. After repair and regeneration, create a fresh batch for the producer and
   affected consumers with all required within-chain edges. If a consumer also
   needs an active producer in another chain, defer that consumer and its
   dependents. Submit them once their external producers have succeeded and
   their required outputs are verified.
3. Record the original and replacement batch/job IDs and the edges used. On
   resuming recovery, check the ledger for replacements already pending,
   running, or successfully completed before launching another chain.

## Job records

The **run ledger** `.xiuqi-agent-skills/runs.tsv` is the job record. The chain
driver appends to it; never edit it by hand. Columns:

```text
time  event  batch  job  scope  workdir  script  pid  exit  note
```

A job's state is its last event:

| Last event | State |
| --- | --- |
| `submit` | pending (waiting for producers or a free slot) |
| `start` | running while `ps -p <pid>` finds the process; otherwise lost (the driver was killed), which is a failure |
| `end` with `exit` 0 | completed |
| `end` with another `exit` | failed (`?` means the process ended without reporting a status) |
| `skip` | not run because a producer did not succeed |
| `cancel` | cancelled |

- For a time window, select the jobs whose `end`, `skip`, or `cancel` event
  time falls inside it.
- `completed` alone is not a green pipeline run; `/pipeline-finish` owns that
  verdict.
- Inside a job, `$XP_JOB_ID` is its job ID.
