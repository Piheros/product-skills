---
name: competitive-analysis
description: Research competitors with current public sources, for a whole market (positioning, pricing, strengths, opportunities) or for one feature (how others build it, UX patterns, what to adopt). Use for competitor research, market landscapes, feature benchmarks, or "how do other products do this?".
---

# Competitive analysis

Two modes. Pick the one that matches the question; when both fit, ask with
your recommendation.

| Mode | Question it answers | Template | Example |
|---|---|---|---|
| **Market** | Who are we up against, and where can we win? | `references/market-template.md` | `references/market-example.md` |
| **Feature** | How do others build this feature, and what should we do? | `references/feature-template.md` | `references/feature-example.md` |

## Both modes

Clarify the product, target users, decision to support and constraints. Ask
whether the user has internal material; do not upload confidential material
to external services.

Use current public primary sources (websites, pricing pages, documentation,
changelogs, public reviews, filings), with links and access dates.
Distinguish verified facts, observations and assumptions; mark anything
older than 12 months, unverified claims and missing sources.

## Market mode

Agree the competitor set: direct competitors, indirect alternatives and the
"do nothing" option. For each competitor record target customers, value
proposition, key capabilities, pricing and packaging, go-to-market, notable
recent moves, strengths and weaknesses.

Synthesize a comparison table, a positioning map on two axes that matter to
customers, gaps and opportunities, threats, and recommendations for
positioning, differentiation and what to watch. Suggest the feature mode for
features worth a deeper comparison.

## Feature mode

Compare how relevant products implement the feature, including
accessibility, privacy, error handling and human control patterns.

Recommend keep, adapt, replace or defer, with trade-offs and evidence.
Provide a screen specification, user stories, acceptance criteria and
realistic validation scenarios.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Relying on remembered pricing and features: they change. Use current public sources, dated.
- Forgetting indirect alternatives and the "do nothing" option.
- Mixing verified facts and assumptions in the same column.
- Drifting into a full market analysis when the question is about one feature.
- Pasting confidential material into external tools.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `product`, `personas`, `journeys`, `competitors`.
- **Writes:** `product/discovery/competitive-analysis.md` (market) or `product/discovery/benchmark-<feature>.md` (feature).
- **Updates in `product.yaml`:** `competitors` (name, type, positioning, source date) in market mode, `benchmarks` (feature, recommendation, file) in feature mode; and adds its output under `artifacts.competitive-analysis`.
- **Feeds:** `prd`, `jira-ticket`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Market research (step 1 of 3 for the market, step 2 for a feature). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **After a market analysis:** `competitive-analysis` in feature mode, for one feature worth a closer look.
- **Default:** `prd` to write the requirements with the patterns to reuse or avoid.
- **If the stories already exist:** `jira-ticket` to update them with the benchmark.

## References

- `references/market-template.md`, `references/market-example.md`: structure and worked example of a market analysis
- `references/feature-template.md`, `references/feature-example.md`: structure and worked example of a feature benchmark
- `references/quality-checklist.md`: criteria per mode, to check before presenting
- `references/sources.md`: established frameworks and public references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
