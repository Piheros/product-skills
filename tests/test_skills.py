import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(ROOT.glob("plugins/*/skills/*/SKILL.md"))
SKILL_NAMES = {p.parent.name for p in SKILLS}
ENTRY = "using-product-skills"
TEMPLATE = (ROOT / "plugins/product-management/skills/product-lifecycle/references/template.md").read_text()
TOP_KEYS = set(re.findall(r"^([a-z_]+):", TEMPLATE, flags=re.M))


class SkillStructureTest(unittest.TestCase):
    def test_skill_count(self):
        self.assertEqual(len(SKILLS), 31)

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

    def test_every_skill_has_a_next_step(self):
        for path in SKILLS:
            if path.parent.name == ENTRY:
                continue
            text = path.read_text()
            section = re.search(r"## Next step\n(.+?)\n## ", text, flags=re.S)
            self.assertIsNotNone(section, f"{path.parent.name}: missing Next step")
            body = section.group(1)
            self.assertRegex(body, r"(?m)^- \*\*", path.parent.name)
            for line in re.findall(r"^- .+$", body, flags=re.M):
                for skill in re.findall(r"`([a-z-]+)`", line):
                    if skill.endswith("plugin") or skill in {"product-management", "design", "data", "marketing"}:
                        continue
                    self.assertIn(skill, SKILL_NAMES, f"{path.parent.name}: unknown next skill {skill}")


class EntrySkillTest(unittest.TestCase):
    def test_entry_skill_routes_to_every_skill(self):
        text = (ROOT / "plugins/product-management/skills" / ENTRY / "SKILL.md").read_text()
        routed = set(re.findall(r"`([a-z-]+)`", text))
        for name in SKILL_NAMES - {ENTRY}:
            self.assertIn(name, routed, f"{ENTRY} does not route to {name}")

    def test_workflows_only_name_existing_skills(self):
        text = (ROOT / "plugins/product-management/skills" / ENTRY / "references/workflows.md").read_text()
        for name in set(re.findall(r"`([a-z]+(?:-[a-z]+)+)`", text)):
            self.assertIn(name, SKILL_NAMES, f"workflows.md: unknown skill {name}")

    def test_session_start_hook_outputs_valid_json(self):
        plugin = ROOT / "plugins/product-management"
        hooks = json.loads((plugin / "hooks/hooks.json").read_text())
        self.assertIn("SessionStart", hooks["hooks"])
        out = subprocess.run(
            [shutil.which("bash"), str(plugin / "hooks/session-start.sh")],
            env={"CLAUDE_PLUGIN_ROOT": str(plugin), "PATH": ""},
            capture_output=True, text=True, check=True,
        ).stdout
        context = json.loads(out)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("name: using-product-skills", context)


if __name__ == "__main__":
    unittest.main()
