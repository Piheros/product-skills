---
name: figma-screen-builder
description: Create, edit or audit Figma screens using user-provided design guidance or a neutral visual style. Use when asked to design, mock up or draw screens in Figma, or to check existing Figma frames against a spec or design system.
---

# Figma screen builder

Ask for the target Figma file, screen specification and whether a design
library is supplied. Inspect the target, available components and relevant
variables through the available Figma integration. Treat any supplied
library as read-only; never edit a library or unrelated frames. Confirm the
target and plan before writing.

If a library is provided, resolve components, variants and tokens from that
library and document gaps. If none is provided, use a consistent neutral
style and local components, without asserting design-system compliance.
Preserve accessibility, meaningful names, responsive behavior, component
states and user-provided content. Mark missing content rather than inventing.

Create or update only approved frames. For audit, compare against explicit
criteria and report evidence, unknowns and deviations without making changes.
Inspect rendered screens, report links and limitations; do not claim visual
fidelity or compliance if not verified.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Editing the supplied library or frames outside the approved scope.
- Claiming design-system compliance while using the neutral style.
- Invented content instead of marked placeholders.
- Claiming visual fidelity without inspecting the rendered screens.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `journeys`, `requirements`, `backlog.stories`, `links.designs`.
- **Writes:** Figma frames (after approval).
- **Updates in `product.yaml`:** `designs` (screen, frame link, journey step, status); and adds its output under `artifacts.figma-screen-builder`.
- **Feeds:** `figma-to-prototype`, `ux-heuristic-review`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Design and prototype (step 1 of 5). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `figma-to-prototype` to turn the frames into a clickable prototype.
- **To review the screens first:** `ux-heuristic-review`.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
