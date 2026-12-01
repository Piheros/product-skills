---
name: jira-batch
description: Plan, create, update or audit multiple Jira issues using project-specific metadata and explicit confirmation.
---

# Jira batch

Read the input list and existing issues where relevant. Discover target
project issue types, hierarchy, required fields and allowed values. Prepare a
table of proposed actions, parents, fields, unresolved values and dependencies.
Keep existing data unless a change is requested. Do not assign a sprint or
estimate from a deadline without an explicit user rule.

Ask for missing required information and obtain explicit approval of the
batch before any writes. Execute parents before children; stop and report
failures, skipped items and partial changes. Verify issue links and fields.
For audit mode, compare with user-supplied rules, report evidence and propose
fixes; do not make changes without approval.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `requirements`, `backlog`.
- **Writes:** Jira issues (after approval).
- **Updates in `product.yaml`:** `backlog.epics` and `backlog.stories`; and adds its output under `artifacts.jira-batch`.
- **Feeds:** `jira-uat-tester`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
