---
name: presentation-slides
description: "Create a presentation (PPTX) from a brief, or restyle an existing one with user-provided visual guidance. Use for any deck or slides: scoping, framing or kickoff decks (problem, MVP scope, KPIs, roadmap), reviews, status updates, pitches, workshops, launch decks."
---

# Presentation slides

For a new deck, identify audience, objective, sources and language. Propose a
story and create a JSON specification following `references/deck-format.md`
in this skill's folder. Generate a neutral PPTX with this skill's
`scripts/build_deck.py`; report
the result and unresolved facts. Do not invent figures, quotations or images.

## Scoping deck

For a scoping, framing or kickoff deck, build the story from the product
context. By default cover: objective, current workflow, pain points, vision,
personas, use cases, MVP scope, architecture, data, business rules, KPIs,
roadmap, decisions, next steps and closing. Adapt the sequence to the
request, mark assumptions and missing evidence, and never invent business
facts. `references/example-deck.json` is a scoping deck.

## Restyling

For restyling, inspect the source file and ask for the target visual guidance.
The bundled generator creates new simple slides and does not restyle existing
files or preserve their geometry, animations, charts or embedded objects.
Use appropriate available tools only if they can satisfy the requested scope;
otherwise explain the limitation and offer a neutral reconstruction after
approval. Preserve the source and verify the resulting slides visually when
possible. Use only fonts, logos and images supplied or authorized by the user.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Claiming the bundled generator restyles an existing file: it only builds new, simple slides.
- Fonts, logos or images the user did not supply or authorize.
- Invented figures, quotations, images or business facts. Mark them as missing evidence.
- Promising a branded visual identity: the bundled generator is neutral.
- Reporting the deck as done before `scripts/build_deck.py` ran without error and the result was reviewed.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** any key relevant to the deck's topic; for a scoping deck, `product`, `pain_points`, `personas`, `use_cases`, `requirements`, `metrics` and `roadmap`.
- **Writes:** `product/presentations/<name>.pptx` and its JSON (`product/definition/scoping-deck.pptx` for a scoping deck).
- **Updates in `product.yaml`:** `artifacts`; and adds its output under `artifacts.presentation-slides`.
- **Feeds:** `product-docs`, `jira-ticket` (scoping deck).

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Definition (side output), or standalone. All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Once a scope is approved:** `jira-ticket` to open the epics.
- **To publish the scope:** `product-docs`.
- **If the deck closes another step:** `using-product-skills` to pick the next one.

## References

- `references/deck-format.md`: JSON format for the slide generator
- `references/example-deck.json`: example input for the slide generator
- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
