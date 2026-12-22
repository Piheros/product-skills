---
name: kpi
description: Define a north star and KPIs (exact formulas, sources, baselines, targets), or report actuals against targets and recommend the next iteration. Use to choose or review metrics, write a metrics spec, or after a launch or pilot for a results review and to decide whether to continue, fix, extend or retire a feature.
---

# KPI

Two modes on the same metrics: **Define** them before building, **Report** on
them once there is data. If the user asks for a report and no metric is
defined, run Define first on the two or three metrics that matter.

## Define

Follow `references/metric-template.md` (see `references/metric-example.md`).

Start from the product goal, user journeys and decisions the metrics must
inform. Propose one north star metric that reflects value delivered to users,
then a small set of supporting KPIs across adoption, engagement, quality,
efficiency and business outcome, plus guardrail metrics that must not degrade.

For each metric write a specification:

- ID (`K1`...), name and the question it answers
- Exact formula, numerator and denominator, unit
- Population and segments, time window, inclusions and exclusions
- Event or data source, with the events or tables needed and their owner
- Baseline (or how to obtain it), target and the reasoning for the target
- Leading or lagging, frequency, dashboard location
- Known biases and ways the metric could be gamed

Never invent baselines or targets; mark them as to be confirmed. List the
tracking or instrumentation work needed. Check that the set is small,
non-overlapping and linked to goals.

Write `product/definition/kpis.md` in the user's project. If
`product/product.yaml` exists, update only the `metrics` entries after
confirmation, preserving existing IDs.

## Report

Follow `references/report-template.md` (see `references/report-example.md`).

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

- A formula without numerator, denominator, population or time window.
- Invented baselines or targets. Mark them as to be confirmed.
- A vanity metric as north star, or no guardrail metric.
- Too many KPIs, overlapping each other.
- Missing data reported as zero.
- Significance claimed on small samples or short periods.
- Changing the lifecycle stage or gates: propose it to `product-lifecycle` instead.

## Excuses to refuse

Reasons that sound sensible for skipping a step, and the answer to give.

| Excuse | Answer |
|---|---|
| "We'll add the KPI later." | Without a baseline taken before launch, the effect can no longer be measured. Define it now, even with one metric. |
| "There is no baseline, so I'll put a reasonable one." | Write "TBC" and how to obtain it. An invented baseline makes every later result wrong. |
| "The number went up, so it worked." | Check the period, the cohort, seasonality and the guardrails first, then say what is still uncertain. |
| "The target was missed by a little, call it on track." | Report the status the target gives. The explanation goes in the caveats. |

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `journeys`, `okrs`, `metrics`, `launch`, `releases`.
- **Writes:** `product/definition/kpis.md` (define) or `product/iteration/measurement-report.md` (report).
- **Updates in `product.yaml`:** `metrics` (north star, `K` IDs, guardrails; `metrics[].actual` in report mode, after confirmation); and adds its output under `artifacts.kpi`.
- **Feeds:** `prd`, `product-lifecycle` (loop).

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Definition (step 6 of 6) in define mode, Launch and measure (step 3 of 4) in report mode. All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default, after Define:** `prd` to add the KPIs and guardrails to the requirements.
- **To track the events the KPIs need, or act on the next hypotheses:** `jira-ticket`.
- **After Report:** `product-lifecycle` in Loop mode to record decisions and open the next cycle.

## References

- `references/metric-template.md`, `references/metric-example.md`: structure and worked example of a metric specification
- `references/report-template.md`, `references/report-example.md`: structure and worked example of a measurement report
- `references/quality-checklist.md`: criteria per mode, to check before presenting
- `references/sources.md`: established frameworks and public references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
