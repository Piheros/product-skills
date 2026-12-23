import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(ROOT.glob("plugins/*/skills/*/SKILL.md"))
SKILL_NAMES = {p.parent.name for p in SKILLS}
ENTRY = "using-product-skills"
TEMPLATE = (ROOT / "plugins/piheros-product-skills/skills/product-lifecycle/references/template.md").read_text()
TOP_KEYS = set(re.findall(r"^([a-z_]+):", TEMPLATE, flags=re.M))


class SkillStructureTest(unittest.TestCase):
    def test_skill_count(self):
        self.assertEqual(len(SKILLS), 24)

    def test_front_matter_name_matches_folder(self):
        for path in SKILLS:
            name = re.search(r"^name: (.+)$", path.read_text(), flags=re.M).group(1).strip()
            self.assertEqual(name, path.parent.name, path)

    def test_front_matter_values_with_a_colon_are_quoted(self):
        for path in SKILLS:
            for key, value in re.findall(r"^(name|description): (.+)$", path.read_text().split("---\n")[1], flags=re.M):
                if ": " in value:
                    self.assertRegex(value, r'^"[^"]*"$', f"{path.parent.name}: quote {key}")

    def test_reference_files_are_all_mentioned(self):
        for path in SKILLS:
            text = path.read_text()
            for ref in (path.parent / "references").iterdir():
                self.assertIn(ref.name, text, f"{path.parent.name}: {ref.name} is never mentioned")

    def test_references_exist_and_are_linked(self):
        for path in SKILLS:
            refs = path.parent / "references"
            for required in ("quality-checklist.md", "sources.md"):
                self.assertTrue((refs / required).exists(), f"{path.parent.name}: missing {required}")
            texts = [path.read_text()] + [p.read_text() for p in refs.glob("*.md")]
            for ref in set(re.findall(r"references/[A-Za-z0-9._-]+[A-Za-z0-9]", "\n".join(texts))):
                self.assertTrue((path.parent / ref).exists(), f"{path.parent.name}: broken {ref}")

    def test_product_context_uses_known_keys(self):
        for path in SKILLS:
            text = path.read_text()
            self.assertIn("## Product context", text, path.parent.name)
            line = re.search(r"\*\*Updates in `product.yaml`:\*\* (.+)", text).group(1)
            for key in re.findall(r"`([a-z_]+)(?:[.\[`])", line):
                self.assertIn(key, TOP_KEYS, f"{path.parent.name}: unknown key {key}")

    def test_every_skill_has_gotchas(self):
        for path in SKILLS:
            text = path.read_text()
            section = re.search(r"## Gotchas\n(.+?)\n## ", text, flags=re.S)
            self.assertIsNotNone(section, f"{path.parent.name}: missing Gotchas")
            self.assertRegex(section.group(1), r"(?m)^- ", path.parent.name)

    def test_description_says_when_to_use(self):
        for path in SKILLS:
            desc = re.search(r"^description: (.+)$", path.read_text(), flags=re.M).group(1)
            self.assertRegex(desc, r"\bUse (when|to|for|at|after)\b", path.parent.name)
            self.assertLessEqual(len(desc), 400, f"{path.parent.name}: description too long")

    def test_jira_skills_share_conventions_and_setup(self):
        jira = sorted(p.parent for p in SKILLS if p.parent.name.startswith("jira-"))
        for ref in ("jira-conventions.md", "team-config.md"):
            first = (jira[0] / "references" / ref).read_text()
            for skill in jira:
                self.assertEqual((skill / "references" / ref).read_text(), first, f"{skill.name}: {ref} differs")
        for skill in jira:
            self.assertIn("## Team setup", (skill / "SKILL.md").read_text(), skill.name)

    def test_former_skill_names_are_gone(self):
        former = {
            "jira-epic", "jira-user-story", "jira-bug", "jira-batch", "jira-story-points-review",
            "scoping-deck", "feature-benchmark", "figma-to-prototype", "prototype-to-design",
            "kpi-definition", "measurement-report",
        }
        files = [ROOT / "README.md", *ROOT.glob("plugins/**/*.md")]
        for path in files:
            if path.parent.name == "product-lifecycle":
                continue  # explains how to read artifacts recorded under former names
            for name in re.findall(r"`([a-z-]+)`", path.read_text()):
                self.assertNotIn(name, former, path)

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
                    self.assertIn(skill, SKILL_NAMES, f"{path.parent.name}: unknown next skill {skill}")


class EntrySkillTest(unittest.TestCase):
    def test_entry_skill_routes_to_every_skill(self):
        text = (ROOT / "plugins/piheros-product-skills/skills" / ENTRY / "SKILL.md").read_text()
        routed = set(re.findall(r"`([a-z-]+)`", text))
        for name in SKILL_NAMES - {ENTRY}:
            self.assertIn(name, routed, f"{ENTRY} does not route to {name}")

    def test_workflows_only_name_existing_skills(self):
        text = (ROOT / "plugins/piheros-product-skills/skills" / ENTRY / "references/workflows.md").read_text()
        for name in set(re.findall(r"`([a-z]+(?:-[a-z]+)+)`", text)):
            self.assertIn(name, SKILL_NAMES, f"workflows.md: unknown skill {name}")


class PluginManifestTest(unittest.TestCase):
    def test_marketplace_and_plugin_versions_match(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        versions = {market["metadata"]["version"]}
        for entry in market["plugins"]:
            manifest = json.loads((ROOT / entry["source"] / ".claude-plugin/plugin.json").read_text())
            self.assertEqual(manifest["name"], entry["name"])
            versions |= {entry["version"], manifest["version"]}
        self.assertEqual(len(versions), 1, versions)

    def test_plugin_ships_only_text_and_its_icon(self):
        # The plugin directory refuses hooks, scripts and package lists from community plugins.
        plugin = ROOT / "plugins/piheros-product-skills"
        allowed = {".claude-plugin/plugin.json", ".claude-plugin/icon.png"}
        for path in plugin.rglob("*"):
            if path.is_file() and str(path.relative_to(plugin)) not in allowed:
                self.assertEqual(path.suffix, ".md", path)
                self.assertFalse(path.read_text(encoding="utf-8").startswith("#!"), path)

    def test_plugin_text_has_no_command_like_words(self):
        # The plugin directory matches words: installs, package managers, variables, options and addresses.
        plugin = ROOT / "plugins/piheros-product-skills"
        words = r"\binstall|\b(npm|npx|pnpm|yarn|pip|pipx|uvx|brew|curl|wget|sudo)\b|node\.js|\bpython|\$[A-Za-z{(]|&#|(?<![\w-])--[a-z]|SessionStart|CLAUDE\.md|AGENTS\.md|\.mcp\.json"
        address = r"https?://|\b[a-z0-9-]+\.(com|org|dev|io|net|gov|top)\b"
        for path in plugin.rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(re.search(words, text, re.I), f"{path}: {re.search(words, text, re.I)}")
            if path.name != "README.md":
                self.assertIsNone(re.search(address, text), f"{path}: {re.search(address, text)}")


if __name__ == "__main__":
    unittest.main()
