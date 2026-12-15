---
name: ux-heuristic-review
description: Run a heuristic UX review of screens, a prototype or a live product using Nielsen's 10 usability heuristics and basic accessibility checks. Use for UX audits, usability reviews or design critiques.
---

# UX heuristic review

Agree the scope: product or prototype URL, Figma frames or screenshots, the
target users and the key tasks to review. Use the available browser or Figma
tools to inspect the real screens; the user signs in personally and
credentials are never requested. Do not change anything.

Walk through each key task step by step and evaluate against:

1. Visibility of system status
2. Match between the system and the real world
3. User control and freedom
4. Consistency and standards
5. Error prevention
6. Recognition rather than recall
7. Flexibility and efficiency of use
8. Aesthetic and minimalist design
9. Help users recognize, diagnose and recover from errors
10. Help and documentation

Add basic accessibility checks (contrast, focus order, keyboard access,
labels, text alternatives, target size) and flag that a full WCAG audit needs
specialized testing.

For each finding record ID (`UX1`...), screen or step, heuristic, evidence
(screenshot reference or description), severity (0 cosmetic to 4
blocker), affected users and a concrete recommendation. Separate observed
problems from hypotheses that need user testing. Summarize the top issues and
quick wins. Write `ux-review.md` in the user's project (or
`product/design/ux-review.md` if a `product/` folder exists).

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Reviewing from assumptions instead of the real screens.
- Mixing observed problems with hypotheses that need user testing.
- Claiming WCAG compliance from the basic accessibility checks.
- Asking for credentials, or changing anything in the product.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `journeys`, `designs`, `prototype`, `personas`.
- **Writes:** `product/design/ux-review.md`.
- **Updates in `product.yaml`:** `ux_findings` (`UX` IDs, severity, status); and adds its output under `artifacts.ux-heuristic-review`.
- **Feeds:** `figma-screen-builder`, `jira-user-story` (to fix findings).

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Design and prototype (step 3 of 5). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `prototype-to-design` to align the prototype with the design system.
- **If major findings need new screens:** `figma-screen-builder`.
- **To turn findings into stories:** `jira-user-story` (`product-management` plugin).

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
