---
name: presentation-slides
description: Create a neutral presentation or restyle an existing presentation with user-provided visual guidance.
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

## References

- `references/deck-format.md`: JSON format for the slide generator
- `references/example-deck.json`: example input for the slide generator
- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
