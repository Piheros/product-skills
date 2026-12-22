---
name: product-lifecycle
description: Run a product development lifecycle with shared product context, stage gates, metrics and next steps. Use to start a product, check status, close a gate or plan an iteration.
---

# Product lifecycle

Use the open project's `product/` folder, never the plugin directory. Work in
the user's language. Do not invent evidence, metrics, links, owners or dates.

## Initialize

Collect the product name and any known owner, language and project links.
Create `product/product.yaml` only if absent, following
`references/template.md`, with stage `discovery`, cycle 1, and unknown values
as null or empty collections. Never overwrite an existing product context.

`product.yaml` is the contract that lets the 23 skills feed each other: each
skill reads the keys it needs, writes its deliverable under `product/`, updates
only its own keys and records its output under `artifacts.<skill-name>`.
Stable IDs make the chain traceable:

| ID | Entity | Written by |
|---|---|---|
| `I1` | insight | `user-interviews` |
| `PP1` | pain point | `process-mapping` |
| `P1` | persona | `personas` |
| `J1` | journey | `user-journeys` |
| `UC1` | use case | `brd` |
| `R1` | requirement | `prd` |
| `K1` | KPI | `kpi` |
| `O1` / `KR1.1` | objective / key result | `okr` |
| `UX1` | UX finding | `ux-heuristic-review` |
| Jira keys | epics, stories and bugs | `jira-ticket` |

Contexts created before v0.8.0 may list artifacts under former skill names
(`jira-epic`, `kpi-definition`, `scoping-deck`...). Read them as they are and
never rename them; new outputs use the current names.

Skills preserve other fields and never renumber existing IDs. In **Status**
mode, use `artifacts` to list what exists and which link of the chain is
missing.

## Stages and evidence

| Stage | Evidence | Suggested skills |
|---|---|---|
| discovery | problem, current processes, evidence-based personas, landscape | `user-interviews`, `process-mapping`, `personas`, `competitive-analysis` |
| definition | vision, MVP scope, requirements, priorities, north star and KPI definitions | `brd`, `prd`, `rice-prioritization`, `roadmap`, `okr`, `kpi`*, `presentation-slides`, `product-docs` |
| design | target journeys, screens, usability and human checks | `user-journeys`, `competitive-analysis`, `figma-screen-builder`*, `ux-heuristic-review`* |
| development | stories, testable prototype | `jira-ticket`, `jira-review`, `prototype`* |
| launch | acceptance results, launch plan and decision | `jira-uat-tester`, `jira-ticket`, `launch-plan`*, `release-notes`, `prototype-to-video`* |
| iteration | KPI actuals, feedback, learnings | `kpi`* |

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

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Writing `product/` inside the plugin directory instead of the user's project.
- Overwriting an existing `product.yaml` when initializing.
- Marking a gate done without evidence.
- Leaving invalid YAML after an update: validate before and after.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** every key, and the files listed under `artifacts`.
- **Updates in `product.yaml`:** `stage`, `cycle`, `gates`, `decisions` (after confirmation); and adds its output under `artifacts.product-lifecycle`.
- **Feeds:** the skill suggested for the first open gate.

## Next step

**Workflow:** every workflow (entry and loop). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `using-product-skills` to pick the workflow that closes the first open gate.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
