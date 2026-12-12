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
            (directory / 'plot_a.provenance.json').write_text('{}')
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
