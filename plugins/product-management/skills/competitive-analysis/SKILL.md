---
name: competitive-analysis
description: Analyze the competitive landscape of a product or market: competitors, positioning, pricing, strengths, weaknesses and opportunities. Use for market-level competitor research; use feature-benchmark to compare one feature.
---

# Competitive analysis

This skill works at product and market level. To compare how competitors
implement one specific feature, use `feature-benchmark` instead.

Clarify the product, target segment, decision to support and competitor set:
direct competitors, indirect alternatives and the "do nothing" option. Ask
whether the user has internal material; do not upload confidential material
to external services.

Use current public primary sources (websites, pricing pages, documentation,
changelogs, public reviews, filings), with links and access dates. For each
competitor record target customers, value proposition, key capabilities,
pricing and packaging, go-to-market, notable recent moves, strengths and
weaknesses. Distinguish verified facts, observations and assumptions; mark
anything older than 12 months.

Synthesize a comparison table, a positioning map on two axes that matter to
customers, gaps and opportunities, threats, and recommendations for
positioning, differentiation and what to watch. Write
`product/discovery/competitive-analysis.md` in the user's project. Suggest
`feature-benchmark` for features worth a deeper comparison.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Relying on remembered pricing and features: they change. Use current public sources, dated, and mark anything older than 12 months.
- Forgetting indirect alternatives and the "do nothing" option.
- Mixing verified facts and assumptions in the same column.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `product`, `personas`.
- **Writes:** `product/discovery/competitive-analysis.md`.
- **Updates in `product.yaml`:** `competitors` (name, type, positioning, source date); and adds its output under `artifacts.competitive-analysis`.
- **Feeds:** `feature-benchmark`, `prd`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Market research (step 1 of 3). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `feature-benchmark` to see how competitors implement one feature.
- **If the positioning is enough:** `prd` to write the requirements.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
