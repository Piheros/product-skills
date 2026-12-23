"""Generate the file printed by the SessionStart hook.

It holds only the rule and the routing table of the `using-product-skills`
entry skill: enough to pick a skill, without loading the workflows. Run it
after editing that skill; a test fails when the file is out of date.
"""
import json
import re
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1] / "plugins/piheros-product-skills"
SKILL = PLUGIN / "skills/using-product-skills/SKILL.md"
OUTPUT = PLUGIN / "hooks/session-start.json"
SECTIONS = ("The rule", "Route the request")
INTRO = (
    "The piheros-product-skills plugin is installed. Below is the routing part of its "
    "entry skill, using-product-skills. Apply it only to product requests. Load the "
    "chosen skill with the Skill tool, and load using-product-skills itself for "
    "workflows, handoffs or when two skills fit."
)


def build():
    text = SKILL.read_text(encoding="utf-8")
    parts = [INTRO]
    for title in SECTIONS:
        parts.append(re.search(rf"^## {title}\n.*?(?=^## |\Z)", text, flags=re.M | re.S).group(0).strip())
    output = {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": "\n\n".join(parts)}}
    return json.dumps(output, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    OUTPUT.write_text(build(), encoding="utf-8")
