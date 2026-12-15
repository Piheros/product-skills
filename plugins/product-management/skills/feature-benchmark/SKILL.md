---
name: feature-benchmark
description: Benchmark one product feature against public competitors and UX guidance, then recommend how to build it. Use when asked how other products implement a feature or for feature-level UX patterns; for market-level research use competitive-analysis.
---

# Feature benchmark

Clarify the feature, users, problem and constraints. Use current public
primary sources where available, with links and access dates. Compare
relevant products and accessibility, privacy, error handling and human
control patterns; distinguish facts, observations and assumptions.
Do not upload confidential material to external services.

Recommend keep, adapt, replace or defer, with trade-offs and evidence. Provide
a screen specification, user stories, acceptance criteria and realistic
validation scenarios. Mark unverified claims and missing sources explicitly.
Save a report in the user's project when requested.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Describing competitors' features from memory. Use current sources with links and access dates, and mark what is unverified.
- Drifting into a market-level analysis: that is `competitive-analysis`.
- Pasting confidential material into external tools.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `personas`, `journeys`, `competitors`.
- **Writes:** `product/discovery/benchmark-<feature>.md`.
- **Updates in `product.yaml`:** `benchmarks` (feature, recommendation, file); and adds its output under `artifacts.feature-benchmark`.
- **Feeds:** `prd`, `jira-user-story`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Market research (step 2 of 3). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `prd` to write the requirements with the patterns to reuse or avoid.
- **If the stories already exist:** `jira-user-story` to update them with the benchmark.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
