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

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
