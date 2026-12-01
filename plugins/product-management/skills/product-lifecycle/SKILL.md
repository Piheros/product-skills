---
name: product-lifecycle
description: Run a product development lifecycle with shared product context, stage gates, metrics and next steps. Use to start a product, check status, close a gate or plan an iteration.
---

# Product lifecycle

Use the open project's `product/` folder, never the plugin directory. Work in
the user's language. Do not invent evidence, metrics, links, owners or dates.

## Initialize

Collect the product name and any known owner, language and project links.
Create `product/product.yaml` only if absent, with `product`, `stage`,
`cycle`, `links`, `gates`, `personas`, `pain_points`, `journeys` and `metrics`
keys. Initialize the stage to `discovery`, cycle to 1, and unknown values to
null or empty collections. Never overwrite an existing product context.

Use stable IDs (`P1` personas, `PP1` pain points, `J1` journeys, `K1` KPIs).
Skills update only fields relevant to their deliverable, preserve other
fields, and do not renumber existing IDs.

## Stages and evidence

| Stage | Evidence | Suggested skills |
|---|---|---|
| discovery | problem, current processes, evidence-based personas, landscape | `user-interviews`, `process-mapping`, `personas`, `competitive-analysis` |
| definition | vision, MVP scope, requirements, priorities, north star and KPI definitions | `brd`, `prd`, `rice-prioritization`, `roadmap`, `okr`, `kpi-definition`*, `scoping-deck`, `product-docs` |
| design | target journeys, screens, usability and human checks | `user-journeys`, `feature-benchmark`, `figma-screen-builder`*, `ux-heuristic-review`* |
| development | stories, testable prototype | `jira-epic`, `jira-user-story`, `figma-to-prototype`* |
| launch | acceptance results, launch plan and decision | `jira-uat-tester`, `launch-plan`*, `release-notes`, `prototype-to-video`* |
| iteration | KPI actuals, feedback, learnings | `measurement-report` |

Skills marked * belong to the separate `data`, `design` or `marketing`
plugins; suggest them only if installed, otherwise mention they exist.

## Modes

- **Status:** inspect the context and evidence; show each stage, missing
  evidence, metric readiness and one recommended next action.
- **Next:** identify the first unresolved gate and suggest a relevant skill
  with available context; get agreement before invoking it.
- **Gate:** show actual evidence for each criterion. A stored completion
  without evidence is uncertain, not complete. Propose done or waived with
  reason; write gate or stage changes only after user confirmation.
- **Loop:** compare measured results with targets, record decisions and next
  hypotheses, and propose the next cycle. Preserve previous evidence; change
  cycle or gates only after confirmation.

Validate YAML before and after updates. Stop and report parsing or write errors.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
