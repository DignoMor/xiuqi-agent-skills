### `conda` environments

A `conda` environment is an installed Conda environment with the listed
name, holding Python packages, binaries, or both. Activate it with
`conda activate <name>`, or use `conda run -n <name> <tool>` in
noninteractive shells.

In a job, let the job generator activate it when the workspace job rule says
the generator can; otherwise activate it in the template before the first
tool runs:
`source "$(conda info --base)/etc/profile.d/conda.sh" && conda activate <name>`.

| Environment | Provides | Skills | Notes |
| --- | --- | --- | --- |
