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

**Build last.** Before writing a requirement, stop at the first "yes":

1. **Drop:** does nobody lose anything without it?
2. **Reuse:** does the product already do it, or almost?
3. **Configure:** does a setting, a process change or an existing tool cover it?
4. **Build:** otherwise, write the smallest version that reaches the goal.

List what was dropped, reused or configured in the non-goals, with the
reason, so the choice can be challenged. Never use this check to remove
security, privacy, accessibility or data-loss protection.

Label every statement as sourced or hypothesis. In review mode, assess
clarity, testability, evidence and gaps, and propose concrete edits rather
than rewriting silently. Write `product/definition/prd-<feature>.md` in the
user's project unless another destination is requested. Report open
questions and suggest `jira-ticket` as the next step.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Invented metrics, owners or dates. Label them as hypotheses or leave them open.
- Requirements without testable acceptance criteria.
- No non-goals: the scope then grows silently.
- In review mode, rewriting the document instead of proposing edits.

## Excuses to refuse

Reasons that sound sensible for skipping a step, and the answer to give.

| Excuse | Answer |
|---|---|
| "It's obvious, no need for evidence." | Then it takes one line to cite it. Otherwise label it as a hypothesis. |
| "We'll define the success metric after launch." | Without a baseline, the result cannot be measured. Add the metric, or an open question with an owner. |
| "Let's add it while we're at it." | Run the four questions above. If it is not needed for the goal, it goes to the non-goals. |
| "Edge cases are for the developers." | They change the scope and the estimate. List error, empty and offline states now. |

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `personas`, `pain_points`, `journeys`, `use_cases`, `metrics`, `competitors`.
- **Writes:** `product/definition/prd-<feature>.md`.
- **Updates in `product.yaml`:** `requirements` (`R` IDs, feature, priority, status); and adds its output under `artifacts.prd`.
- **Feeds:** `rice-prioritization`, `jira-ticket`, `figma-screen-builder`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Definition (step 2 of 6), then Jira delivery and Design. All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **If the need itself is in doubt:** `brd` in challenge mode.
- **Default:** `jira-ticket` to turn the requirements into an epic, then stories.
- **If several features must be ranked:** `rice-prioritization`.
- **If screens are needed:** `figma-screen-builder` (`design` plugin).

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
