#!/usr/bin/env python3
"""Read-only scan of a pipeline workspace for retired artifacts and stale scratch.

Prints one tab-separated row per finding:

    class  action  path  detail

`path` is relative to the workspace. `action` is one of:

- `delete`   disposable and reconstructable; delete after the user confirms
- `ask`      possibly user content or job records; delete only on an explicit yes
- `fix`      edit in place as `detail` says, after the user confirms
- `route:<skill>`  owned by that skill; report it and do not touch it here

The scan never changes the workspace. Git-tracked files are never `delete`.
"""

import argparse
import os
import re
import subprocess
import sys
import time

ENV_DIRS = {'.venv', '.venvs', '.conda', 'node_modules', '.git', '.scope-repositories'}
# Directories that hold records or user material: never descended into.
PROTECTED = {'.artifacts', '.archive', 'snapshots', 'slurm', 'bash'}
KNOWN_ROOT_DOT = {
    '.git', '.gitignore', '.agents', '.claude', '.codex', '.cursor', '.artifacts', '.archive',
    '.scratch', '.tmp', '.codex-tmp', '.venv', '.venvs', '.conda', '.xiuqi-agent-skills',
    '.scope-repositories', '.pytest_cache', '.vscode', '.zed', '.aws', '.hippo.md',
}
RULE_DOCS = {'environment.md', 'data.md', 'jobs.md', 'slides.md', 'tmp.md'}
PRESENT_FILES = {'plot.md', 'slide.md', 'render.sh', 'plot.py', 'index.html', 'serve.py', 'README.md'}
PRESENT_DIRS = {'figures', 'verification', 'verification-slides', 'snapshots'}
PRESENT_PATTERNS = (re.compile(r'^plot_[A-Za-z0-9_]+\.py$'),
                    re.compile(r'^plot_[A-Za-z0-9_]+\.provenance\.json$'))
GITIGNORE_LINES = ['.scratch/', '.archive/', '.artifacts/', 'slurm/*.slurm', 'slurm/*.out',
                   'slurm/*.err', 'bash/*.sh', 'bash/*.out', 'bash/*.err', '__pycache__/',
                   '*.py[cod]', '.pytest_cache/', '*.tmp', '.*.tmp.*']
RULE_CANDIDATES = [
    (re.compile(r'conda (activate|run)'), 'environment activation; owned by the environment rule'),
    (re.compile(r'\b(sbatch|squeue|sacct)\b'), 'Slurm commands; owned by the job rule'),
    (re.compile(r'YuLabDataAllocator(\.py)? (get|ls|allocate|delete)'), 'resolver procedure; owned by the data rule'),
    (re.compile(r'^## Tool environments', re.M), 'environment list; owned by the environment rule'),
    (re.compile(r'generated `slurm/`'), 'runner-specific scope definition; the job rule names the generated-job folder'),
]

rows = []


def emit(cls, action, path, detail):
    rows.append((cls, action, path, detail))


def read(path):
    try:
        with open(path, encoding='utf-8', errors='replace') as handle:
            return handle.read()
    except OSError:
        return ''


class Tracked:
    """Answers whether a path is tracked by its nearest enclosing Git repository."""

    def __init__(self):
        self.cache = {}

    def repo_of(self, path):
        current = os.path.dirname(os.path.abspath(path))
        while True:
            if os.path.exists(os.path.join(current, '.git')):
                return current
            parent = os.path.dirname(current)
            if parent == current:
                return None
            current = parent

    def committed(self, path):
        """An index entry alone does not establish the current spec is committed."""
        if not self(path):
            return False
        repo = self.repo_of(path)
        return subprocess.run(
            ['git', '-C', repo, 'diff', '--quiet', 'HEAD', '--', os.path.relpath(path, repo)],
            capture_output=True,
        ).returncode == 0

    def __call__(self, path):
        repo = self.repo_of(path)
        if repo is None:
            return False
        if repo not in self.cache:
            try:
                out = subprocess.run(['git', '-C', repo, 'ls-files', '-z'], capture_output=True,
                                     text=True, check=True).stdout
                paths = set()
                for p in out.split('\0'):
                    # Record each tracked file and every directory above it.
                    while p and p not in paths:
                        paths.add(p)
                        p = os.path.dirname(p)
                self.cache[repo] = paths
            except (OSError, subprocess.CalledProcessError) as error:
                sys.exit(f'Cannot verify tracked files in {repo}: {error}')
        return os.path.relpath(os.path.abspath(path), repo) in self.cache[repo]


STALE_SECONDS = [14 * 86400]


def age_days(path):
    """Days since `path`, or any directory under it, last changed.

    Directory mtimes move whenever an entry is created, renamed, or removed, so
    only directories are stat-ed; the walk stops at the first recent one and
    reports that age. Scratch trees can hold 10^5 files on slow filesystems.
    """
    now = time.time()
    try:
        newest = os.lstat(path).st_mtime
    except OSError:
        return 0
    if os.path.isdir(path) and not os.path.islink(path):
        for root, dirs, _ in os.walk(path):
            try:
                newest = max(newest, os.lstat(root).st_mtime)
            except OSError:
                pass
            if now - newest < STALE_SECONDS[0]:
                break
    return (now - newest) / 86400


def report_stale(ws, category, path, stale_days):
    """Verify file activity in shortlisted trees before proposing deletion."""
    if age_days(path) < stale_days:
        return

    def raise_error(error):
        raise error

    rel = os.path.relpath(path, ws)
    now = time.time()
    try:
        newest = os.lstat(path).st_mtime
        if os.path.isdir(path) and not os.path.islink(path):
            for root, dirs, files in os.walk(path, onerror=raise_error):
                for name in dirs + files:
                    newest = max(newest, os.lstat(os.path.join(root, name)).st_mtime)
                    if now - newest < stale_days * 86400:
                        return
    except OSError as error:
        emit(category, 'ask', rel, 'could not verify last activity: %s' % error)
        return
    age = (now - newest) / 86400
    if age >= stale_days:
        emit(category, 'delete', rel, 'untouched %d days' % age)


def frontmatter(text):
    match = re.match(r'^---\n(.*?)\n---', text, re.S)
    fields = {}
    if match:
        for line in match.group(1).splitlines():
            if ':' in line:
                key, value = line.split(':', 1)
                fields[key.strip()] = value.strip()
    return fields


def spec_status(text):
    match = re.search(r'^## Status\s*\n+\s*`?([A-Za-z]+)`?', text, re.M)
    return match.group(1) if match else None


def scan_rules(ws, tracked):
    doc = os.path.join(ws, '.xiuqi-agent-skills', 'doc')
    if not os.path.isdir(doc):
        emit('rule-doc', 'route:setup-xiuqi-workspace', '.xiuqi-agent-skills/doc/', 'not installed')
        return None
    env = read(os.path.join(doc, 'environment.md'))
    if not env:
        emit('rule-doc', 'route:setup-xiuqi-workspace', '.xiuqi-agent-skills/doc/environment.md', 'missing')
    elif re.search(r'^Environment manager:', env, re.M):
        emit('rule-doc', 'route:setup-xiuqi-workspace', '.xiuqi-agent-skills/doc/environment.md',
             'single-manager layout (retired by per-environment Manager cells)')
    elif not re.search(r'^## Managers', env, re.M):
        emit('rule-doc', 'route:setup-xiuqi-workspace', '.xiuqi-agent-skills/doc/environment.md',
             'tool and other-environments tables (retired by per-manager environment tables)')
    data = read(os.path.join(doc, 'data.md'))
    if not data:
        emit('rule-doc', 'route:setup-xiuqi-workspace', '.xiuqi-agent-skills/doc/data.md', 'missing')
    elif not re.search(r'^Data manager:', data, re.M):
        emit('rule-doc', 'route:setup-xiuqi-workspace', '.xiuqi-agent-skills/doc/data.md',
             'no Data manager line (retired single-resolver rule)')
    jobs = read(os.path.join(doc, 'jobs.md'))
    runner = None
    if not jobs:
        emit('rule-doc', 'route:setup-xiuqi-workspace', '.xiuqi-agent-skills/doc/jobs.md', 'missing; workspace predates the job rule')
    else:
        match = re.search(r'^Job runner: \*\*(\w+)\*\*', jobs, re.M)
        runner = match.group(1) if match else None
    if not os.path.isfile(os.path.join(doc, 'tmp.md')):
        emit('rule-doc', 'route:setup-xiuqi-workspace', '.xiuqi-agent-skills/doc/tmp.md',
             'missing; workspace predates the temporary file rule')
    pointer = workspace_pointer(ws)
    for name in sorted(os.listdir(doc)):
        path = os.path.join(doc, name)
        if '{{' in read(path):
            emit('rule-doc', 'route:setup-xiuqi-workspace', '.xiuqi-agent-skills/doc/' + name, 'unrendered placeholder')
        if name not in RULE_DOCS and '`.xiuqi-agent-skills/doc/%s`' % name not in pointer:
            action = 'ask' if tracked(path) is False else 'route:setup-xiuqi-workspace'
            emit('rule-doc', action, '.xiuqi-agent-skills/doc/' + name,
                 'no current template produces this file (for example a retired environment.<manager>.md variant)')
    chain = os.path.join(ws, '.xiuqi-agent-skills', 'bin', 'run-chain.sh')
    if os.path.exists(chain) and runner and runner != 'bash':
        emit('rule-doc', 'delete', '.xiuqi-agent-skills/bin/run-chain.sh',
             'chain driver installed but the job runner is %s' % runner)
    return runner


def workspace_pointer(ws):
    text = read(os.path.join(ws, 'AGENTS.md'))
    section = re.search(r'^## Workspace rules\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    return section.group(1) if section else ''


def scan_agents(ws):
    pointer = workspace_pointer(ws)
    if not pointer:
        emit('agents-md', 'route:setup-xiuqi-workspace', 'AGENTS.md', 'no ## Workspace rules section')
    elif 'Read every file under `.xiuqi-agent-skills/doc/`' in pointer:
        emit('agents-md', 'route:setup-xiuqi-workspace', 'AGENTS.md',
             'workspace pointer loads the entire rule directory')
    elif os.path.isfile(os.path.join(ws, '.xiuqi-agent-skills', 'doc', 'jobs.md')) and 'jobs.md' not in pointer:
        emit('agents-md', 'route:setup-xiuqi-workspace', 'AGENTS.md',
             'review whether the installed job rule should be active')


def scan_harness_file(path, relative):
    parts = relative.split(os.sep)
    cursor_rule = any(parts[i:i + 2] == ['.cursor', 'rules'] for i in range(len(parts) - 2))
    if parts[-1] not in ('AGENTS.md', 'CLAUDE.md') and not (
            cursor_rule and relative.endswith(('.md', '.mdc'))):
        return
    for line_number, line in enumerate(read(path).splitlines(), 1):
        for pattern, why in RULE_CANDIDATES:
            if pattern.search(line):
                emit('agents-md', 'route:setup-xiuqi-workspace', '%s:%d' % (relative, line_number),
                     'possible repeated rule: ' + why)


def walk(ws):
    """Yield (root, dirs, files) for active workspace directories, pruning environments and protected sidecars."""
    for root, dirs, files in os.walk(ws):
        dirs[:] = [d for d in dirs if d not in ENV_DIRS and d not in PROTECTED
                   and not (root == ws and d in ('.xiuqi-agent-skills', '.tmp', '.codex-tmp'))]
        yield root, dirs, files


def scan_tree(ws, runner, stale_days, tracked):
    rel = lambda p: os.path.relpath(p, ws)
    top_level = set()
    for root, dirs, files in walk(ws):
        base = os.path.basename(root)

        if base == '.scratch':
            dirs[:] = []
            for name in sorted(os.listdir(root)):
                path = os.path.join(root, name)
                if name == 'handoffs' and os.path.isdir(path):
                    scan_handoffs(ws, root, path, stale_days, tracked)
                    continue
                if not tracked(path):
                    report_stale(ws, 'scratch', path, stale_days)
            continue

        if base in ('__pycache__', '.pytest_cache'):
            dirs[:] = []
            if not tracked(root):
                emit('cache', 'delete', rel(root), 'regenerable cache')
            continue

        for name in files:
            path = os.path.join(root, name)
            scan_harness_file(path, rel(path))
            if name.endswith('.tmp') or re.match(r'^\..*\.tmp\.', name):
                if age_days(path) >= stale_days and not tracked(path):
                    emit('temp', 'delete', rel(path), 'temporary file untouched %d days' % age_days(path))

        if 'PLAN.md' in files:
            plan = read(os.path.join(root, 'PLAN.md'))
            fields = frontmatter(plan)
            if fields.get('scope_role') == 'top-level':
                top_level.add(fields.get('top_level_scope', ''))
            contract = fields.get('plan_contract', '1')
            if contract in ('1', '2', '3'):
                emit('plan-contract-' + contract, 'route:improve-scope', rel(os.path.join(root, 'PLAN.md')),
                     'earlier PLAN layout, use /improve-scope migrate')
            if '.git' in os.listdir(root) and fields.get('scope_role') not in (None, 'top-level'):
                emit('nested-git', 'route:improve-scope', rel(os.path.join(root, '.git')),
                     'use /improve-scope migrate for repository inside a %s scope' % fields.get('scope_role'))
            if os.path.isdir(os.path.join(root, '.git')) and fields.get('scope_role') == 'top-level':
                scan_gitignore(ws, root, runner)
        if '.gitmodules' in files:
            emit('nested-git', 'route:improve-scope', rel(os.path.join(root, '.gitmodules')), 'submodules are retired, use /improve-scope migrate')

        scan_leaf(ws, root, files, runner, tracked)
        scan_present(ws, root, dirs, files)

        for name in files:
            if name.endswith('.sh') or root.endswith(os.sep + 'lists'):
                path = os.path.join(root, name)
                if os.path.basename(root) in ('slurm', 'bash'):
                    continue
                if 'YuLabDataAllocator.py' in read(path):
                    emit('retired-entrypoint', 'route:align-to-plan', rel(path),
                         'calls YuLabDataAllocator.py; use the YuLabDataAllocator entrypoint')
    return top_level


def scan_handoffs(ws, scratch, handoffs, stale_days, tracked):
    scope = os.path.dirname(scratch)
    for name in sorted(os.listdir(handoffs)):
        path = os.path.join(handoffs, name)
        if not name.endswith('.md'):
            continue
        spec = os.path.join(scope, 'spec', name)
        status = spec_status(read(spec)) if os.path.exists(spec) else None
        if status in ('Ready', 'Implemented') and tracked.committed(spec):
            emit('handoff', 'delete', os.path.relpath(path, ws),
                 'spec/%s is committed as %s; the specification stage of /am-i-crazy should have closed this handoff' % (name, status))
        elif age_days(path) >= stale_days:
            emit('handoff', 'ask', os.path.relpath(path, ws),
                 '%s; handoff still open but untouched %d days' % ("spec/" + name + " is " + status if status else "no matching spec", age_days(path)))


def scan_leaf(ws, root, files, runner, tracked):
    if runner not in ('slurm', 'bash'):
        return
    old = 'bash' if runner == 'slurm' else 'slurm'
    has_new, has_old = 'gen_%s.sh' % runner in files, 'gen_%s.sh' % old in files
    rel = lambda p: os.path.relpath(p, ws)
    if has_old:
        target = 'route:align-to-plan'
        why = 'old-runner generator (tracked source); removed when the leaf is aligned' if has_new else \
              'leaf not yet migrated to the %s runner' % runner
        emit('old-runner', target, rel(os.path.join(root, 'gen_%s.sh' % old)), why)
    folder = os.path.join(root, old)
    if has_new and os.path.isdir(folder):
        # Generated jobs and logs record what actually ran: report the folder, never delete it.
        emit('old-runner', 'route:align-to-plan', rel(folder) + '/',
             'kept as a record of %s runs; the leaf now generates %s/' % (old, runner))


def scan_present(ws, root, dirs, files):
    if 'index.html' not in files or not ({'plot.md', 'slide.md', 'slides.md'} & set(files)):
        return
    rel = lambda p: os.path.relpath(p, ws)
    if 'slides.md' in files:
        emit('present-results', 'route:present-results', rel(os.path.join(root, 'slides.md')),
             'legacy outline name; rename to slide.md' + (' (both exist)' if 'slide.md' in files else ''))
    for name in files:
        if name.startswith('.') or name in PRESENT_FILES or name == 'slides.md':
            continue
        if any(p.match(name) for p in PRESENT_PATTERNS):
            continue
        emit('present-results', 'ask', rel(os.path.join(root, name)), 'stray file in a fixed results layout')
    for name in dirs:
        if not name.startswith('.') and name not in PRESENT_DIRS:
            emit('present-results', 'ask', rel(os.path.join(root, name)), 'stray folder in a fixed results layout')
    verification = os.path.join(root, 'verification')
    if os.path.isdir(verification):
        runs = sorted(d for d in os.listdir(verification) if os.path.isdir(os.path.join(verification, d)))
        for name in runs[:-2]:
            emit('present-results', 'delete', rel(os.path.join(verification, name)),
                 'verification run older than the two newest')
    if 'snapshots' in dirs:
        dirs.remove('snapshots')


def scan_gitignore(ws, root, runner):
    """Flag ignore lines whose absence lets generated or scratch files into a commit here."""
    other = {'slurm': 'bash/', 'bash': 'slurm/'}.get(runner)
    present = set(read(os.path.join(root, '.gitignore')).split())
    missing = [line for line in GITIGNORE_LINES
               if line not in present and not (other and line.startswith(other))]
    if missing:
        emit('gitignore', 'fix', os.path.relpath(os.path.join(root, '.gitignore'), ws),
             'tracked; append from the scope-modeling Git guide and commit: ' + ' '.join(missing))


def scan_root(ws, stale_days, tracked, top_level):
    for name in (os.path.join('.xiuqi-agent-skills', 'tmp'), '.tmp', '.codex-tmp'):
        folder = os.path.join(ws, name)
        if os.path.isdir(folder):
            for entry in sorted(os.listdir(folder)):
                path = os.path.join(folder, entry)
                if entry != '.gitignore' and not tracked(path):
                    report_stale(ws, 'temp', path, stale_days)
    for name in sorted(os.listdir(ws)):
        if name.startswith('.') and name not in KNOWN_ROOT_DOT:
            emit('unknown', 'ask', name, 'unrecognised workspace sidecar; no current skill writes it')
    bare = os.path.join(ws, '.scope-repositories')
    if os.path.isdir(bare) and top_level:
        # Bare repositories live at .scope-repositories/<top_level_scope>.git.
        for root, dirs, _ in os.walk(bare):
            for name in sorted(d for d in dirs if d.endswith('.git')):
                scope = os.path.relpath(os.path.join(root, name[:-4]), bare)
                if scope not in top_level:
                    emit('nested-git', 'route:improve-scope',
                         os.path.relpath(os.path.join(root, name), ws),
                         'use /improve-scope migrate to inspect storage, no top-level PLAN names %s; likely a flattened subscope\'s bare repository' % scope)
            dirs[:] = [d for d in dirs if not d.endswith('.git')]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('workspace', help='workspace root (the directory holding AGENTS.md)')
    parser.add_argument('--stale-days', type=float, default=14,
                        help='scratch and temp entries untouched this long are stale (default 14)')
    args = parser.parse_args()
    STALE_SECONDS[0] = args.stale_days * 86400
    ws = os.path.abspath(args.workspace)
    if not os.path.isdir(ws):
        sys.exit('not a directory: %s' % ws)
    tracked = Tracked()
    runner = scan_rules(ws, tracked)
    scan_agents(ws)
    top_level = scan_tree(ws, runner, args.stale_days, tracked)
    scan_root(ws, args.stale_days, tracked, top_level)
    # Verify all removal candidates before publishing any. Keep routing and
    # fix notices even for paths that contain tracked files.
    findings = [row for row in rows if row[1] not in ('delete', 'ask')
                or not tracked(os.path.join(ws, row[2]))]
    out = sys.stdout
    out.write('class\taction\tpath\tdetail\n')
    for row in findings:
        out.write('\t'.join(row) + '\n')


if __name__ == '__main__':
    main()
