#!/usr/bin/env python3
"""Validate a results deck and its reproducible figure layout."""
from pathlib import Path
import re
import runpy


TOP_LEVEL_FILES = {'plot.md', 'slide.md', 'render.sh', 'plot.py', 'index.html', 'serve.py', 'README.md'}
TOP_LEVEL_DIRECTORIES = {'figures', 'verification', 'snapshots'}  # snapshots/ is user-managed and never inspected
PLOT_SCRIPT = re.compile(r'^plot_[A-Za-z0-9_]+\.py$')
PROVENANCE = re.compile(r'^plot_[A-Za-z0-9_]+\.provenance\.json$')
FIGURE_REFERENCE = re.compile(r'^[ \t]*Figure:[ \t]*`?([^`\s]+)`?', re.M)


def layout(folder, outline):
    """Enforce the fixed presentation artifact folder structure."""
    errors = []
    for entry in sorted(folder.iterdir()):
        name = entry.name
        if name.startswith('.'):
            continue
        if entry.is_dir():
            if name not in TOP_LEVEL_DIRECTORIES:
                errors.append(f'Unexpected directory: {name}')
        elif not (name in TOP_LEVEL_FILES or PLOT_SCRIPT.match(name) or PROVENANCE.match(name)):
            errors.append(f'Unexpected top-level file: {name}')
    for name in ('plot.md', 'slide.md', 'index.html', 'serve.py', 'README.md'):
        if not (folder / name).is_file():
            errors.append(f'Missing required file: {name}')
    for script in folder.glob('plot_*.py'):
        if not (folder / f'{script.stem}.provenance.json').is_file():
            errors.append(f'Missing provenance record for {script.name}')
    for provenance in folder.glob('plot_*.provenance.json'):
        if not (folder / f"{provenance.name.split('.')[0]}.py").is_file():
            errors.append(f'Orphan provenance record: {provenance.name}')
    if list(folder.glob('plot_*.py')) and not (folder / 'plot.py').is_file():
        errors.append('Missing plot.py entrypoint for per-plot scripts')
    figures = folder / 'figures'
    for reference in FIGURE_REFERENCE.findall(re.sub(r'<!--.*?-->', '', outline, flags=re.S)):
        name = Path(reference).name
        if not (figures / name).is_file():
            errors.append(f'Figure referenced by slide.md is missing from figures/: {name}')
    return errors


if __name__ == '__main__':
    validator = Path(__file__).resolve().parents[2] / 'xiuqi-slide-deck/scripts/validate_deck.py'
    if not validator.is_file():
        validator = Path(__file__).resolve().parents[3] / 'slide_skills/xiuqi-slide-deck/scripts/validate_deck.py'
    if not validator.is_file():
        raise SystemExit('Install xiuqi-slide-deck alongside present-results to validate this deck.')
    raise SystemExit(runpy.run_path(str(validator))['main'](layout))
