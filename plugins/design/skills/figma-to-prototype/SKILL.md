---
name: figma-to-prototype
description: Build, synchronize or test an interactive coded prototype from user-provided Figma screens, with optional deployment. Use when asked to turn Figma frames into a clickable or coded prototype, or to update a prototype after Figma changes.
---

# Figma to prototype

Identify the target Figma page or frames, project folder and desired
behaviors. Read Figma without modifying the source. Inventory screens, links,
styles and supplied assets, and create a mapping from frames to routes with
`references/frame-mapping-template.md` (see `references/example.md`).
Generate an accessible interactive app in the user's project using its
existing stack, or a suitable React and TypeScript setup if requested. No
template is bundled. Use only authorized assets and mark mock data.

Implement navigation, relevant interactions, a frame gallery and guided
journeys when requested. Do not invent business behavior. For sync or
modification, preserve unrelated code and identify changed frames.
Test builds and representative interactions; compare screenshots with source
frames where tooling permits and report measurements, skipped frames and
differences. Do not claim pixel fidelity without visual comparison. Write results with
`references/test-report-template.md` and check
`references/quality-checklist.md` before reporting.

Deploy only on explicit approval after showing destination and cost-impacting
resources. Never request tokens in chat or commit them. A client-side
password is not access control; use hosting authentication for private data.
Report local paths, tested routes, mocks, failures and any deployment URL.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Business behavior that the frames and the user did not specify.
- Claiming pixel fidelity without a screenshot comparison.
- Tokens asked for in chat or committed; a client-side password used as access control.
- Deploying before explicit approval of the destination and cost.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `designs`, `journeys`, `requirements`.
- **Writes:** prototype code in the project, `product/design/prototype-mapping.md`.
- **Updates in `product.yaml`:** `prototype` (routes, local path, URL if deployed), `links.prototype`; and adds its output under `artifacts.figma-to-prototype`.
- **Feeds:** `ux-heuristic-review`, `prototype-to-video`, `jira-uat-tester`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Design and prototype (step 2 of 5). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `ux-heuristic-review` to review the prototype's usability.
- **To test stories against it:** `jira-uat-tester` (`product-management` plugin).

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/frame-mapping-template.md`: structure of the output
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/test-report-template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
