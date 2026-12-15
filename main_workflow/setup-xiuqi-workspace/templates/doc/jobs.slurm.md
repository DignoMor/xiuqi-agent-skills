# Workspace job rule

This file is the single source of truth for how pipeline jobs are generated,
submitted, and tracked in this workspace. Agent instructions and skills refer
to it as the **workspace job rule** and speak only of the **job generator**,
**generated jobs**, **submission**, **dependency edges**, **job IDs**, and
**job records**; this file says what each one is here.

Job runner: **slurm**.

## Leaf layout

| Term | In this workspace |
| --- | --- |
| Job generator | `gen_slurm.sh` in the leaf, invoking `buddingScripts slurm` |
| Generated-job folder | `slurm/` in the leaf |
| Generated job | `slurm/<job>.slurm` |
| Job logs | the `#SBATCH -o` / `-e` paths, normally `slurm/<job>.out` and `slurm/<job>.err` |
| Ignored generated files | `slurm/*.slurm`, `slurm/*.out`, `slurm/*.err` |

Generated jobs are regenerated from the template `.sh`, `lists/`, and the job
generator, never edited by hand. How the leaf's tool environment is
activated depends on its manager in the workspace environment rule: for a
`conda` environment, pass it to the generator's Conda flag
(`--conda_environment`; confirm with `buddingScripts slurm --help`). The
generator activates nothing else, so for a `uv` or `docker` environment the
template activates or wraps it as that rule's section for the manager says,
and the generator gets no environment flag. Docker environments also need
Docker and the image on the compute nodes.

## Submission

- Submit each job with its working directory set to the leaf's `slurm/`
  folder: `(cd "<leaf>/slurm" && sbatch --parsable <job>.slurm)`. Passing
  `slurm/<job>.slurm` from the parent does not set the working directory, and
  relative log paths resolve from it; check that output/error directives and
  any `--chdir` override keep logs in `slurm/`.
- The job ID is the number `sbatch --parsable` prints (`<id>;<cluster>` on
  multi-cluster setups: keep the ID part).
- A dependency edge is `--dependency=afterok:<id>[:<id>...]` naming every
  required producer's job ID. Producers may be pending or running jobs from
  earlier submissions.
- Cancel with `scancel <id>`.

## Recovering a failed branch

1. Trace affected consumers from the submitted job IDs and dependency edges,
   including downstream consumers. Check current states in the job records.
   For each pending attempt tied to a failed or superseded producer, cancel
   that specific job or array task and verify it has stopped before replacing
   it. Keep independent jobs running. A failed dependency stays failed even
   if its producer is requeued. [Slurm dependency semantics](https://slurm.schedmd.com/sbatch.html#OPT_dependency)
2. Preserve terminal attempts’ logs before reusing their output paths. After
   repair and regeneration, submit the producer and affected consumers in
   dependency order. Build each consumer’s afterok edges from the replacement
   IDs and every other required active producer. Verify outputs for producers
   reused from completed runs.
3. Record each original and replacement ID and the submitted dependency edges
   in the session as each submission succeeds. Check outstanding edges with
   `scontrol show job <id>`. Slurm removes satisfied edges, so use producer
   records to verify those that have already cleared. If recovery is
   interrupted, reconcile recorded IDs and scheduler state before resuming.

## Job records

Use Slurm for current job status. Create a separate persistent job ledger
only if the user requests one.

- `squeue -u "$USER"` lists active jobs, with the scheduler's reason for
  pending ones. Ordinary queue delay is not a failure.
- `sacct` gives terminal states and exit codes. Inspect `sacct --helpformat`
  for supported fields. Request allocation-level records (`-X`) and exclude
  `.batch`, `.extern`, and other step records from job counts; keep array task
  identities and requeued attempts distinct.
- For a time window, query `sacct -u "$USER" -S <start> -E <end>` and filter on
  the actual `End` field: the query also returns jobs that merely overlapped
  the window.
- Disappearance from `squeue` alone is not success, and `COMPLETED` alone is
  not a green pipeline run; `/pipeline-finish` owns that verdict.
- Inside a job, `$SLURM_JOB_ID` is its job ID.
