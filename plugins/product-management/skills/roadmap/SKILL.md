---
name: roadmap
description: Build or update an outcome-based product roadmap (Now / Next / Later or by quarter) from goals, priorities and constraints. Use for roadmaps, release planning or stakeholder roadmap updates.
---

# Product roadmap

Read the strategy, OKRs, prioritized backlog and known constraints (team
capacity, dependencies, commitments, deadlines). Ask for the audience
(team, leadership, customers) and preferred format: Now / Next / Later
(default) or time-based.

Organize the roadmap around outcomes, not feature lists. For each item give
the problem or objective, expected outcome and KPI, scope, confidence level,
dependencies and owner when known. Keep commitments in "Now" and keep
"Later" deliberately loose. Never invent dates or commitments; mark estimates
and their confidence.

Use `references/template.md` (see `references/example.md`) and check the
result with `references/quality-checklist.md`. Check consistency: every item links to a goal, capacity is not exceeded, and
dependencies are ordered. List what was deliberately left out and why.
Adapt detail to the audience; external versions exclude internal estimates
and confidential items unless the user approves.

Write `product/definition/roadmap.md` in the user's project, with an optional
Mermaid timeline. Offer to turn it into slides with `presentation-slides`.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- A feature list instead of outcomes.
- Dates or commitments the user did not give, especially in Next and Later.
- Planned work above the team's capacity.
- Internal estimates or confidential items left in an external version.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `priorities`, `okrs`, `metrics`.
- **Writes:** `product/definition/roadmap.md`.
- **Updates in `product.yaml`:** `roadmap` (now / next / later with item IDs); and adds its output under `artifacts.roadmap`.
- **Feeds:** `okr`, `presentation-slides`, `jira-ticket`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Definition (step 4 of 6). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `okr` to set objectives and key results for the Now horizon.
- **To present it:** `presentation-slides`.
- **To start delivery:** `jira-ticket` for the Now items.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
