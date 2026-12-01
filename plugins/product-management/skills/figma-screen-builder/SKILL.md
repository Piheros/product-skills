---
name: figma-screen-builder
description: Create, edit or audit Figma screens using user-provided design guidance or a neutral visual style.
---

# Figma screen builder

Ask for the target Figma file, screen specification and whether a design
library is supplied. Inspect the target, available components and relevant
variables through the available Figma integration. Treat any supplied
library as read-only; never edit a library or unrelated frames. Confirm the
target and plan before writing.

If a library is provided, resolve components, variants and tokens from that
library and document gaps. If none is provided, use a consistent neutral
style and local components, without asserting design-system compliance.
Preserve accessibility, meaningful names, responsive behavior, component
states and user-provided content. Mark missing content rather than inventing.

Create or update only approved frames. For audit, compare against explicit
criteria and report evidence, unknowns and deviations without making changes.
Inspect rendered screens, report links and limitations; do not claim visual
fidelity or compliance if not verified.

## References

- `references/quality-checklist.md`: check the output against it before presenting
- `references/template.md`: structure to follow

Use the template for the output and run the quality checklist before
presenting results; list any unchecked item as an open point.
