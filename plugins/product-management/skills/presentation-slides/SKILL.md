---
name: presentation-slides
description: Create a presentation (PPTX) from a brief, or restyle an existing one with user-provided visual guidance. Use for any deck or slides other than a product scoping deck: reviews, status updates, pitches, workshops, launch decks.
---

# Presentation slides

For a new deck, identify audience, objective, sources and language. Propose a
story and create a JSON specification following `references/deck-format.md`
in this skill's folder. Generate a neutral PPTX with this skill's
`scripts/build_deck.py`; report
the result and unresolved facts. Do not invent figures, quotations or images.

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
- Invented figures, quotations or images.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** any key relevant to the deck's topic.
- **Writes:** `product/presentations/<name>.pptx` and its JSON.
- **Updates in `product.yaml`:** `artifacts`; and adds its output under `artifacts.presentation-slides`.
- **Feeds:** none by default.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** none (standalone output). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **If the deck closes a step:** `using-product-skills` to pick the next one.

## References

- `references/deck-format.md`: JSON format for the slide generator
- `references/example-deck.json`: example input for the slide generator
- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
