# PyGV environment setup

Consult the [official documentation provenance](https://dignomor.github.io/PyGV-doc/provenance.md)
for the code version paired with the documentation. The documentation website
remains authoritative for compatibility and installation requirements.

The previously recorded environment uses Python 3.10 and `GenomeViewer` 0.0.0
from commit `0f7f1dd147983c7fbfe5cd33fedb674da37b9f56`, plus its declared
dependencies. Import the package as `pygv`.

For that pinned version, create the `PyGV` environment with Python 3.10 using
the manager the workspace environment rule
(`.xiuqi-agent-skills/doc/environment.md`) lists for `PyGV`, then install the commit archive inside
it so source and version metadata match. For a `uv` environment:

```bash
uv pip install --python .venvs/PyGV/bin/python https://codeload.github.com/DignoMor/PyGV/tar.gz/0f7f1dd147983c7fbfe5cd33fedb674da37b9f56
```

For a `conda` environment, run inside the activated environment:

```bash
python -m pip install https://codeload.github.com/DignoMor/PyGV/tar.gz/0f7f1dd147983c7fbfe5cd33fedb674da37b9f56
```

Check the intended documentation version before using this pinned command.
The workspace environment rule governs whether creating or rebuilding the
environment is permitted; ask before doing either.
