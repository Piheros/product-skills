---
name: okr
description: Draft, review or score OKRs (objectives and key results) for a product or team. Use when setting quarterly goals, reviewing OKR quality or grading OKRs at the end of a period.
---

# OKRs

## Draft

Start from the strategy and the period. Propose two to four objectives: each
qualitative, inspiring and focused on an outcome. For each objective propose
two to four key results that are measurable outcomes (not tasks), with a
baseline, target, metric definition, data source and owner. Separate
committed from aspirational OKRs. List the main initiatives expected to move
each key result, without confusing them with key results.

## Review

Check each OKR against these rules and propose fixes: outcome not output,
measurable with an existing or planned data source, baseline known,
ambitious but credible, not too many, aligned with higher-level goals,
no conflicting incentives.

## Score

For each key result compute progress from baseline to target (0.0 to 1.0)
using the actual values the user supplies. Mark missing data as unknown,
not zero. Summarize learnings and what to carry over.

Never invent baselines or actuals. Write `product/definition/okrs-<period>.md`
in the user's project. Link key results to KPI IDs in `product/product.yaml`
when present, and suggest `kpi-definition` for unclear metrics.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Key results that are tasks or outputs ("launch X") instead of measurable outcomes.
- Missing data scored as zero instead of unknown.
- Invented baselines or actuals.
- Too many objectives or key results to focus on.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `metrics`, `roadmap`.
- **Writes:** `product/definition/okrs-<period>.md`.
- **Updates in `product.yaml`:** `okrs` (`O` / `KR` IDs linked to `K` IDs); and adds its output under `artifacts.okr`.
- **Feeds:** `kpi-definition`, `roadmap`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Definition (step 5 of 6). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `kpi-definition` (`data` plugin) to give each key result an exact formula and data source.
- **If the OKRs change what is Now:** `roadmap`.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
