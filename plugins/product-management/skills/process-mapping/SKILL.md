---
name: process-mapping
description: "Map an existing business process as it is today: actors, steps, handoffs, data, tools and pain points. Use when asked to map, document or diagnose a current (as-is) process or workflow before designing a solution."
---

# Current process mapping

Read supplied evidence and, if present, `product/product.yaml` and existing
discovery files. Map the current process without assuming an AI solution.
For each step record trigger, actor, action, tool, input, output, handoff and
pain point. Separate observations and sources from hypotheses. Identify
exceptions and unresolved questions; do not invent facts or personal data.

Write `product/discovery/processes.md`, with stable `PP` IDs and an optional
Mermaid flow. If product context exists, update only relevant `pain_points`
entries without renumbering. Report assumptions, missing evidence and next
steps. Stop and report invalid YAML or write errors.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Drifting into the target process or an AI solution while mapping the current one.
- Filling gaps with plausible steps. An unknown step goes to open questions, not into the map.
- Overwriting or renumbering existing `pain_points` entries.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `personas`, `insights`, `pain_points`.
- **Writes:** `product/discovery/processes.md`.
- **Updates in `product.yaml`:** `pain_points` (`PP` IDs); and adds its output under `artifacts.process-mapping`.
- **Feeds:** `personas`, `user-journeys`, `brd`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Discovery (step 2 of 4). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `personas` to build personas from the interviews and pain points.
- **If the goal is already a use case:** `brd` to frame how to remove these pain points.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
