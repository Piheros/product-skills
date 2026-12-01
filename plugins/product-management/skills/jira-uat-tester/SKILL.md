---
name: jira-uat-tester
description: Run acceptance tests against Jira stories in a user-specified web application and report evidence.
---

# Jira acceptance testing

Read each requested issue and turn each acceptance criterion into a test with
expected results. Ask for the test URL and any needed fixtures. Use available
browser automation; the user signs in personally. Never request, type, record
or expose credentials. Avoid production-changing actions unless explicitly
approved. Protect screenshots from sensitive content.

Record pass, fail or blocked for every criterion with observed evidence. A
missing fixture, tool or inaccessible screen is blocked, not passed. Show a
summary and the proposed comment and transition before writing to Jira; get
approval. Transition only after all required criteria pass, unless the user
explicitly decides otherwise. Discover permitted transitions instead of
assuming a status name. Report failures, untested criteria and issue links.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `backlog.stories`, `prototype`.
- **Writes:** `product/launch/uat-<issue-key>.md`.
- **Updates in `product.yaml`:** `backlog.stories[].uat` (pass / fail / blocked, date); and adds its output under `artifacts.jira-uat-tester`.
- **Feeds:** `launch-plan`, `release-notes`.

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
