# Workflows

Six chains of skills. Each step lists what it hands to the next one. A
workflow can start at any step and stop whenever the user wants. Skills
marked * are in the `design`, `data` or `marketing` plugins.

Every skill ends with a **Next step** section that suggests the following
skill. The suggestion is always one line, and the next skill starts only
after the user agrees.

## 1. Discovery

From raw field knowledge to target journeys.

| Step | Skill | Hands on |
|---|---|---|
| 1 | `user-interviews` | Insights `I1...` with quotes and frequency |
| 2 | `process-mapping` | As-is process and pain points `PP1...` |
| 3 | `personas` | Personas `P1...`, facts vs hypotheses |
| 4 | `user-journeys` | Target journeys `J1...`, AI moments, success events |

**Then:** Definition (`brd` or `prd`), or `kpi-definition`* from the success events.

## 2. Market research

From the market to one feature's requirements.

| Step | Skill | Hands on |
|---|---|---|
| 1 | `competitive-analysis` | Competitors, positioning, gaps |
| 2 | `feature-benchmark` | How competitors implement the feature, patterns to reuse or avoid |
| 3 | `prd` | Requirements `R1...` informed by the benchmark |

## 3. Definition

From a use case to a prioritized, measurable plan.

| Step | Skill | Hands on |
|---|---|---|
| 1 | `brd` | Use cases `UC1...`, business value, constraints |
| 2 | `prd` | Requirements `R1...` with acceptance criteria |
| 3 | `rice-prioritization` | Scored and ranked features |
| 4 | `roadmap` | Now / Next / Later by outcome |
| 5 | `okr` | Objectives `O1` and key results `KR1.1` |
| 6 | `kpi-definition`* | North star and KPIs `K1...` with exact formulas |

**Side outputs:** `scoping-deck` to present the scope, `product-docs` to
publish it. **Then:** Jira delivery (`jira-epic`) and Design (`figma-screen-builder`*).

## 4. Design and prototype

From requirements to a tested, presentable prototype. Needs the `design` plugin.

| Step | Skill | Hands on |
|---|---|---|
| 1 | `figma-screen-builder`* | Screens for each requirement and state |
| 2 | `figma-to-prototype`* | Coded, clickable prototype and its URL |
| 3 | `ux-heuristic-review`* | Findings `UX1...` with severity |
| 4 | `prototype-to-design`* | Prototype aligned with the design system |
| 5 | `prototype-to-video`* | Demo video for stakeholders or the launch |

**Loop:** major UX findings go back to `figma-screen-builder`* or become
stories in `jira-user-story`.

## 5. Jira delivery

From an epic to tested, documented stories.

| Step | Skill | Hands on |
|---|---|---|
| 1 | `jira-epic` | Epic key, scope and planned breakdown |
| 2 | `jira-user-story` | Story keys with Given/When/Then criteria and validation tests |
| 3 | `jira-story-points-review` | Challenged estimates, split proposals, sprint-ready stories |
| 4 | `jira-uat-tester` | Verdict per story with evidence, once developed |
| 5 | `jira-bug` | Bugs for failed tests, linked to the tested story; then back to step 4 |
| 6 | `product-docs` | Confluence page for the delivered feature |

**Bulk variant:** `jira-batch` replaces steps 1-2 for many tickets, and
audits compliance or priorities. **Then:** Launch and measure.

## 6. Launch and measure

From accepted stories to the next cycle.

| Step | Skill | Hands on |
|---|---|---|
| 1 | `launch-plan`* | Messaging, channels, readiness checklist |
| 2 | `release-notes` | User-facing notes from done stories and fixed bugs |
| 3 | `measurement-report` | KPI actuals vs targets, learnings, next hypotheses |
| 4 | `product-lifecycle` | Loop mode: next cycle and gates |

## End to end

```text
Discovery ─┐
           ├─> Definition ─┬─> Jira delivery ──┬─> Launch and measure ─> product-lifecycle (next cycle)
Market ────┘               └─> Design ─────────┘
```

`product-lifecycle` (Status mode) tells which workflow to resume when the
user does not know.
