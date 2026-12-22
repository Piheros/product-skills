---
name: prototype
description: Build, update or test an interactive coded prototype from Figma frames, or align an existing prototype with a design system (Figma library, tokens, styles). Use to turn screens into a clickable prototype, sync it after Figma changes, restyle it or bring it in line with brand guidelines.
---

# Prototype

Two modes: **Build** (from Figma frames to a coded prototype, or an update of
one) and **Align** (bring an existing prototype in line with design
guidance). If the user supplies both frames and a design system, build with
the design system from the start instead of aligning afterwards.

## Build

Identify the target Figma page or frames, project folder and desired
behaviors. Read Figma without modifying the source. Inventory screens, links,
styles and supplied assets, and create a mapping from frames to routes with
`references/frame-mapping-template.md` (see `references/build-example.md`).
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

## Align

Inspect the source prototype and ask for the target design guidance: a Figma
library, tokens, styles or examples the user is authorized to use. Do not
assume a library, copy proprietary assets or invent tokens. If no guidance is
available, offer a neutral style and label it as such.

Inventory screens, components, tokens and behavior. Propose a mapping with
`references/alignment-template.md` (see `references/alignment-example.md`) and
identify missing components before modifying anything. With approval, adapt
the requested screens in the user's project or target Figma file; do not edit
the source library. Preserve content, information architecture and behavior
unless the user approves changes. Test build, interactions, accessibility and
responsive layouts as available. Report deviations, missing assets and
unverified checks; never claim compliance without evidence.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Business behavior that the frames and the user did not specify.
- Claiming pixel fidelity without a screenshot comparison, or design-system compliance without evidence.
- Assuming a design library, inventing tokens, or editing the source library.
- Changing content, information architecture or behavior while restyling.
- Tokens asked for in chat or committed; a client-side password used as access control.
- Deploying before explicit approval of the destination and cost.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `designs`, `journeys`, `requirements`, `prototype`, `links.designs`.
- **Writes:** prototype code in the project, `product/design/prototype-mapping.md` (build) or `product/design/design-alignment.md` (align).
- **Updates in `product.yaml`:** `prototype` (routes, local path, URL if deployed, and `prototype.alignment`: status, open gaps), `links.prototype`; and adds its output under `artifacts.prototype`.
- **Feeds:** `ux-heuristic-review`, `prototype-to-video`, `jira-uat-tester`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Design and prototype (step 2 of 5 to build, step 4 to align). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default, after a build:** `ux-heuristic-review` to review the prototype's usability.
- **After an alignment:** `prototype-to-video` to record a demo.
- **To test stories against it:** `jira-uat-tester` (`product-management` plugin).

## References

- `references/frame-mapping-template.md`, `references/test-report-template.md`: structure of the build outputs
- `references/build-example.md`: worked frame-to-route mapping on a fictional product
- `references/alignment-template.md`, `references/alignment-example.md`: structure and worked example of a design alignment
- `references/quality-checklist.md`: criteria per mode, to check before reporting
- `references/sources.md`: established frameworks and public references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
