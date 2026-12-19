"""Regression checks for outline agreement and self-contained rendering rules."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from validate_deck import layout


ROOT = Path(__file__).resolve().parents[1]
OUTLINE = '# Presentation title\n## Section title\n### Content slide title\n'


RECORD = {
    'inputs': [{'path': 'analysis/results.tsv', 'sha256': 'a' * 64}],
    'transformations': [],
    'outputs': ['plot.png'],
    'command': 'python plot_a.py --input analysis/results.tsv',
}


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT.parents[1] / 'slide_skills/xiuqi-slide-deck/assets/index.html').read_text()

    def make_folder(self, directory, outline=OUTLINE):
        (directory / 'slide.md').write_text(outline)
        (directory / 'index.html').write_text(self.html)
        (directory / 'serve.py').write_text('')
        (directory / 'plot.md').write_text('# Results\n')
        (directory / 'README.md').write_text('# Handoff\n')
        (directory / 'figures').mkdir()

    def test_layout_requires_fixed_structure(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            directory = Path(tmp)
            self.make_folder(directory)
            self.assertEqual(layout(directory, OUTLINE), [])
            (directory / 'plot_a.py').write_text('')
            self.assertTrue(any('provenance' in e for e in layout(directory, OUTLINE)))
            self.assertTrue(any('plot.py' in e for e in layout(directory, OUTLINE)))
            (directory / 'plot_a.provenance.json').write_text(json.dumps(RECORD))
            (directory / 'figures/plot.png').write_bytes(b'x')
            (directory / 'render.sh').touch()
            (directory / 'plot.py').write_text('')
            self.assertEqual(layout(directory, OUTLINE), [])
            for stray in ['build_deck.py', 'refresh_notes.md', 'index.before.html', 'a.png']:
                (directory / stray).write_text('')
                self.assertTrue(any(stray in e for e in layout(directory, OUTLINE)), stray)
                (directory / stray).unlink()
            (directory / 'old').mkdir()
            self.assertTrue(any('old' in e for e in layout(directory, OUTLINE)))
            (directory / 'old').rmdir()
            (directory / 'snapshots').mkdir()
            (directory / 'snapshots' / '2026-10-27_lab-meeting.pdf').write_bytes(b'%PDF')
            self.assertEqual(layout(directory, OUTLINE), [])
            outline = OUTLINE + 'Figure: result.png\n<!-- Figure: ignored.png -->\n'
            self.assertTrue(any('result.png' in e for e in layout(directory, outline)))
            self.assertFalse(any('ignored.png' in e for e in layout(directory, outline)))
            (directory / 'figures' / 'result.png').write_bytes(b'x')
            self.assertEqual(layout(directory, outline), [])

    def test_provenance_and_renderer_for_both_hosts(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.make_folder(folder)
            (folder / 'plot.py').touch()
            (folder / 'plot_a.py').touch()
            (folder / 'figures/plot.png').write_bytes(b'x')
            record = folder / 'plot_a.provenance.json'
            for google in (False, True):
                record.write_text(json.dumps(RECORD))
                self.assertIn('render.sh', str(layout(folder, OUTLINE, google)))
                renderer = folder / 'render.sh'
                renderer.touch()
                self.assertEqual(layout(folder, OUTLINE, google), [])
                for field, value in [
                    ('inputs', []), ('inputs', [None]),
                    ('inputs', [{'path': 'x', 'sha256': 'invalid'}]),
                    ('inputs', [{'path': ' ', 'sha256': 'a' * 64}]),
                    ('transformations', None), ('transformations', ['']),
                    ('command', '  '), ('outputs', []), ('outputs', [42]),
                    ('outputs', ['plot.png', 'missing.pdf']), ('outputs', ['../plot.png']),
                ]:
                    with self.subTest(google=google, field=field, value=value):
                        record.write_text(json.dumps({**RECORD, field: value}))
                        errors = str(layout(folder, OUTLINE, google))
                        self.assertIn(record.name, errors)
                        self.assertIn(field, errors)
                for invalid in ('', '{', '{}', '[]'):
                    record.write_text(invalid)
                    self.assertIn(record.name, str(layout(folder, OUTLINE, google)))
                record.write_text(json.dumps(RECORD))
                (folder / 'figures/plot.png').write_bytes(b'')
                self.assertIn('empty', str(layout(folder, OUTLINE, google)))
                (folder / 'figures/plot.png').write_bytes(b'x')
                renderer.unlink()

    def test_supplied_figures_require_exact_nonempty_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.make_folder(folder)
            figure = folder / 'figures/a.png'
            figure.touch()
            self.assertIn('empty', str(layout(folder, 'Figure: a.png')))
            figure.write_bytes(b'x')
            for google in (False, True):
                self.assertEqual(layout(folder, 'Figure: `a.png`', google), [])
                for prefix in ('figures/', 'wrong/', '../', '/', './', 'wrong\\'):
                    with self.subTest(prefix=prefix, google=google):
                        self.assertTrue(layout(folder, f'Figure: {prefix}a.png', google))

    def validate(self, *args, success=True):
        result = subprocess.run([sys.executable, ROOT / 'scripts/validate_deck.py', *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_working_outline_is_independent_of_results_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / 'results'
            folder.mkdir()
            self.make_folder(folder)
            saved = folder / 'slide.md'
            working = Path(tmp) / 'slide.md'
            saved.rename(working)
            args = [working, '--results-dir', folder]
            self.validate(*args)
            self.assertFalse(saved.exists())
            self.assertTrue((folder / 'verification/latest.json').exists())
            self.assertFalse((working.parent / 'verification').exists())
            saved.write_text('# Pending change')
            self.validate(*args, '--google')
            self.validate(*args, '--slides-only')
            self.assertEqual(saved.read_text(), '# Pending change')
            working.write_text('# Presentation title\n### Content slide title\n## Section title\n')
            self.assertIn('order differ', self.validate(*args, success=False))
            working.write_text(OUTLINE + 'Figure: missing.png')
            for host in ([], ['--google']):
                self.assertIn('missing.png', self.validate(*args, *host, success=False))
            self.validate(*args, '--slides-only', '--output', folder / 'verification/run',
                          success=False)

    def test_plots_only_requires_generated_outputs_without_deck(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in ['plot.md', 'README.md', 'plot.py', 'render.sh']:
                (folder / name).touch()
            args = ['--plots-only', folder]
            self.assertIn('plot_<id>', self.validate(*args, success=False))
            (folder / 'plot_a.py').touch()
            (folder / 'plot_a.provenance.json').write_text(json.dumps(RECORD))
            self.assertIn('missing figure', self.validate(*args, success=False))
            (folder / 'figures').mkdir()
            (folder / 'figures/plot.png').write_bytes(b'x')
            self.validate(*args)
            self.assertFalse((folder / 'verification').exists())
            (folder / 'index.html').touch()
            (folder / 'slide.md').write_text('Figure: stale.png')
            self.assertIn('stale', self.validate(*args))
            self.validate(*args, '--slides-only', success=False)
            (folder / 'render.sh').unlink()
            self.assertIn('render.sh', self.validate(*args, success=False))

    def test_slides_only_is_explicit_and_preserves_full_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.make_folder(folder)
            outline = folder / 'slide.md'
            self.validate(outline)
            latest = folder / 'verification/latest.json'
            full = latest.read_bytes()
            (folder / 'plot.md').unlink()
            (folder / 'plot_old.py').touch()
            self.validate(outline, '--slides-only')
            partial = json.loads((folder / 'verification-slides/latest.json').read_text())
            self.assertEqual(partial['scope'], 'slides-only')
            self.validate(outline, '--slides-only', '--output', folder / 'verification/run',
                          success=False)
            self.assertEqual(latest.read_bytes(), full)
            self.assertIn('plot.md', self.validate(outline, success=False))
            (folder / 'index.html').unlink()
            (folder / 'serve.py').unlink()
            self.validate(outline, '--google', '--slides-only')
            self.assertIn('plot.md', self.validate(outline, '--google', success=False))
            outline.write_text(OUTLINE + 'Figure: external.png')
            self.assertIn('external.png', self.validate(outline, '--google', '--slides-only',
                                                        success=False))

    def test_cli_rejects_legacy_outline_name_and_writes_latest(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            directory = Path(tmp)
            self.make_folder(directory)
            (directory / 'slide.md').rename(directory / 'slides.md')
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_deck.py'),
                                     str(directory / 'slides.md'), '--no-layout'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn('slide.md', result.stdout)
            (directory / 'slides.md').rename(directory / 'slide.md')
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_deck.py'),
                                     str(directory / 'slide.md')], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            latest = json.loads((directory / 'verification' / 'latest.json').read_text())
            self.assertEqual(latest['automated_status'], 'passed')
            self.assertEqual(layout(directory, OUTLINE), [])

    def test_cli_requires_results_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            self.make_folder(directory)
            (directory / 'plot.md').unlink()
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_deck.py'),
                                     str(directory / 'slide.md')], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn('Missing required file: plot.md', result.stdout)

    def test_cli_records_failure_and_never_claims_visual_review(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            directory = Path(tmp)
            self.make_folder(directory)
            for name, expected in [('valid', 0), ('invalid', 1)]:
                if expected:
                    (directory / 'slide.md').write_text('# Wrong title')
                result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_deck.py'),
                                         str(directory / 'slide.md'), '--output', str(directory / 'verification' / name)], capture_output=True)
                self.assertEqual(result.returncode, expected, result.stderr)
                record = json.loads((directory / 'verification' / name / 'verification.json').read_text())
                self.assertEqual(record['visual_review']['status'], 'pending')
                self.assertEqual(record['browser']['status'], 'not_run')
                self.assertEqual(len(record['inputs']['deck']['sha256']), 64)


if __name__ == '__main__':
    unittest.main()
