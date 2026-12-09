### `uv` environments

A `uv` environment is a virtual environment at `<workspace>/.venvs/<name>/`,
created and maintained with `uv`. Activate it with
`source .venvs/<name>/bin/activate`, or run a tool directly as
`.venvs/<name>/bin/<tool>`.

In a job, activate it in the template before the first tool runs, using the
absolute workspace path: `source "<workspace>/.venvs/<name>/bin/activate"`.

An approved change goes through `uv`, never bare `pip`, which a `uv`
environment does not contain: create with
`uv venv .venvs/<name> --python <version>` and install with
`uv pip install --python .venvs/<name>/bin/python <package>`.

| Environment | Provides | Skills | Notes |
| --- | --- | --- | --- |
