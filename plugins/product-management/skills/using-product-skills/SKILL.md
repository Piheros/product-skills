---
name: using-product-skills
description: Entry point to the product skills. Use at the start of any product request (discovery, interviews, personas, BRD, PRD, prioritization, roadmap, OKRs, KPIs, Jira epics, stories, bugs, estimates, acceptance tests, Figma, prototypes, launch, release notes, measurement) to pick the right skill or workflow, when the user asks which skill to use, or what to do next.
---

# Using product skills

This skill routes a product request to the right skill and keeps the skills
chained in workflows. It does not produce a deliverable itself.

## The rule

Before answering a product request, check whether one of the skills below
fits, even for a short question or a quick draft. If one fits:

1. Say in one line which skill you use and why:
   `Using jira-user-story to write the offline-save story.`
2. Follow that skill exactly, including its checklist and its approval gate.
3. At the end, follow the skill's **Next step** section: suggest the next
   skill of the workflow in one line, and start it only after the user agrees.

If no skill fits, or the request is not product work (code, email, general
question), answer normally and do not mention this skill. User instructions
always win over a skill: if the user says "just a quick draft" or "skip the
workflow", do that.

## Route the request

| The user wants to... | Skill |
|---|---|
| Know where the product stands, close a gate, plan the next cycle | `product-lifecycle` |
| Prepare or synthesize user interviews | `user-interviews` |
| Map a current process and its pain points | `process-mapping` |
| Build personas | `personas` |
| Design target journeys | `user-journeys` |
| Analyze a market or competitors | `competitive-analysis` |
| See how competitors implement one feature | `feature-benchmark` |
| Write business requirements for a use case | `brd` |
| Write a PRD | `prd` |
| Prioritize a list of features | `rice-prioritization` |
| Build a roadmap | `roadmap` |
| Draft, review or score OKRs | `okr` |
| Define a north star, KPIs or guardrails | `kpi-definition`* |
| Present a scope, or make any deck | `scoping-deck`, `presentation-slides` |
| Create or tidy Jira epics | `jira-epic` |
| Write user stories | `jira-user-story` |
| Challenge a sprint's estimates | `jira-story-points-review` |
| Report a bug | `jira-bug` |
| Create, audit or reprioritize many tickets at once | `jira-batch` |
| Test stories in the browser before release | `jira-uat-tester` |
| Document a feature in Confluence | `product-docs` |
| Create or audit Figma screens | `figma-screen-builder`* |
| Turn Figma frames into a coded prototype | `figma-to-prototype`* |
| Align a prototype with a design system | `prototype-to-design`* |
| Review usability | `ux-heuristic-review`* |
| Record a demo video | `prototype-to-video`* |
| Plan a launch | `launch-plan`* |
| Write release notes | `release-notes` |
| Compare KPI actuals with targets | `measurement-report` |

\* In the separate `design`, `data` or `marketing` plugins. If one is not
installed, name it, say which plugin brings it, and continue without it.

When two skills fit, ask one question with both options and your
recommendation. When the user does not know where to start, run
`product-lifecycle` in Status mode.

## Workflows

Skills chain in six workflows. Full steps, inputs and handoffs:
`references/workflows.md`.

1. **Discovery:** `user-interviews` → `process-mapping` → `personas` → `user-journeys`
2. **Market research:** `competitive-analysis` → `feature-benchmark` → `prd`
3. **Definition:** `brd` → `prd` → `rice-prioritization` → `roadmap` → `okr` → `kpi-definition`
4. **Design and prototype:** `figma-screen-builder` → `figma-to-prototype` → `ux-heuristic-review` → `prototype-to-design` → `prototype-to-video`
5. **Jira delivery:** `jira-epic` → `jira-user-story` → `jira-story-points-review` → `jira-uat-tester` → `jira-bug` (if a test fails) → `product-docs`
6. **Launch and measure:** `launch-plan` → `release-notes` → `measurement-report` → `product-lifecycle`

A workflow can start at any step. If the user names a goal ("from this PRD
to a sprint-ready backlog"), announce the steps you plan to run and confirm
before the first one.

## Handoffs

- Pass on what the previous skill produced: file paths, IDs (`R1`, `J2`,
  Jira keys) and open questions. Never ask again for what is already known.
- When `product/product.yaml` exists, read it first: the next skill picks up
  its keys. Without it, the chain still works from the conversation.
- Every write to an external tool (Jira, Confluence, Figma, deployment)
  keeps its own approval gate, even inside a workflow.
- Stop the chain as soon as the user wants. Never run two skills ahead.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Routing a non-product request (code, email, general question) to a product skill.
- Starting the next skill without the user's agreement, or running two steps ahead.
- Forcing a workflow when the user asked for a quick draft.
- Asking again for what the previous skill already produced.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `stage`, `gates` and `artifacts` (to see which link of a workflow already exists).
- **Writes:** nothing.
- **Updates in `product.yaml`:** nothing (read-only).
- **Feeds:** every other skill.

## References

- `references/workflows.md`: the six workflows, step by step, with what each handoff carries
- `references/template.md`: structure of the routing answer
- `references/example.md`: worked example on a fictional product, showing routing and handoffs
- `references/quality-checklist.md`: criteria to check the routing against before answering
- `references/sources.md`: public references behind this skill

Use the template for the routing answer and run the quality checklist before
suggesting a skill or a workflow.
