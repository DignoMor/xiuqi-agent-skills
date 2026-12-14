# Cornell BioHPC setup

Read `/programs/ai_pipelines/AGENTS.md` before checks or installation
proposals. If it is unavailable, ask for its contents before completing
this branch. Use its current site guidance rather than copying the entire
site manual into workspace rules.

Apply the usual setup procedure with these adjustments. The generic
templates and non-BioHPC setup remain unchanged.
These adjustments replace the corresponding generic instructions for this
branch, including manager validation on refresh. Install the same
`environment.md`, `data.md`, and `jobs.md` under `.xiuqi-agent-skills/doc/`;
do not install this reference or create a separate BioHPC rules directory.

## Execution context first

After confirming the workspace, [choose the job runner](../SKILL.md#choose-the-job-runner)
before choosing environment managers. For Slurm, establish the cluster and
read its guide as directed by the site AGENTS.md. Reuse this choice later
instead of asking twice. Leave slide preferences until after data setup.

## Environment rule

- Record `Site setup: Cornell BioHPC` in the rendered environment rule.
- For this branch, support `apptainer` for binary environments and propose
  it as the binary default. Keep the existing Python manager choices.
  For Slurm jobs, do not offer Docker as an environment manager. For direct
  server execution, Docker remains an option subject to site restrictions.
- Honor the site's stated Apptainer availability. Do not run the generic
  `docker info` check for Slurm setup. If checking Docker for direct server
  execution, use `docker1`, and render Docker wrappers with `docker1` and
  the site's mount restrictions. Follow site installation guidance instead
  of the generic Conda installer proposal.
- Adapt the rendered kind table, available-manager list, defaults, and
  combining instructions to these choices. Add an `apptainer` section only
  when it owns environments, using the usual environment table columns.
  Record each environment's absolute image path and pinned source/version
  when known in its Notes. An Apptainer environment resolves to that image
  and runs with `apptainer exec`, with explicit binds and a working
  directory appropriate to the job. It is not activated. Do not treat a
  Docker image tag as an existing Apptainer image.
- Preserve existing environment rows and notes. Propose migration of Docker
  environments used in Slurm to Apptainer, showing the change for approval;
  setup does not build, pull, or convert images. Report missing images as
  pending environment preparation.

## Data and jobs

- Validate the proposed data root and image paths against the site and
  cluster storage guidance. Distinguish shared storage from node-local
  scratch, and record required staging and result copy-back in the rendered
  job rule. Do not assume the submitting host's `/workdir` is available on
  compute nodes.
- Adapt the rendered Slurm rule's environment paragraph to Apptainer
  wrappers and image access, removing its Docker-on-compute-nodes advice.
  Replace the setup check's Docker-on-compute-nodes caveat with a report of
  any unverified compute-node image or data access.
- Preserve the site's execution policy in the rendered job rule: prepare
  scripts and submission commands for manual execution; do not submit jobs
  or start containers as part of setup.

## Persist and review

Include pointers to the site AGENTS.md and selected cluster guide in the
installed rules so later sessions consult the same guidance. Show all
site-specific rendering changes in the normal comparison step. Preserve
site instructions when removing duplicated AGENTS.md text; only replace
text whose meaning is retained in the installed rules.

When switching back to usual setup, show removal of the site-specific
adjustments and resolve any Apptainer rows explicitly through the usual
manager-migration procedure. Never silently drop them.
