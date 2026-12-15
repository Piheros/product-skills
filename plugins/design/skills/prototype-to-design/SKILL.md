---
name: prototype-to-design
description: Align an existing prototype with user-provided design guidance (Figma library, tokens, styles) in code or Figma, without bundling a design system. Use when asked to apply a design system, restyle a prototype or bring it in line with brand guidelines.
---

# Prototype to design

Inspect the source prototype and ask for the target design guidance: a Figma
library, tokens, styles or examples the user is authorized to use. Do not
assume a library, copy proprietary assets or invent tokens. If no guidance is
available, offer a neutral style and label it as such.

Inventory screens, components, tokens and behavior. Propose a mapping and
identify missing components before modifying anything. With approval, adapt
the requested screens in the user's project or target Figma file; do not edit
the source library. Preserve content, information architecture and behavior
unless the user approves changes. Test build, interactions, accessibility and
responsive layouts as available. Report deviations, missing assets and
unverified checks; never claim compliance without evidence.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Assuming a design library or inventing tokens.
- Changing content, information architecture or behavior while restyling.
- Editing the source library.
- Claiming compliance without evidence.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `prototype`, `designs`, `links.designs`.
- **Writes:** `product/design/design-alignment.md`.
- **Updates in `product.yaml`:** `prototype.alignment` (status, open gaps); and adds its output under `artifacts.prototype-to-design`.
- **Feeds:** `ux-heuristic-review`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Design and prototype (step 4 of 5). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `prototype-to-video` to record a demo of the aligned prototype.
- **To re-check usability after the changes:** `ux-heuristic-review`.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
