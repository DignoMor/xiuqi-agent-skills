import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CheckerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        self.checker = self.root / "scripts/check_skills.py"
        self.checker.parent.mkdir()
        shutil.copyfile(Path(__file__).with_name(self.checker.name), self.checker)
        self.paths = ["main_workflow/" + name for name in ("consumer", "first", "second")]
        for path in self.paths:
            self.add_skill(path)
        self.skill = self.root / self.paths[0]
        self.manifest = self.root / ".claude-plugin/plugin.json"
        self.manifest.parent.mkdir()
        self.write_manifest(self.paths)

    def add_skill(self, path, extra=""):
        skill = self.root / path
        (skill / "agents").mkdir(parents=True, exist_ok=True)
        (skill / "agents/openai.yaml").write_text("interface: {}\n")
        (skill / "SKILL.md").write_text(
            f"---\nname: {skill.name}\n{extra}description: Example\n---\n"
        )

    def write_manifest(self, paths):
        self.manifest.write_text(json.dumps({"skills": ["./" + path for path in paths]}))

    def check(self, declaration=None):
        if declaration is not None:
            self.add_skill(self.paths[0], declaration)
        subprocess.run(["git", "add", "."], cwd=self.root, check=True)
        return subprocess.run([sys.executable, self.checker], capture_output=True, text=True)

    def test_portable_skill_can_be_a_dependency(self):
        self.add_skill("portable_skills/reader")
        self.write_manifest(self.paths + ["portable_skills/reader"])
        result = self.check('metadata:\n  xiuqi-requires: "reader"\n')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_duplicate_installed_name_across_groups(self):
        self.add_skill("experimental/consumer")
        self.write_manifest(self.paths + ["experimental/consumer"])
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("duplicate installed skill name `consumer`", result.stdout)
        self.assertIn("experimental/consumer", result.stdout)
        self.assertIn("main_workflow/consumer", result.stdout)

    def test_unknown_invocations_in_supporting_markdown(self):
        for name in ("references/guide.md", "templates/doc/rule.md", "assets/brief.md"):
            path = self.skill / name
            path.parent.mkdir(parents=True)
            path.write_text("Use `/first`.\nThen invoke `/missing <scope>`.\n")
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        for name in ("references/guide.md", "templates/doc/rule.md", "assets/brief.md"):
            self.assertIn(f"{name}:2: `/missing` is not a skill", result.stdout)

    def test_dependency_must_be_an_installed_skill_name(self):
        result = self.check('metadata:\n  xiuqi-requires-html: "first absent"\n')
        self.assertEqual(result.returncode, 1)
        self.assertIn("unknown dependency `absent`", result.stdout)

    def test_dependency_lists_have_no_self_or_repeated_names(self):
        result = self.check('metadata:\n  xiuqi-optional: "consumer first first"\n')
        self.assertEqual(result.returncode, 1)
        self.assertIn("self-dependency", result.stdout)
        self.assertIn("duplicate dependency `first`", result.stdout)

    def test_dependency_fields_require_flat_metadata_and_quoted_lists(self):
        for declaration in [
            'metadata:\n  xp-requires: "first"\n',
            'xiuqi-requires: "first"\n',
            'metadata:\n  xiuqi-requires: ""\n',
            'metadata:\n  xiuqi-requires: first\n',
            'metadata:\n  xiuqi-requires: [first]\n',
            'metadata:\n  xiuqi-requires:\n    html: first\n',
            'metadata:\n  xiuqi-requires-: "first"\n',
            'metadata:\n  xiuqi-requires: "first"\n  xiuqi-requires: "second"\n',
        ]:
            with self.subTest(declaration=declaration):
                result = self.check(declaration)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("dependency field", result.stdout)

    def test_valid_metadata_ignores_unrelated_fields_and_prose(self):
        result = self.check(
            'compatibility: >-\n  xiuqi-requires is a metadata key.\n'
            'metadata:\n  author: Example\n  xiuqi-requires: "first"\n'
            '  xiuqi-requires-slide-test: "second"\n  xiuqi-optional-audit: "second"\n'
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_single_component_directory_exemptions_are_path_and_span_specific(self):
        setup = "main_workflow/setup-xiuqi-workspace"
        self.add_skill(setup)
        self.write_manifest(self.paths + [setup])
        for name, directory in (("references/cornell-biohpc.md", "/workdir"),
                                ("templates/doc/tmp.md", "/tmp")):
            path = self.root / setup / name
            path.parent.mkdir(parents=True)
            path.write_text(f"Use `{directory}`.\nRun `{directory} arg`.\n")
        (self.skill / "guide.md").write_text("Run `/tmp`.")
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("guide.md:1: `/tmp` is not a skill", result.stdout)
        self.assertIn("tmp.md:2: `/tmp` is not a skill", result.stdout)
        self.assertIn("cornell-biohpc.md:2: `/workdir` is not a skill", result.stdout)
        self.assertIn("3 problem(s)", result.stdout)

    def test_manifest_requires_object_with_skills_array(self):
        for malformed in ([], {}, {"skills": "not an array"}):
            with self.subTest(manifest=malformed):
                self.manifest.write_text(json.dumps(malformed))
                result = self.check()
                self.assertEqual(result.returncode, 1)
                self.assertIn("plugin.json: `skills` is missing or not an array", result.stdout)

    def test_manifest_reports_omitted_duplicate_and_unknown_skills(self):
        self.write_manifest([*self.paths[:-1], self.paths[0] + "/", "experimental/ghost"])
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("main_workflow/second: has SKILL.md but is not listed", result.stdout)
        self.assertIn("duplicate skills entry ./main_workflow/consumer/", result.stdout)
        self.assertIn("skills entry ./experimental/ghost has no SKILL.md", result.stdout)

    def test_required_frontmatter(self):
        for content, problem in (
            ("# No header", "does not start with YAML frontmatter"),
            ("---\nname: consumer\n", "does not start with YAML frontmatter"),
            ("---\ndescription: Example\n---", "frontmatter has no `name`"),
            ("---\nname: other\ndescription: Example\n---", "differs from directory `consumer`"),
            ("---\nname: consumer\n---", "no non-empty `description`"),
            ('---\nname: consumer\ndescription: ""\n---', "no non-empty `description`"),
        ):
            with self.subTest(content=content):
                (self.skill / "SKILL.md").write_text(content)
                result = self.check()
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("main_workflow/consumer/SKILL.md:", result.stdout)
                self.assertIn(problem, result.stdout)

    def test_invocation_policy_must_match_in_both_directions(self):
        policy = self.skill / "agents/openai.yaml"
        policy.unlink()
        self.assertIn("missing agents/openai.yaml", self.check().stdout)

        result = self.check("disable-model-invocation: true\n")
        self.assertIn("`allow_implicit_invocation: false` is not set", result.stdout)
        policy.write_text("policy:\n  allow_implicit_invocation: false\n")
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        (self.skill / "SKILL.md").write_text(
            "---\nname: consumer\ndescription: >-\n  A folded\n  description.\n---\n"
        )
        self.assertIn("SKILL.md does not set `disable-model-invocation: true`", self.check().stdout)

    def test_links_must_resolve_within_the_skill(self):
        (self.skill / "my guide.md").write_text(
            "# How to `run`\n# How to `run`\n~~~\n# Hidden\n~~~\n"
        )
        (self.skill / "notes.md").write_text(
            "[Valid duplicate heading](my%20guide.md#how-to-run-1)\n"
            "[Missing](absent.md)\n"
            "[Missing heading](my%20guide.md#hidden)\n"
            "[Sibling](../first/SKILL.md)\n"
        )
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("notes.md:2: broken link `absent.md`", result.stdout)
        self.assertIn("notes.md:3: broken link `my%20guide.md#hidden`", result.stdout)
        self.assertIn("notes.md:4: link `../first/SKILL.md` leaves its skill directory", result.stdout)
        self.assertIn("3 problem(s)", result.stdout)

    def test_examples_paths_and_placeholders_are_not_references(self):
        (self.skill / "example.md").write_text(
            "---\nexample: `/fictional`\n---\n"
            "```markdown\n`/fictional` [link](broken.md)\n```\n"
            "~~~\n`/fictional` [another](absent.md)\n~~~\n"
            "`[link](absent.md)` [path](<output>) [template]({name}.md)\n"
            "`/<name>` `/tmp/sample.txt` `/first <scope>` [site](https://example.com)\n"
        )
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_entrypoint_and_repository_docs_still_check_slash_references(self):
        (self.root / "docs").mkdir()
        files = [self.skill / "SKILL.md", self.root / "README.md", self.root / "docs/guide.md"]
        for path in files:
            with path.open("a") as out:
                out.write("Run `/unknown`.\n")
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("SKILL.md:5: `/unknown`", result.stdout)
        self.assertIn("README.md:1: `/unknown`", result.stdout)
        self.assertIn("docs/guide.md:1: `/unknown`", result.stdout)
        self.assertIn("3 problem(s)", result.stdout)
