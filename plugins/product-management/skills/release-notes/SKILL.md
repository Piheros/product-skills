---
name: release-notes
description: Write release notes or a changelog for users, customers or internal teams from completed issues, merged pull requests or a list of changes. Use for release notes, changelogs or "what's new" posts.
---

# Release notes

Ask for the release (version or period), audience (end users, admins,
developers, internal) and channel (in-app, email, changelog page, Slack).
Gather completed changes from the source the user names: Jira issues, merged
pull requests, commits or a pasted list. Include only changes that are
actually shipped; ask when the status is unclear.

Group changes into **New**, **Improved**, **Fixed** and, when relevant,
**Breaking changes / action required** and **Deprecated**. Write each item
from the user's point of view: what they can do now and why it matters, in
one or two short sentences. Remove internal jargon, ticket noise, people's
names and confidential details. Link to documentation where it exists.

Produce a headline, a short summary of the most important changes, the
grouped list and, if requested, a short version for social or in-app use.
Never claim performance figures or impacts that are not supplied. Save the
draft in the user's project and show it before any publishing; publish only
after explicit approval.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Changes that are not actually shipped.
- Ticket wording and internal names instead of what the user can now do.
- Performance figures or impacts that were not supplied.
- Publishing before explicit approval.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `backlog.stories` (done), `requirements`, `launch`.
- **Writes:** `product/launch/release-notes-<version>.md`.
- **Updates in `product.yaml`:** `releases` (version, date, story keys, file); and adds its output under `artifacts.release-notes`.
- **Feeds:** `measurement-report`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Launch and measure (step 2 of 4). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default, once data is available:** `measurement-report` to compare KPIs with targets.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
