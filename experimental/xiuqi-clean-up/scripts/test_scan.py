"""Check the cleanup recommendations in isolated workspaces."""
import csv
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest


SCRIPT = Path(__file__).with_name('scan.py')


class ScannerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git('init', '-q')

    def git(self, *args):
        subprocess.run(['git', '-c', 'user.name=Test', '-c', 'user.email=test@example.org',
                        *args], cwd=self.root, check=True)

    def write(self, name, text=''):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def scan(self, *args):
        output = subprocess.check_output(
            [sys.executable, '-I', SCRIPT, self.root, *args], text=True)
        return {(row['class'], row['action'], row['path'])
                for row in csv.DictReader(output.splitlines(), delimiter='\t')}

    def test_legacy_plans_and_submodules_route_to_scope_migration(self):
        self.write('scope/PLAN.md', '# Legacy plan')
        self.write('scope/.gitmodules')
        findings = self.scan()
        self.assertIn(('plan-contract-1', 'route:improve-scope', 'scope/PLAN.md'), findings)
        self.assertIn(('nested-git', 'route:improve-scope', 'scope/.gitmodules'), findings)

    def test_only_earlier_numbered_plans_route_to_migration(self):
        for version in (1, 2, 3, 4):
            self.write(f'v{version}/PLAN.md', f'---\nplan_contract: {version}\n---\n')
        findings = {row for row in self.scan() if row[0].startswith('plan-contract-')}
        self.assertEqual(findings, {
            (f'plan-contract-{v}', 'route:improve-scope', f'v{v}/PLAN.md')
            for v in (1, 2, 3)
        })

    def test_presentation_layout_and_stray_material(self):
        for name in ('index.html', 'slide.md', 'serve.py', 'verification-slides/latest.json',
                     'plot_a.py', 'plot_a.provenance.json', 'notes.txt', 'slides.md'):
            self.write('deck/' + name)
        findings = {row for row in self.scan() if row[0] == 'present-results'}
        self.assertEqual(findings, {
            ('present-results', 'ask', 'deck/notes.txt'),
            ('present-results', 'route:present-results', 'deck/slides.md'),
        })

    def test_protected_trees_keep_job_records_but_route_old_runner(self):
        self.write('.xiuqi-agent-skills/doc/jobs.md', 'Job runner: **bash**')
        self.write('leaf/gen_bash.sh')
        for tree in ('leaf/slurm', 'leaf/bash', '.artifacts', '.archive', 'deck/snapshots',
                     '.xiuqi-agent-skills/runs', '.venv', '.venvs', '.conda', '.scope-repositories'):
            self.write(tree + '/__pycache__/entry')
        self.write('leaf/__pycache__/entry')
        findings = self.scan()
        self.assertIn(('old-runner', 'route:align-to-plan', 'leaf/slurm/'), findings)
        self.assertEqual({row for row in findings if row[1] in ('ask', 'delete')},
                         {('cache', 'delete', 'leaf/__pycache__')})

    def test_slides_rule_is_current_even_before_pointer_installation(self):
        self.write('.xiuqi-agent-skills/doc/slides.md', 'Preferred host: Google Slides')
        self.write('.xiuqi-agent-skills/doc/retired.md')
        self.assertEqual({p for _, action, p in self.scan() if action == 'ask'},
                         {'.xiuqi-agent-skills/doc/retired.md'})

    def test_tracked_content_excluded_from_delete_and_ask(self):
        self.write('.xiuqi-agent-skills/doc/jobs.md', 'Job runner: **slurm**')
        self.write('.xiuqi-agent-skills/bin/run-chain.sh')
        self.write('scope/.scratch/handoffs/tool.md')
        self.write('scope/spec/tool.md', '## Status\nReady')
        self.write('deck/index.html')
        self.write('deck/slide.md')
        self.write('deck/notes.md')
        for run in (0, 2, 3):
            self.write(f'deck/verification/{run}/proof')
        self.git('add', '.')
        self.git('commit', '-qm', 'Tracked records')
        self.write('deck/verification/1/proof')
        candidates = {row for row in self.scan('--stale-days', '0') if row[1] in ('ask', 'delete')}
        self.assertEqual(candidates, {('present-results', 'delete', 'deck/verification/1')})

    def test_linked_worktree_protects_tracked_files(self):
        self.write('tracked.tmp')
        self.git('add', 'tracked.tmp')
        self.git('commit', '-qm', 'Tracked file')
        self.git('worktree', 'add', '-q', '--detach', 'linked')
        self.write('linked/untracked.tmp')
        self.assertEqual({p for _, action, p in self.scan('--stale-days', '0') if action == 'delete'},
                         {'linked/untracked.tmp'})

    def test_handoff_closes_only_for_committed_ready_or_implemented_specs(self):
        for name, status in [('ready', 'Ready'), ('done', 'Implemented'), ('draft', 'Draft')]:
            self.write(f'spec/{name}.md', f'## Status\n{status}')
        self.git('add', 'spec')
        self.git('commit', '-qm', 'Specs')
        for name in ('draft', 'staged'):
            self.write(f'spec/{name}.md', '## Status\nReady')
        self.git('add', 'spec/staged.md')
        for name in ('draft', 'staged', 'ready', 'done'):
            self.write(f'.scratch/handoffs/{name}.md')
        self.assertEqual({(a, p) for cls, a, p in self.scan('--stale-days', '0') if cls == 'handoff'},
                         {('ask', '.scratch/handoffs/draft.md'), ('ask', '.scratch/handoffs/staged.md'),
                          ('delete', '.scratch/handoffs/ready.md'), ('delete', '.scratch/handoffs/done.md')})

    def test_unreadable_git_index_stops_cleanup_recommendations(self):
        self.write('tracked.tmp')
        self.git('add', 'tracked.tmp')
        self.write('.git/index', 'broken index')
        result = subprocess.run([sys.executable, '-I', SCRIPT, self.root, '--stale-days', '0'],
                                text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('tracked files', result.stderr)
        self.assertEqual(result.stdout, '')

    def test_scratch_age_includes_recent_files_and_preserves_tracked_trees(self):
        old = time.time() - 8 * 86400
        for name in ('old', 'active', 'tracked'):
            item = self.write(f'.scratch/{name}/work', name)
            if name != 'active':
                os.utime(item, (old, old))
            os.utime(item.parent, (old, old))
        self.git('add', '-f', '.scratch/tracked')
        self.assertFalse(any(cls == 'scratch' for cls, _, _ in self.scan()))
        self.assertEqual({r for r in self.scan('--stale-days', '7') if r[0] == 'scratch'},
                         {('scratch', 'delete', '.scratch/old')})
        self.assertEqual((self.root / '.scratch/old/work').read_text(), 'old')
