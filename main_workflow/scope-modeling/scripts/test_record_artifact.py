"""Exercise registration through the CLI in a real scope checkout."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name("record_artifact.py")
DECK = "https://docs.google.com/presentation/d/ABC/edit"


class RegistrationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.org")
        (self.root / ".git/info/exclude").write_text("*.html\n")
        for name in ("a.html", "b.html"):
            (self.root / name).touch()
        self.lock = self.root / "artifact_lock.json"

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root)

    def register(self, kind, value, *options, error=None):
        result = subprocess.run(
            [sys.executable, SCRIPT, self.root, "deck", kind, value, *options],
            capture_output=True, text=True,
        )
        if error:
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertIn(error, result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)

    def state(self):
        return self.lock.read_bytes(), self.git("write-tree"), self.git("rev-parse", "HEAD")

    def test_rejection_preserves_lock_index_and_head(self):
        self.register("url", DECK)
        (self.root / "unrelated").touch()
        self.git("add", "unrelated")
        before = self.state()
        self.register("url", DECK.replace("ABC", "XYZ"), error="--relocate")
        self.register("path", "a.html", error="--relocate")
        self.assertEqual(self.state(), before)

    def test_explicit_url_relocation(self):
        self.register("url", DECK)
        replacement = DECK.replace("ABC", "XYZ")
        self.register("url", replacement, "--relocate")
        self.assertEqual(json.loads(self.lock.read_text())["deck"], {"url": replacement})

    def test_path_replacement_and_host_switch_require_relocation(self):
        self.register("path", "a.html", "--materials-path", "data/plots")
        for kind, value in [("path", "b.html"), ("url", DECK)]:
            self.register(kind, value, error="--relocate")
            self.register(kind, value, "--relocate")
            self.assertEqual(json.loads(self.lock.read_text())["deck"],
                             {kind: value, "materials_path": "data/plots"})

    def test_revision_keeps_original_deck_link_and_allows_metadata_changes(self):
        self.register("url", DECK)
        before = self.state()
        self.register("url", DECK)
        self.register("url", DECK + "?slide=id.g123#slide=id.g123")
        self.assertEqual(self.state(), before)
        self.register("url", DECK, "--materials-path", "data/new")
        self.assertEqual(json.loads(self.lock.read_text())["deck"],
                         {"url": DECK, "materials_path": "data/new"})

    def test_resource_links_preserve_original_url(self):
        for url in (
            DECK + "?usp=sharing#slide=id.g123",
            "https://docs.google.com/document/d/A_b-1/view",
            "https://docs.google.com/spreadsheets/d/ABC/edit#gid=42",
            "https://drive.google.com/file/d/ABC/preview",
            "https://drive.google.com/drive/folders/ABC?usp=sharing",
            "https://drive.google.com/open?usp=sharing&id=A_b-1",
        ):
            with self.subTest(url=url):
                self.register("url", url, "--relocate")
                self.assertEqual(json.loads(self.lock.read_text())["deck"]["url"], url)

    def test_invalid_urls_cannot_replace_registration(self):
        self.register("url", DECK)
        for url in (
            "https://drive.google.com",
            "https://drive.google.com/",
            "https://drive.google.com/drive/my-drive",
            "https://docs.google.com/presentation/create",
            "https://docs.google.com/presentation/d/",
            "https://docs.google.com/presentation/d/ABC/unknown",
            "https://drive.google.com/open?id=",
            "https://drive.google.com/open?id=A&id=B",
            "https://drive.google.com/open?id=A%2FB",
            "https://drive.google.com/file/d/bad id/view",
            "https://docs.google.com/file/d/ABC",
            "https://drive.google.com.example.org/file/d/ABC",
            DECK.replace("https:", "http:"),
        ):
            with self.subTest(url=url):
                before = self.state()
                self.register("url", url, "--relocate", error="Google Drive artifact URL")
                self.assertEqual(self.state(), before)
