---
name: prototype
description: Create, update or check an interactive prototype in code from Figma frames, or restyle an existing prototype to match a design system or brand guidelines. Use when asked for a clickable prototype of Figma screens, to update it after the designs change, or to align it with a brand.
---

# Prototype

Two modes: **Create** (Figma frames become an interactive web app, or an
earlier version is updated) and **Align** (an existing prototype is restyled to
match design guidance). When the user gives both frames and design guidance,
follow the guidance from the first screen.

## Create

Ask for the Figma frames, the project folder and the expected behavior. Treat
the Figma file as read-only. List the screens, links, styles and images, then
map each frame to a page of the prototype with
`references/frame-mapping-template.md` (see `references/create-example.md`).

Write accessible pages in the user's project, with the technology it already uses or
the one the user prefers. This skill includes no starter project. Use only
images and fonts the user has the rights to, and label sample data as sample.

Cover navigation, the main interactions and, if requested, an index of all
screens and a guided visit. Ask about business rules that the frames do not
show. When updating, change only what the new frames affect.

Open each page, try the interactions and compare it with its frame. Write the
results in `references/test-report-template.md`: what was checked, what
differs, which frames were left out. Go through
`references/quality-checklist.md` before presenting the prototype.

The prototype stays in the user's project. It goes online only after the user
approves the place, who can see it and what it costs. Access keys never belong
in the conversation or in the pages. Private content needs a real sign-in, not
a password checked by the page itself.

## Align

Ask which design guidance applies: a Figma design system, a style guide or
examples the user has the rights to. Without guidance, suggest a neutral style
and call it neutral.

Map each part of the prototype to its counterpart in the guidance with
`references/alignment-template.md` (see `references/alignment-example.md`),
and list what has no counterpart. After approval, restyle the agreed screens
in the project or in the target Figma file. The design system itself is
read-only. Content, structure and behavior stay the same unless the user
agrees to a change.

Check interactions, accessibility and small screens, then list the remaining
gaps and whatever could not be checked.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Business rules made up to fill a gap in the frames.
- "Identical to the design" or "compliant" stated without a side-by-side check.
- Design system parts or values made up, or the design system itself edited.
- Content, structure or behavior changed while restyling.
- Access keys requested in the conversation, or a page password treated as real protection.
- Prototype put online before the user approved the place and the cost.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `designs`, `journeys`, `requirements`, `prototype`, `links.designs`.
- **Writes:** the prototype in the project, `product/design/prototype-mapping.md` (create) or `product/design/design-alignment.md` (align).
- **Updates in `product.yaml`:** `prototype` (pages, location, online address if any, and `prototype.alignment`: status, open gaps), `links.prototype`; and adds its output under `artifacts.prototype`.
- **Feeds:** `ux-heuristic-review`, `prototype-to-video`, `jira-uat-tester`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Design and prototype (step 2 of 5 to create, step 4 to align). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not available, name it, then stop.

- **Default, after creating:** `ux-heuristic-review` to review usability.
- **After an alignment:** `prototype-to-video` to record a demo.
- **To test stories against it:** `jira-uat-tester`.

## References

- `references/frame-mapping-template.md`, `references/test-report-template.md`: structure of the outputs of the Create mode
- `references/create-example.md`: worked frame mapping on a fictional product
- `references/alignment-template.md`, `references/alignment-example.md`: structure and worked example of a design alignment
- `references/quality-checklist.md`: criteria per mode
- `references/sources.md`: established frameworks and public references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
