---
name: scoping-deck
description: Create a product scoping presentation (PPTX) from a brief, discovery notes and evidence. Use when asked for a scoping, framing or kickoff deck that presents a product's problem, MVP scope, KPIs and roadmap to stakeholders.
---

# Scoping deck

Read the brief and available product context. Propose a story and explicitly
mark assumptions and missing evidence. By default cover: objective, current
workflow, pain points, vision, personas, use cases, MVP scope, architecture,
data, business rules, KPIs, roadmap, decisions, next steps and closing.
Adapt the sequence to the request. Never invent business facts.

Write a JSON specification in the user's project following
`references/deck-format.md` in this skill's folder. Generate the deck with
this skill's `scripts/build_deck.py` and report its path, assumptions and
unresolved facts. The neutral generator supports basic layouts, not a branded
template; do not promise a specific visual identity. Review the rendered
result when a presentation viewer is available.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Promising a branded or specific visual identity: the bundled generator is neutral.
- Business facts invented to fill a slide. Mark them as missing evidence.
- Reporting the deck as done before `scripts/build_deck.py` ran without error and the result was reviewed.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `product`, `pain_points`, `personas`, `use_cases`, `requirements`, `metrics`, `roadmap`.
- **Writes:** `product/definition/scoping-deck.pptx` and its JSON.
- **Updates in `product.yaml`:** `artifacts`; and adds its output under `artifacts.scoping-deck`.
- **Feeds:** `product-docs`, `jira-epic`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Definition (side output). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default, once the scope is approved:** `jira-epic` to open the epics.
- **To publish the scope:** `product-docs`.

## References

- `references/deck-format.md`: JSON format for the slide generator
- `references/example-deck.json`: example input for the slide generator
- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
