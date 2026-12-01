---
name: process-mapping
description: Map an existing business process as it is today, including actors, handoffs, data, tools and pain points.
---

# Current process mapping

Read supplied evidence and, if present, `product/product.yaml` and existing
discovery files. Map the current process without assuming an AI solution.
For each step record trigger, actor, action, tool, input, output, handoff and
pain point. Separate observations and sources from hypotheses. Identify
exceptions and unresolved questions; do not invent facts or personal data.

Write `product/discovery/processes.md`, with stable `PP` IDs and an optional
Mermaid flow. If product context exists, update only relevant `pain_points`
entries without renumbering. Report assumptions, missing evidence and next
steps. Stop and report invalid YAML or write errors.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
