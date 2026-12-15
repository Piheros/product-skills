---
name: user-interviews
description: Plan user interviews, write a discussion guide and synthesize interview notes into insights. Use for discovery research, customer interviews, interview scripts or research synthesis.
---

# User interviews

## Plan

Clarify the decision the research must inform, learning goals, target
participants and constraints. Propose research questions, screener criteria,
sample size and recruiting channels. Flag ethical points: informed consent,
recording permission, incentives and data retention.

## Discussion guide

Write a guide of 30 to 60 minutes: introduction and consent, warm-up, past
behavior questions ("tell me about the last time..."), current workarounds,
pain points, priorities and wrap-up. Use open, non-leading questions about
real past events; avoid hypothetical and yes-or-no questions and pitching the
solution. Add follow-up probes and time per section. Start from
`references/discussion-guide-template.md`.

## Synthesis

Use `references/synthesis-template.md`; `references/example.md` shows the
expected level of evidence. From the notes or transcripts supplied, extract observations per participant
with short quotes, then cluster them into themes. For each insight give the
evidence count, supporting quotes, contradicting evidence and confidence.
Separate what users said, what they did and what you infer. Do not invent
quotes or participants; anonymize people as `U1`, `U2`... and remove personal
data.

Check the guide and synthesis against `references/quality-checklist.md`.
Write `product/discovery/interviews/` files (guide, notes, synthesis) in the
user's project. If `product/product.yaml` exists, suggest updates to
`pain_points` or `personas` and apply them only after confirmation. Suggest
`personas` or `process-mapping` as next steps.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Leading, hypothetical or yes-or-no questions ("Would you use...?"), or pitching the solution in the guide.
- Quotes or participants that are not in the notes. Every quote comes from the source material.
- Turning one participant's strong opinion into a theme. Give the evidence count and the contradicting evidence.
- Personal data left in notes or synthesis.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `product`, `personas`, `pain_points`.
- **Writes:** `product/discovery/interviews/` (guide, notes, synthesis).
- **Updates in `product.yaml`:** `insights` (`I` IDs); proposed `pain_points` and `personas` changes after confirmation; and adds its output under `artifacts.user-interviews`.
- **Feeds:** `personas`, `process-mapping`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Discovery (step 1 of 4). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `process-mapping` to map the current process and its pain points from the insights.
- **If the process is already known:** `personas` to group the interviewees into personas.

## References

- `references/discussion-guide-template.md`: structure of the output
- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/synthesis-template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
