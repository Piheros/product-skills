---
name: scoping-deck
description: Create a neutral product scoping presentation from a brief, discovery notes and evidence.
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

## References

- `references/deck-format.md`: JSON format for the slide generator
- `references/example-deck.json`: example input for the slide generator
- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
