"""Regression checks for outline agreement and self-contained rendering rules."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from validate_deck import layout, outline_entries, prune_verification, structural


ROOT = Path(__file__).resolve().parents[1]
OUTLINE = '# Presentation title\n## Section title\n### Content slide title\n'


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / 'assets/index.html').read_text()

    def test_template_agrees_with_outline(self):
        self.assertEqual(structural(OUTLINE, self.html)[0], [])

    def test_metadata_comments_and_fences_do_not_add_slides(self):
        source = '---\naudience: lab\n---\n<!-- # hidden -->\n' + OUTLINE + '```markdown\n# example\n```\n'
        self.assertEqual(outline_entries(source), outline_entries(OUTLINE))

    def test_wrong_title_order_and_missing_slide_fail(self):
        for outline in [OUTLINE.replace('Section title', 'Other'),
                        '## Section title\n# Presentation title\n### Content slide title',
                        '# Presentation title']:
            with self.subTest(outline=outline):
                self.assertTrue(structural(outline, self.html)[0])

    def test_content_structure_is_required(self):
        self.assertTrue(structural(OUTLINE, self.html.replace('class="slide-body"', 'class="body"'))[0])

    def test_rendering_dependencies_fail_but_citations_pass(self):
        for extra in ['<img src="missing.png">', '<img>', '<script src="remote.js"></script>',
                      '<style>p {background:url(https://example.com/a.png)}</style>',
                      '<script>fetch("data.json")</script>', '<svg><use href="icons.svg#x"></use></svg>']:
            with self.subTest(extra=extra):
                self.assertTrue(structural(OUTLINE, self.html.replace('</main>', extra + '</main>'))[0])
        self.assertFalse(structural(OUTLINE, self.html.replace('Supporting observation', '<a href="https://example.com">Citation</a>'))[0])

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

    def test_prune_keeps_newest_runs(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            directory = Path(tmp)
            for name in ['20260101T000000Z', '20260102T000000Z', '20260103T000000Z']:
                (directory / name).mkdir()
                (directory / name / 'verification.json').write_text('{}')
            (directory / 'latest.json').write_text('{}')
            self.assertEqual(prune_verification(directory, 2), ['20260101T000000Z'])
            self.assertEqual(sorted(p.name for p in directory.iterdir()),
                             ['20260102T000000Z', '20260103T000000Z', 'latest.json'])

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
