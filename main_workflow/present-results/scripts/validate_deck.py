#!/usr/bin/env python3
"""Validate a results deck and its reproducible figure layout."""
from pathlib import Path, PureWindowsPath
import json
import re
import runpy
import argparse
import sys


TOP_LEVEL_FILES = {'plot.md', 'slide.md', 'slides.md', 'render.sh', 'plot.py', 'index.html', 'serve.py', 'README.md'}
TOP_LEVEL_DIRECTORIES = {'figures', 'verification', 'verification-slides', 'snapshots'}  # snapshots/ is user-managed and never inspected
PLOT_SCRIPT = re.compile(r'^plot_[A-Za-z0-9_]+\.py$')
PROVENANCE = re.compile(r'^plot_[A-Za-z0-9_]+\.provenance\.json$')
FIGURE_REFERENCE = re.compile(r'^[ \t]*Figure:[ \t]*(.*)$', re.M)


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def figure_error(folder, name):
    if (not nonblank(name) or PureWindowsPath(name).name != name
            or name == '..' or '\x00' in name):
        return f'expected a bare figure filename, got {name!r}'
    path = folder / 'figures' / name
    if not path.is_file():
        return f'missing figure: {name}'
    if not path.stat().st_size:
        return f'empty figure: {name}'


def provenance_errors(record):
    try:
        data = json.loads(record.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        return [f'cannot read JSON: {exc}']
    if not isinstance(data, dict):
        return ['expected a JSON object']

    errors = []
    inputs = data.get('inputs')
    if not isinstance(inputs, list) or not inputs:
        errors.append('inputs must be a nonempty list')
    else:
        for index, item in enumerate(inputs):
            if not isinstance(item, dict) or not nonblank(item.get('path')):
                errors.append(f'inputs[{index}] requires a nonblank path')
                continue
            digest = item.get('sha256')
            if not nonblank(digest) or not re.fullmatch(r'[0-9a-fA-F]{64}', digest):
                errors.append(f'inputs[{index}].sha256 must contain 64 hex digits')
    steps = data.get('transformations')
    if not isinstance(steps, list) or not all(map(nonblank, steps)):
        errors.append('transformations must be a list of nonblank strings')
    if not nonblank(data.get('command')):
        errors.append('command must be a nonblank string')
    outputs = data.get('outputs')
    if not isinstance(outputs, list) or not outputs:
        errors.append('outputs must be a nonempty list')
    else:
        for index, name in enumerate(outputs):
            error = figure_error(record.parent, name)
            if error:
                errors.append(f'outputs[{index}]: {error}')
    return errors


def folder_errors(folder, required):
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
    for name in required:
        if not (folder / name).is_file():
            errors.append(f'Missing required file: {name}')
    return errors


def plot_errors(folder, *, require_scripts=False):
    errors = []
    scripts = list(folder.glob('plot_*.py'))
    if require_scripts and not scripts:
        errors.append('Plots-only validation requires at least one plot_<id>.py with provenance')
    for script in scripts:
        if not (folder / f'{script.stem}.provenance.json').is_file():
            errors.append(f'Missing provenance record for {script.name}')
    for provenance in folder.glob('plot_*.provenance.json'):
        if not (folder / f"{provenance.name.split('.')[0]}.py").is_file():
            errors.append(f'Orphan provenance record: {provenance.name}')
        errors.extend(f'{provenance.name}: {error}' for error in provenance_errors(provenance))
    if scripts and not (folder / 'plot.py').is_file():
        errors.append('Missing plot.py entrypoint for per-plot scripts')
    if (scripts or (folder / 'plot.py').is_file()) and not (folder / 'render.sh').is_file():
        errors.append('Missing render.sh for generated plots')
    return errors


def layout(folder, outline, google=False, *, slides_only=False):
    required = ['README.md']
    if not google:
        required.extend(['index.html', 'serve.py'])
    if not slides_only:
        required.append('plot.md')
    errors = folder_errors(folder, required)
    if not slides_only:
        errors.extend(plot_errors(folder))
    for reference in FIGURE_REFERENCE.findall(re.sub(r'<!--.*?-->', '', outline, flags=re.S)):
        name = reference.strip()
        if name.startswith('`') and name.endswith('`'):
            name = name[1:-1]
        error = figure_error(folder, name)
        if error:
            errors.append(f'slide.md: {error}')
    return errors


if __name__ == '__main__':
    if '--plots-only' in sys.argv[1:]:
        parser = argparse.ArgumentParser(description='Validate generated plots without a deck.')
        parser.add_argument('--plots-only', action='store_true')
        parser.add_argument('folder', type=Path)
        folder = parser.parse_args().folder
        if not folder.is_dir():
            parser.error(f'Missing results folder: {folder}')
        errors = folder_errors(folder, ['plot.md', 'README.md'])
        errors.extend(plot_errors(folder, require_scripts=True))
        if errors:
            raise SystemExit('\n'.join(errors))
        if (folder / 'index.html').exists():
            print('Existing HTML deck may be stale. Rebuild it to refresh embedded figures.')
        raise SystemExit(0)
    if '--google' in sys.argv[1:]:
        parser = argparse.ArgumentParser()
        parser.add_argument('--google', action='store_true')
        parser.add_argument('outline', type=Path)
        parser.add_argument('--results-dir', type=Path, help='Local results folder (defaults to outline directory)')
        parser.add_argument('--slides-only', action='store_true')
        args = parser.parse_args()
        outline = args.outline
        if outline.name != 'slide.md' or not outline.is_file():
            parser.error('Supply an existing slide.md outline')
        folder = args.results_dir or outline.parent
        if not folder.is_dir():
            parser.error(f'Missing results folder: {folder}')
        errors = layout(folder, outline.read_text(), google=True, slides_only=args.slides_only)
        if errors:
            raise SystemExit('\n'.join(errors))
        raise SystemExit(0)
    validator = Path(__file__).resolve().parents[2] / 'xiuqi-slide-deck/scripts/validate_deck.py'
    if not validator.is_file():
        validator = Path(__file__).resolve().parents[3] / 'slide_skills/xiuqi-slide-deck/scripts/validate_deck.py'
    if not validator.is_file():
        raise SystemExit('Install xiuqi-slide-deck alongside present-results to validate this deck.')
    main = runpy.run_path(str(validator))['main']
    if '--slides-only' in sys.argv[1:]:
        from functools import partial
        raise SystemExit(main(layout, slides_only_check=partial(layout, slides_only=True)))
    raise SystemExit(main(layout))
