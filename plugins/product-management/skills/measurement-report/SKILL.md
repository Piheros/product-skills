---
name: measurement-report
description: Compare product KPI actuals with baselines and targets, summarize feedback and recommend the next iteration.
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

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
