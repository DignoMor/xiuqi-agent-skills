### `docker` environments

A `docker` environment is a local Docker image tagged with the listed name.
It is never activated: wrap each tool command in `docker run`. Mount every
host directory a command reads or writes at the same path inside the
container, so paths resolved by the workspace data rule work unchanged:

```bash
docker run --rm -u "$(id -u):$(id -g)" \
  -v "$PWD":"$PWD" -w "$PWD" \
  -v "<dir>":"<dir>" \
  <name> <tool> ...
```

Add one `-v "<dir>":"<dir>"` per directory outside the workspace that the
command touches, for example the data root or the parent of each resolved
input and output.

In a job, write the wrapper around each tool command in the template. The
job runs wherever the workspace job rule puts it, so Docker and the image
must be available there, not only on the machine that submits it.

| Environment | Provides | Skills | Notes |
| --- | --- | --- | --- |
