"""Exercise the renderer from outside the generated deck directory."""
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest


TEMPLATE = Path(__file__).resolve().parents[1] / 'assets/render.sh'


class RenderTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.deck = self.root / 'standalone deck'
        self.deck.mkdir()
        (self.deck / 'plot.py').write_text('import sys; print("plot", *sys.argv[1:])')

    def render(self, validator, *flags):
        script = TEMPLATE.read_text().replace(
            '{{PYTHON_COMMAND}}', shlex.join([sys.executable, '-I'])
        ).replace('{{PRESENT_RESULTS_VALIDATOR}}', shlex.quote(str(validator)))
        renderer = self.deck / 'render.sh'
        renderer.write_text(script)
        return subprocess.run(['bash', renderer, *flags, 'one input'], cwd=self.root,
                              capture_output=True, text=True)

    def test_configured_validator_runs_after_plotting(self):
        for location in ['.agents/skills', 'plugin cache/main_workflow']:
            with self.subTest(location=location):
                validator = self.root / location / 'present-results/scripts/validate_deck.py'
                validator.parent.mkdir(parents=True)
                validator.write_text('import sys; print("validate", *sys.argv[1:])')
                result = self.render(validator)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.splitlines(), [
                    'plot one input', f'validate {self.deck / "slide.md"} --browser'
                ])

    def test_plots_only_consumes_mode_before_forwarding_inputs(self):
        validator = self.root / 'validator.py'
        validator.write_text('import sys; print("validate", *sys.argv[1:])')
        result = self.render(validator, '--plots-only')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            'plot one input', f'validate --plots-only {self.deck}'
        ])

    def test_missing_validator_stops_before_plotting(self):
        result = self.render(self.root / 'missing.py')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('missing.py', result.stderr)
        self.assertEqual(result.stdout, '')
