---
name: rice-prioritization
description: Score and rank a backlog or list of initiatives with RICE (Reach, Impact, Confidence, Effort) and explain the trade-offs. Use for prioritization, backlog ranking or deciding what to build next.
---

# RICE prioritization

Collect the candidate items and, for each, the evidence available. Agree the
scoring rules with the user before scoring:

- **Reach**: people or events affected per period (state the period and unit).
- **Impact**: 3 massive, 2 high, 1 medium, 0.5 low, 0.25 minimal, against one
  named goal.
- **Confidence**: 100% high, 80% medium, 50% low, based on evidence quality.
- **Effort**: person-months (or the team's unit) across all disciplines.

Score = Reach x Impact x Confidence / Effort.

Use `references/template.md` for the output, `references/example.md` for
the expected sourcing of each input, and `references/quality-checklist.md`
before presenting. Present a table with each input, its source or assumption, the score and the
rank. Never invent reach or effort figures: ask, or use a clearly labeled
estimate with low confidence. Highlight items whose rank changes under
plausible alternative estimates, dependencies, strategic bets and must-dos
(legal, security) that RICE does not capture. Recommend a ranked list with
the reasoning and what would change it.

Save `product/definition/prioritization.md` (or a CSV if requested) in the
user's project. Suggest `roadmap` as the next step.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Scoring before the rules are agreed: Reach period and unit, the goal Impact is measured against, the Effort unit.
- Invented reach or effort figures. Ask, or use a labeled estimate with low confidence.
- Presenting the score as the decision. Must-dos, dependencies and strategic bets sit outside RICE.

## Excuses to refuse

Reasons that sound sensible for skipping a step, and the answer to give.

| Excuse | Answer |
|---|---|
| "Nobody knows the reach, so I'll put 1,000." | Ask, or show a range with 50% confidence and how the rank changes across it. |
| "This one is strategic, give it impact 3." | Impact is measured against the agreed goal. Show strategic bets apart, without touching the score. |
| "The ranking looks wrong, let's adjust the scores." | Change an input only with new evidence. Otherwise keep the score and explain the exception. |

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `requirements`, `use_cases`, `personas` (for reach), `metrics`.
- **Writes:** `product/definition/prioritization.md`.
- **Updates in `product.yaml`:** `priorities` (item ID, RICE inputs, score, rank); and adds its output under `artifacts.rice-prioritization`.
- **Feeds:** `roadmap`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Definition (step 3 of 6). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `roadmap` to place the ranked features in Now / Next / Later.
- **If the top item is ready to deliver:** `jira-ticket`.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
