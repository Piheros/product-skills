# Contributing

Issues and pull requests are welcome.

## Add a skill to an existing plugin

1. Create `plugins/<plugin>/skills/<skill-name>/SKILL.md` with `name` and
   `description` front matter. The `description` says what the skill does
   and when to use it.
2. Keep the folder self-contained: put scripts in `scripts/` and reference
   material in `references/` inside the skill folder, and refer to them with
   relative paths. Someone must be able to copy just this folder.
3. Add `references/template.md` and `references/quality-checklist.md`
   (and ideally `references/example.md`, using the fictional "Fieldnote"
   product), and point to them from `SKILL.md`.
4. Never include company names, client names, people, private URLs, internal
   IDs or proprietary assets.
5. End `SKILL.md` with a `## Next step` section (before `## References`):
   the workflow it belongs to, the default next skill and the conditional
   ones. See any existing skill for the format.
6. Add the skill to the routing table in
   `plugins/product-management/skills/using-product-skills/SKILL.md`, and to
   `references/workflows.md` there if it is a step of a workflow.
7. Add the skill to the table in `README.md`.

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
