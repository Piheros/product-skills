# Contributing

Issues and pull requests are welcome.

## First, a mode or a new skill?

Prefer a mode in an existing skill when it shares the same rules, sources or
tool (for example market and feature modes in `competitive-analysis`). Create
a new skill only when the deliverable and its method are different. In a skill
with modes, keep `SKILL.md` short and put each mode's template and example in
its own file in `references/`, read only when needed.

## Add a skill to an existing plugin

1. Create `plugins/<plugin>/skills/<skill-name>/SKILL.md` with `name` and
   `description` front matter. Claude picks a skill from its description
   alone, so write it as a trigger: one sentence on what the skill does,
   then `Use when...` (or `Use to...`) with the words a user would type.
   Keep it under 400 characters; rules belong in the body. Put it in double
   quotes if it contains a colon, or the front matter is not valid YAML.
2. Keep the folder self-contained: put scripts in `scripts/` and reference
   material in `references/` inside the skill folder, and refer to them with
   relative paths. Someone must be able to copy just this folder.
3. Add `references/template.md` and `references/quality-checklist.md`
   (and ideally `references/example.md`, using the fictional "Fieldnote"
   product), and point to them from `SKILL.md`.
4. Never include company names, client names, people, private URLs, internal
   IDs or proprietary assets.
5. Add a `## Gotchas` section before `## Product context`: the places where
   Claude goes wrong with this skill. Start with the traps you know and add
   a line each time a new one shows up in real use. If Claude tends to skip
   a step, add an `## Excuses to refuse` table: the excuse, and its answer.
6. End `SKILL.md` with a `## Next step` section (before `## References`):
   the workflow it belongs to, the default next skill and the conditional
   ones. See any existing skill for the format.
7. Add the skill to the routing table in
   `plugins/product-management/skills/using-product-skills/SKILL.md`, and to
   `references/workflows.md` there if it is a step of a workflow.
8. Add the skill to the table in `README.md`.

## Add a new function (engineering, sales, support...)

1. Create `plugins/<function>/.claude-plugin/plugin.json` (copy the
   product-management one and adapt it).
2. Add skills under `plugins/<function>/skills/`.
3. Register the plugin in `.claude-plugin/marketplace.json`.
4. Add a section to `README.md`.

## Tests

```sh
pip install "python-pptx>=1.0,<2"
python -m unittest discover -s tests -v
```
