"""Emit native Slides batchUpdate requests for one new slide (coordinates in points)."""
import argparse
import json
from pathlib import Path
import re


TEMPLATE = Path(__file__).resolve().parents[1] / "assets/cornell.json"


def requests_for(args, template):
    colors = template["colors"]
    layout = template["layouts"][args.layout]
    page = args.page_id
    requests = [{"createSlide": {"objectId": page, "slideLayoutReference": {"predefinedLayout": "BLANK"}}}]

    def color(name):
        value = bytes.fromhex(colors[name][1:])
        return {"rgbColor": dict(zip(("red", "green", "blue"), (n / 255 for n in value)))}

    def fill(name, alpha=1):
        return {"solidFill": {"color": color(name), "alpha": alpha}}

    def shape(name, kind, box):
        x, y, width, height = box
        object_id = f"{page}_{name}"
        requests.append({"createShape": {"objectId": object_id, "shapeType": kind,
            "elementProperties": {"pageObjectId": page,
                "size": {"width": {"magnitude": width, "unit": "PT"},
                         "height": {"magnitude": height, "unit": "PT"}},
                "transform": {"scaleX": 1, "scaleY": 1, "translateX": x, "translateY": y, "unit": "PT"}}}})
        return object_id

    def text_box(name, value, style, box):
        if not value:
            return
        obj = shape(name, "TEXT_BOX", box)
        family, size, ink = template["styles"][style]
        requests.extend([
            {"insertText": {"objectId": obj, "text": value}},
            {"updateTextStyle": {"objectId": obj, "textRange": {"type": "ALL"},
                "style": {"fontFamily": family, "fontSize": {"magnitude": size, "unit": "PT"},
                          "foregroundColor": {"opaqueColor": color(ink)}},
                "fields": "fontFamily,fontSize,foregroundColor"}}])
        if name == "credit":
            requests.append({"updateParagraphStyle": {"objectId": obj, "textRange": {"type": "ALL"},
                "style": {"alignment": "END"}, "fields": "alignment"}})

    def graphic(name, kind, box, background, outline):
        obj = shape(name, kind, box)
        hidden = {"propertyState": "NOT_RENDERED"}
        properties = {"shapeBackgroundFill": fill(background) if background else hidden,
                      "outline": {"outlineFill": fill(outline, 0.7), "weight": {"magnitude": 1, "unit": "PT"}}
                      if outline else hidden}
        requests.append({"updateShapeProperties": {"objectId": obj, "shapeProperties": properties,
                        "fields": "shapeBackgroundFill,outline"}})

    requests.append({"updatePageProperties": {"objectId": page,
        "pageProperties": {"pageBackgroundFill": fill("paper")}, "fields": "pageBackgroundFill"}})
    if "globe" in layout:
        x, y, width, height = layout["globe"]
        graphic("disk", "ELLIPSE", layout["globe"], "accent", None)
        for i, ratio in enumerate((0.682, 0.333, 0.008)):
            graphic(f"meridian{i}", "ELLIPSE", [x + width*(1-ratio)/2, y, width*ratio, height], None, "paper")
            graphic(f"latitude{i}", "ELLIPSE", [x, y + height*(1-ratio)/2, width, height*ratio], None, "paper")
    if "rule" in layout:
        graphic("rule", "RECTANGLE", layout["rule"], "accent", None)
    text_box("label", args.label, "label", layout["label"])
    text_box("title", args.title, "cover" if args.layout == "title" else "heading", layout["title"])
    text_box("caption", args.caption, "caption", layout["caption"])
    if args.credit:
        text_box("credit", "Made with DignoMor/xiuqi-agent-skills", "credit", template["credit_box"])
    return requests


if __name__ == "__main__":
    template = json.loads(TEMPLATE.read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("layout", choices=template["layouts"])
    parser.add_argument("page_id", help="A fresh slide ID, also used to prefix its element IDs")
    parser.add_argument("--title", required=True)
    parser.add_argument("--label", default="")
    parser.add_argument("--caption", default="")
    parser.add_argument("--credit", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_:-]{4,34}", args.page_id):
        parser.error("Use a 5–35 character alphanumeric slide ID (also accepts _, :, - after the first character)")
    print(json.dumps(requests_for(args, template)))
