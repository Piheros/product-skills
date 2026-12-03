import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(ROOT.glob("plugins/*/skills/*/SKILL.md"))
TEMPLATE = (ROOT / "plugins/product-management/skills/product-lifecycle/references/template.md").read_text()
TOP_KEYS = set(re.findall(r"^([a-z_]+):", TEMPLATE, flags=re.M))


class SkillStructureTest(unittest.TestCase):
    def test_skill_count(self):
        self.assertEqual(len(SKILLS), 30)

    def test_front_matter_name_matches_folder(self):
        for path in SKILLS:
            name = re.search(r"^name: (.+)$", path.read_text(), flags=re.M).group(1).strip()
            self.assertEqual(name, path.parent.name, path)

    def test_references_exist_and_are_linked(self):
        for path in SKILLS:
            refs = path.parent / "references"
            for required in ("quality-checklist.md", "sources.md"):
                self.assertTrue((refs / required).exists(), f"{path.parent.name}: missing {required}")
            for ref in set(re.findall(r"references/[A-Za-z0-9._-]+[A-Za-z0-9]", path.read_text())):
                self.assertTrue((path.parent / ref).exists(), f"{path.parent.name}: broken {ref}")

    def test_product_context_uses_known_keys(self):
        for path in SKILLS:
            text = path.read_text()
            self.assertIn("## Product context", text, path.parent.name)
            line = re.search(r"\*\*Updates in `product.yaml`:\*\* (.+)", text).group(1)
            for key in re.findall(r"`([a-z_]+)(?:[.\[`])", line):
                self.assertIn(key, TOP_KEYS, f"{path.parent.name}: unknown key {key}")


if __name__ == "__main__":
    unittest.main()
