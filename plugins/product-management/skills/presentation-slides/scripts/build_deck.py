#!/usr/bin/env python3
"""Generate a small, neutral presentation from a JSON specification."""

import argparse
import json
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt


def text(value, field, limit):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"{field} must be a non-empty string of at most {limit} characters")
    return value


def items(value, field):
    if not isinstance(value, list) or not 1 <= len(value) <= 5:
        raise ValueError(f"{field} must contain one to five items")
    return [text(item, f"{field}[{index}]", 120) for index, item in enumerate(value)]


def validate(spec):
    if not isinstance(spec, dict) or not isinstance(spec.get("slides"), list) or not spec["slides"]:
        raise ValueError("specification must contain a non-empty slides array")
    normalized = []
    for index, slide in enumerate(spec["slides"]):
        if not isinstance(slide, dict):
            raise ValueError(f"slide {index + 1} must be an object")
        kind = slide.get("type")
        if kind not in ("cover", "section", "bullets", "two-column"):
            raise ValueError(f"slide {index + 1} has an unsupported type")
        title = text(slide.get("title"), f"slide {index + 1} title", 100)
        result = {"type": kind, "title": title}
        if kind == "cover" and "subtitle" in slide:
            result["subtitle"] = text(slide["subtitle"], "subtitle", 150)
        if kind == "bullets":
            result["items"] = items(slide.get("items"), "items")
        if kind == "two-column":
            result["left"] = items(slide.get("left"), "left")
            result["right"] = items(slide.get("right"), "right")
        normalized.append(result)
    return normalized


def textbox(slide, x, y, width, height, lines, size):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(height))
    frame = box.text_frame
    frame.word_wrap = True
    for index, line in enumerate(lines):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.text = line
        paragraph.font.name = "Arial"
        paragraph.font.size = Pt(size)
        paragraph.font.color.rgb = RGBColor(32, 38, 45)
        paragraph.space_after = Pt(14)


def build(slides, output):
    presentation = Presentation()
    presentation.core_properties.author = ""
    presentation.core_properties.last_modified_by = ""
    presentation.slide_width = Inches(13.333)
    presentation.slide_height = Inches(7.5)
    for entry in slides:
        slide = presentation.slides.add_slide(presentation.slide_layouts[6])
        kind = entry["type"]
        textbox(slide, 0.8, 0.8, 11.7, 1.4, [entry["title"]], 32)
        if kind == "cover" and "subtitle" in entry:
            textbox(slide, 0.8, 2.6, 11.7, 1.2, [entry["subtitle"]], 20)
        elif kind == "bullets":
            textbox(slide, 1, 2.3, 11.2, 4.5, ["• " + item for item in entry["items"]], 20)
        elif kind == "two-column":
            textbox(slide, 0.9, 2.3, 5.5, 4.5, ["• " + item for item in entry["left"]], 18)
            textbox(slide, 6.9, 2.3, 5.5, 4.5, ["• " + item for item in entry["right"]], 18)
    with output.open("xb") as target:
        presentation.save(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.suffix.lower() != ".pptx":
        parser.error("output must have a .pptx extension")
    with args.spec.open(encoding="utf-8") as source:
        slides = validate(json.load(source))
    build(slides, args.output)


if __name__ == "__main__":
    main()
