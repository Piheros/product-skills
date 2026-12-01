import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from pptx import Presentation


SKILLS = Path(__file__).resolve().parents[1] / "plugins" / "product-management" / "skills"
COPIES = [SKILLS / name / "scripts" / "build_deck.py" for name in ("scoping-deck", "presentation-slides")]
SCRIPT = COPIES[0]


class DeckTest(unittest.TestCase):
    def run_deck(self, spec, directory):
        source = directory / "deck.json"
        target = directory / "deck.pptx"
        source.write_text(json.dumps(spec), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(source), str(target)],
            capture_output=True,
            text=True,
        )
        return result, target

    def test_generate_all_layouts_and_prevent_overwrite(self):
        spec = {"slides": [
            {"type": "cover", "title": "Product brief", "subtitle": "Example"},
            {"type": "section", "title": "Discovery"},
            {"type": "bullets", "title": "Findings", "items": ["One", "Two"]},
            {"type": "two-column", "title": "Scope", "left": ["In"], "right": ["Out"]},
        ]}
        with tempfile.TemporaryDirectory() as folder:
            directory = Path(folder)
            result, target = self.run_deck(spec, directory)
            self.assertEqual(result.returncode, 0, result.stderr)
            presentation = Presentation(target)
            self.assertEqual(len(presentation.slides), 4)
            self.assertIn("Product brief", presentation.slides[0].shapes[0].text)
            self.assertIn("Out", presentation.slides[3].shapes[2].text)
            original = target.read_bytes()
            result, _ = self.run_deck(spec, directory)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(target.read_bytes(), original)

    def test_reject_invalid_slides_before_writing(self):
        with tempfile.TemporaryDirectory() as folder:
            result, target = self.run_deck(
                {"slides": [{"type": "bullets", "title": "Bad", "items": []}]},
                Path(folder),
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("one to five items", result.stderr)
            self.assertFalse(target.exists())

    def test_bundled_copies_are_identical(self):
        contents = {path.read_bytes() for path in COPIES}
        self.assertEqual(len(contents), 1, "build_deck.py copies have diverged")


if __name__ == "__main__":
    unittest.main()
