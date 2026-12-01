---
name: prd
description: Write or review a product requirements document (PRD) from a brief, discovery evidence and product context. Use when asked for a PRD, spec, product brief or requirements.
---

# Product requirements document

Read the brief and any existing product context (`product/product.yaml`,
personas, journeys, KPIs, research). Ask for the audience, decision the PRD
supports and expected depth. Do not invent facts, figures, owners or dates.

Use `references/template.md` as the structure, `references/example.md` as
the expected level of detail, and check the result against
`references/quality-checklist.md` before presenting it. The sections are:

1. **Summary**: problem, proposed solution, why now, in five lines.
2. **Problem and evidence**: who is affected, current workaround, sourced data.
3. **Goals and non-goals**: measurable outcomes linked to KPIs; what is out.
4. **Users and use cases**: personas and prioritized scenarios.
5. **Requirements**: numbered functional requirements (`R1`, `R2`...) with
   priority (must, should, could) and acceptance criteria; non-functional
   needs (performance, accessibility, privacy, security, localization).
6. **User experience**: key flows, states, edge cases, links to designs.
7. **Success metrics**: north star, KPIs with baseline, target and source.
8. **Risks, dependencies and open questions**, each with an owner if known.
9. **Release plan**: phases, rollout, launch criteria.

Label every statement as sourced or hypothesis. In review mode, assess
clarity, testability, evidence and gaps, and propose concrete edits rather
than rewriting silently. Write `product/definition/prd-<feature>.md` in the
user's project unless another destination is requested. Report open
questions and suggest `jira-epic` or `jira-user-story` as the next step.
