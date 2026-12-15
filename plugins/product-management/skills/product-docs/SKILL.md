---
name: product-docs
description: Create or update product documentation in Confluence from product context, delivery evidence and design links. Use when asked to document a product or feature in Confluence, write a feature page or publish release documentation.
---

# Product documentation

Read supplied product context and relevant Jira and Figma evidence using
available integrations. Ask for the target Confluence site, space and parent
page; never assume an organization or project. Propose a page hierarchy and
changes before writing.

Document vision, personas, feature catalog, acceptance criteria, business
rules, data sources and ownership, architecture and links as supported by
evidence. Label hypotheses and missing sources. For release updates, include
only verified completed issues, version or period and source links. Do not
reveal restricted content in a more public destination without approval.

Show the exact page operations and get explicit confirmation. Create or
update only approved pages, preserving unrelated content. Verify page links
and report permission errors and partial results.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Assuming the Confluence site, space or parent page.
- Writing pages before showing the exact page operations and getting a yes.
- Release pages that list issues not verified as done.
- Restricted content moved to a more public space.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** every key and the files under `artifacts`.
- **Writes:** Confluence pages (after approval).
- **Updates in `product.yaml`:** `links.docs`, `docs` (page title, URL, source IDs); and adds its output under `artifacts.product-docs`.
- **Feeds:** `release-notes`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Jira delivery (step 6 of 6), then Launch and measure. All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `release-notes` to tell users what changed.
- **If the feature needs a launch:** `launch-plan` (`marketing` plugin).

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
