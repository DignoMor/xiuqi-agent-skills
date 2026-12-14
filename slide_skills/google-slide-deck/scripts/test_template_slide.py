"""Exercise the offline Slides request generator through its CLI."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).with_name("template_slide.py")
TEMPLATE = json.loads((SCRIPT.parents[1] / "assets/cornell.json").read_text())
LAYOUTS = ("title", "section", "figure")
CREDIT = "Made with DignoMor/xiuqi-agent-skills"


class SlideRequestTests(unittest.TestCase):
    def invoke(self, layout, *options, page="page01"):
        return subprocess.run(
            [sys.executable, SCRIPT, layout, page, "--title", "Findings", *options],
            capture_output=True, text=True,
        )

    def generate(self, layout, *options):
        result = self.invoke(layout, *options)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_each_batch_creates_the_page_and_shapes_before_use(self):
        for layout in LAYOUTS:
            with self.subTest(layout=layout):
                batch = self.generate(layout, "--label", "Study", "--caption", "Day 1")
                self.assertEqual(batch[0]["createSlide"]["objectId"], "page01")
                created = {"page01"}
                for request in batch[1:]:
                    (operation, payload), = request.items()
                    target = payload["objectId"]
                    if operation == "createShape":
                        self.assertEqual(payload["elementProperties"]["pageObjectId"], "page01")
                        self.assertNotIn(target, created)
                        created.add(target)
                    else:
                        self.assertIn(target, created)
                self.assertCountEqual(
                    [r["insertText"]["text"] for r in batch if "insertText" in r],
                    ["Study", "Findings", "Day 1"],
                )

    def test_layouts_keep_the_globe_on_the_cover_and_reserve_the_figure_area(self):
        for layout in LAYOUTS:
            with self.subTest(layout=layout):
                batch = self.generate(layout, "--label", "Study", "--caption", "Day 1")
                shapes = [r["createShape"] for r in batch if "createShape" in r]
                graphics = [s["shapeType"] for s in shapes if s["shapeType"] != "TEXT_BOX"]
                if layout == "title":
                    self.assertGreater(graphics.count("ELLIPSE"), 1)
                elif layout == "section":
                    self.assertEqual(graphics, ["RECTANGLE"])
                else:
                    _, top, _, size = TEMPLATE["layouts"]["figure"]["figure"]
                    self.assertEqual(graphics, [])
                    for shape in shapes:
                        box = shape["elementProperties"]
                        y = box["transform"]["translateY"]
                        height = box["size"]["height"]["magnitude"]
                        self.assertTrue(y + height <= top or y >= top + size, box)

    def test_credit_is_a_single_opt_in_text_box_on_every_layout(self):
        for layout in LAYOUTS:
            for options in ((), ("--credit",)):
                with self.subTest(layout=layout, options=options):
                    batch = self.generate(layout, *options)
                    text = [r["insertText"] for r in batch if "insertText" in r]
                    self.assertCountEqual(
                        [item["text"] for item in text],
                        ["Findings", CREDIT] if options else ["Findings"],
                    )
                    if options:
                        mark = next(item for item in text if item["text"] == CREDIT)
                        boxes = [r["createShape"] for r in batch if "createShape" in r]
                        box = next(b for b in boxes if b["objectId"] == mark["objectId"])
                        self.assertEqual(box["shapeType"], "TEXT_BOX")
                        position = box["elementProperties"]["transform"]
                        self.assertEqual(
                            [position["translateX"], position["translateY"]],
                            TEMPLATE["credit_box"][:2],
                        )

    def test_invalid_page_ids_fail_without_emitting_requests(self):
        for page in ("abcd", "a" * 36, ":badstart", "bad id", "bad/id"):
            with self.subTest(page=page):
                result = self.invoke("title", page=page)
                self.assertEqual(result.returncode, 2)
                self.assertIn("slide ID", result.stderr)
                self.assertEqual(result.stdout, "")
