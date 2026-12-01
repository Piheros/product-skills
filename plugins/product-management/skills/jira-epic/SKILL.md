---
name: jira-epic
description: Create or update Jira epics with clear outcomes, scope and acceptance criteria using the target project's rules.
---

# Jira epic

Read the supplied brief, product context and target Jira project metadata.
Identify the user problem, outcome, scope, dependencies and measurable
acceptance criteria. Discover project-specific required fields, available
issue types, labels and hierarchy; never assume a particular team's rules.
Ask for missing required values instead of inventing them.

Present the exact proposed changes, project and parent to the user. After
explicit approval, create or update using the available Jira integration.
Verify the returned issue, link and fields; report errors and partial writes.
Do not silently assign a sprint or create a parent.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `requirements`, `use_cases`, `metrics`, `roadmap`.
- **Writes:** Jira epics (after approval).
- **Updates in `product.yaml`:** `backlog.epics` (key, title, requirement IDs); and adds its output under `artifacts.jira-epic`.
- **Feeds:** `jira-user-story`, `jira-batch`.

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
