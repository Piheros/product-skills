---
name: jira-user-story
description: Create or update Jira user stories with acceptance criteria and concrete validation tests.
---

# Jira user story

Read the brief, relevant journeys and target project metadata. Write a story
with role, need and outcome, followed by observable acceptance criteria,
edge cases and executable validation scenarios with expected results.
Include concrete prompts for AI behavior when applicable. Follow
`references/template.md`, match the detail of `references/example.md` and
check the story against `references/quality-checklist.md` (INVEST and
testability) before proposing it.

Discover issue types, required fields and allowed values in the target
project; ask about unresolved parent, assignee, points, sprint, labels or
priority when required. Never fabricate data or enforce team-specific labels.
Show the full proposal and obtain explicit approval before writing. Verify the
resulting issue and report its URL, fields, missing information and errors.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `requirements`, `journeys`, `personas`, `backlog.epics`.
- **Writes:** Jira stories (after approval).
- **Updates in `product.yaml`:** `backlog.stories` (key, epic, requirement IDs, status); and adds its output under `artifacts.jira-user-story`.
- **Feeds:** `figma-screen-builder`, `jira-uat-tester`.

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
