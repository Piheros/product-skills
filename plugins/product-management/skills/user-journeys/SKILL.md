---
name: user-journeys
description: Define target user journeys with AI moments, human checks, exceptions and measurable success events.
---

# Target journeys

Read supplied evidence and existing personas, processes, scope and KPI
definitions. For each selected persona and use case, describe trigger,
preconditions, ordered steps, user and system actions, AI moments, sources,
human checks, failure paths and success event. Link the event to an existing
KPI when possible; flag missing definitions rather than inventing them.

Write `product/design/journeys.md` with stable `J` IDs. If product context
exists, update only relevant `journeys` entries, preserving existing IDs.
Report assumptions, unresolved edge cases and inputs for screens and stories.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `personas`, `pain_points`, `metrics`.
- **Writes:** `product/design/journeys.md`.
- **Updates in `product.yaml`:** `journeys` (`J` IDs, success event, KPI ID); and adds its output under `artifacts.user-journeys`.
- **Feeds:** `kpi-definition`, `prd`, `figma-screen-builder`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
