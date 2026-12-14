import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/render.py"


class RenderTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.config = dict(
            managers=["uv"],
            python="uv",
            binary=None,
            shipped={},
            local=[],
            data="path",
            root="/data/example",
            runner="bash",
            host="local slide deck",
            credit=False,
        )

    def invoke(self):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.root)],
            input=json.dumps(self.config),
            text=True,
            capture_output=True,
            cwd=self.root,
        )

    def render(self):
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_fresh_setup(self):
        files = self.render()
        self.assertEqual(
            set(files),
            {
                "doc/data.md",
                "doc/jobs.md",
                "doc/tmp.md",
                "doc/slides.md",
                "doc/environment.md",
                "bin/run-chain.sh",
            },
        )
        self.assertIn("Data root: `/data/example`", files["doc/data.md"]["content"])
        self.assertIn("Job runner: **bash**", files["doc/jobs.md"]["content"])
        self.assertIn("Repo credit: no", files["doc/slides.md"]["content"])
        self.assertIn("`xp-pipeline-tools`", files["doc/environment.md"]["content"])
        for candidate in files.values():
            self.assertEqual(candidate["status"], "new")
            self.assertNotIn("{{", candidate["content"])
        self.assertEqual(list(self.root.iterdir()), [])

    def test_slurm_allocator_and_google(self):
        self.config.update(
            data="yulab-data-allocator", runner="slurm", host="Google Slides", credit=True
        )
        del self.config["root"]
        files = self.render()
        self.assertNotIn("bin/run-chain.sh", files)
        self.assertIn("Job runner: **slurm**", files["doc/jobs.md"]["content"])
        self.assertIn("Data manager: **yulab-data-allocator**", files["doc/data.md"]["content"])
        self.assertIn("Preferred host: Google Slides", files["doc/slides.md"]["content"])
        self.assertIn("Repo credit: yes", files["doc/slides.md"]["content"])

    def test_catalog_precedes_local_rows_and_preserves_notes(self):
        self.config.update(
            managers=["docker", "conda", "uv"],
            binary="docker",
            shipped={"PyGV": {"manager": "conda", "notes": "pin v2"}},
            local=[
                dict(
                    name="extra",
                    kind="python",
                    manager="uv",
                    provides="`extra-cli`",
                    skills="—",
                    notes="local",
                ),
                dict(
                    name="align",
                    kind="binary",
                    manager="docker",
                    provides="`align`",
                    skills="—",
                    notes="test",
                ),
            ],
        )
        rule = self.render()["doc/environment.md"]["content"]
        self.assertIn("Available managers: `uv`, `conda`, `docker`", rule)
        self.assertIn("| `PyGV` | `pygv` | `/xp-pygv` | pin v2 |", rule)
        markers = [
            "### `uv`",
            "`xp-genomic-tools`",
            "`xp-fge`",
            "`extra`",
            "### `conda`",
            "`PyGV`",
            "### `docker`",
            "`align`",
        ]
        offsets = [rule.index(marker) for marker in markers]
        self.assertEqual(offsets, sorted(offsets))

    def test_unavailable_rows_retain_history(self):
        self.config.update(
            managers=[], python=None, shipped={"PyGV": dict(previous="conda", notes="v1")}
        )
        rule = self.render()["doc/environment.md"]["content"]
        self.assertIn("Available managers: none", rule)
        self.assertIn("### Unavailable environments", rule)
        self.assertIn("| v1 | `python` | `conda` |", rule)
        self.assertIn("| — | `python` | — |", rule)

    def test_repeatable_preview_leaves_installed_files_alone(self):
        doc = self.root / ".xiuqi-agent-skills/doc"
        doc.mkdir(parents=True)
        tmp = self.render()["doc/tmp.md"]["content"]
        (doc / "tmp.md").write_text(tmp)
        (doc / "slides.md").write_text("local edits\n")
        before = {f: f.read_bytes() for f in doc.iterdir()}
        preview = self.render()
        self.assertEqual(preview["doc/tmp.md"]["status"], "unchanged")
        self.assertEqual(preview["doc/slides.md"]["status"], "changed")
        self.assertIn("-local edits\n", preview["doc/slides.md"]["diff"])
        self.assertIn("+Repo credit: no", preview["doc/slides.md"]["diff"])
        self.assertEqual(self.render(), preview)
        self.assertEqual(
            before, {f: f.read_bytes() for f in self.root.rglob("*") if f.is_file()}
        )

    def test_invalid_choices_never_produce_candidates(self):
        valid = self.config
        for change in [
            dict(credit="no"),
            dict(host="unknown"),
            dict(root="relative"),
            dict(root="/{{UNKNOWN}}"),
            dict(runner="other"),
            dict(data="../other"),
            dict(python="conda"),
            dict(binary="uv"),
            dict(managers=["uv", "other"]),
            dict(shipped={"unknown": {}}),
            dict(shipped={"PyGV": {"manager": "docker"}}),
            dict(shipped={"PyGV": {"note": "misspelled"}}),
            dict(local=[dict(name="PyGV", kind="python", provides="x", skills="—")]),
        ]:
            with self.subTest(change=change):
                self.config = dict(valid, **change)
                result = self.invoke()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("error:", result.stderr)
                self.assertEqual(result.stdout, "")

    def test_ambiguous_or_unrecognized_settings_are_rejected(self):
        valid = self.config
        for extra in (
            {"site": "Cornell BioHPC"},
            {"locals": []},
            {"local": {}},
            {"root": "/data/example", "data": "yulab-data-allocator"},
        ):
            with self.subTest(extra=extra):
                self.config = dict(valid, **extra)
                self.assertNotEqual(self.invoke().returncode, 0)
