---
name: personas
description: Create or challenge evidence-based product personas from interviews, workshops and discovery notes. Use when asked for personas, user segments or archetypes, or to check existing personas against research.
---

# Personas

Read supplied sources and existing product discovery context. Group users by
mission and needs, not demographics. Propose the MVP groups and ask for
agreement before writing. For each persona record a stable ID, role, mission,
tools, tasks, pain points, typical questions, trust conditions and success.
Label every claim as sourced fact or hypothesis and suggest how to validate
each hypothesis. Avoid names and personal data; do not invent demographic
details. Identify secondary personas separately.

Write `product/discovery/personas.md`; if `product/product.yaml` exists, update
only `personas`, preserving IDs and other fields. Report open questions and
the next discovery or definition step.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Grouping users by demographics or job title instead of mission and needs.
- Inventing names, ages or quotes to make a persona vivid. Keep IDs and roles, and label every claim as sourced fact or hypothesis.
- Writing every persona before the user agreed on the MVP groups.
- Renumbering existing `P` IDs when updating `product.yaml`.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `insights`, `pain_points`, interview synthesis.
- **Writes:** `product/discovery/personas.md`.
- **Updates in `product.yaml`:** `personas` (`P` IDs); and adds its output under `artifacts.personas`.
- **Feeds:** `user-journeys`, `competitive-analysis`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Discovery (step 3 of 4). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `user-journeys` to design each persona's target journey.
- **If the market context is unknown:** `competitive-analysis`.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
