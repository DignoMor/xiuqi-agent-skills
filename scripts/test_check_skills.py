import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class SkillNameTests(unittest.TestCase):
    def test_duplicate_installed_name_across_groups(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            checker = root / "scripts/check_skills.py"
            checker.parent.mkdir()
            shutil.copyfile(Path(__file__).with_name(checker.name), checker)
            paths = ["experimental/example", "main_workflow/example"]
            for path in paths:
                skill = root / path
                (skill / "agents").mkdir(parents=True)
                (skill / "agents/openai.yaml").write_text('interface: {}\n')
                (skill / "SKILL.md").write_text(
                    "---\nname: example\ndescription: Example skill\n---\n"
                )
            manifest = root / ".claude-plugin/plugin.json"
            manifest.parent.mkdir()
            manifest.write_text(json.dumps({"skills": ["./" + path for path in paths]}))
            result = subprocess.run([sys.executable, checker], capture_output=True, text=True)

        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("duplicate installed skill name `example`", result.stdout)
        for path in paths:
            self.assertIn(path, result.stdout)


class DependencyTests(unittest.TestCase):
    def check(self, declaration):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            checker = root / "scripts/check_skills.py"
            checker.parent.mkdir()
            shutil.copyfile(Path(__file__).with_name(checker.name), checker)
            paths = ["main_workflow/" + name for name in ("consumer", "first", "second")]
            for path in paths:
                skill = root / path
                (skill / "agents").mkdir(parents=True)
                (skill / "agents/openai.yaml").write_text("interface: {}\n")
                extra = declaration if skill.name == "consumer" else ""
                (skill / "SKILL.md").write_text(
                    f"---\nname: {skill.name}\n{extra}description: Example\n---\n"
                )
            manifest = root / ".claude-plugin/plugin.json"
            manifest.parent.mkdir()
            manifest.write_text(json.dumps({"skills": ["./" + path for path in paths]}))
            return subprocess.run([sys.executable, checker], capture_output=True, text=True)

    def test_dependency_must_be_an_installed_skill_name(self):
        result = self.check('metadata:\n  xp-requires-html: "first absent"\n')
        self.assertEqual(result.returncode, 1)
        self.assertIn("unknown dependency `absent`", result.stdout)

    def test_dependency_lists_have_no_self_or_repeated_names(self):
        result = self.check('metadata:\n  xp-optional: "consumer first first"\n')
        self.assertEqual(result.returncode, 1)
        self.assertIn("self-dependency", result.stdout)
        self.assertIn("duplicate dependency `first`", result.stdout)

    def test_dependency_fields_require_flat_metadata_and_quoted_lists(self):
        for declaration in [
            'xp-requires: "first"\n',
            'metadata:\n  xp-requires: ""\n',
            'metadata:\n  xp-requires: first\n',
            'metadata:\n  xp-requires: [first]\n',
            'metadata:\n  xp-requires:\n    html: first\n',
            'metadata:\n  xp-requires-: "first"\n',
            'metadata:\n  xp-requires: "first"\n  xp-requires: "second"\n',
        ]:
            with self.subTest(declaration=declaration):
                result = self.check(declaration)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("dependency field", result.stdout)

    def test_valid_metadata_ignores_unrelated_fields_and_prose(self):
        result = self.check(
            'compatibility: >-\n  xp-requires is a metadata key.\n'
            'metadata:\n  author: Example\n  xp-requires: "first"\n'
            '  xp-requires-slide-test: "second"\n  xp-optional-audit: "second"\n'
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
