---
name: measurement-report
description: Compare product KPI actuals with baselines and targets, summarize feedback and recommend the next iteration. Use after a launch or pilot, for a results review or post-launch report, or to decide whether to continue, fix, extend or retire a feature.
---

# Measurement report

Read existing product metrics and user-provided measurement evidence. For
each KPI and north star show definition, cohort, period, baseline, target,
actual, delta, source and status. Clearly distinguish missing data from
zero, and do not claim significance without sufficient evidence.

Summarize journey success, evaluation outcomes, feedback themes, caveats,
learnings and hypotheses. Recommend continue, fix, extend or retire, with
evidence and trade-offs. Write `product/iteration/measurement-report.md`;
update relevant metric actuals in `product/product.yaml` only with user
confirmation. Do not reset gates or change lifecycle stage; propose
`product-lifecycle` loop as the next step.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Missing data reported as zero.
- Significance claimed on small samples or short periods.
- Changing the lifecycle stage or gates: propose it to `product-lifecycle` instead.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `metrics`, `journeys`, `okrs`, `launch`, `releases`.
- **Writes:** `product/iteration/measurement-report.md`.
- **Updates in `product.yaml`:** `metrics[].actual` (after confirmation); and adds its output under `artifacts.measurement-report`.
- **Feeds:** `product-lifecycle` (loop).

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Launch and measure (step 3 of 4). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `product-lifecycle` in Loop mode to record decisions and open the next cycle.
- **To act on the next hypotheses:** `jira-user-story`.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
