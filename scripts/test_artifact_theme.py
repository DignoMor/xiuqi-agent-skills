"""Keep the offline copies of the engineering guide's theme in sync."""

from pathlib import Path
import re
from textwrap import dedent
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "main_workflow/xiuqi-engineering-guide/assets/html-example.html"
TEMPLATES = (
    "main_workflow/audit-scope/assets/audit.html",
    "main_workflow/improve-scope/assets/deck.html",
    "slide_skills/xiuqi-slide-deck/assets/index.html",
)


class ArtifactThemeTest(unittest.TestCase):
    def test_embedded_theme_matches_example(self):
        example = EXAMPLE.read_text()
        for tag, marker in (("style", "id"), ("div", "class")):
            pattern = rf'^ *<{tag} {marker}="artifact-theme".*?</{tag}>'
            expected = re.findall(pattern, example, re.M | re.S)
            self.assertEqual(len(expected), 1)
            for path in TEMPLATES:
                with self.subTest(template=path, element=tag):
                    copies = re.findall(pattern, (ROOT / path).read_text(), re.M | re.S)
                    self.assertEqual(list(map(dedent, copies)), [dedent(expected[0])])
