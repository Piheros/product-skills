---
name: prototype-to-video
description: Produce a short demo video from an interactive web prototype using browser recording and video tools. Use when asked for a demo video, screen recording, walkthrough or teaser of a prototype or web app.
---

# Prototype demo video

Agree the source URL, audience, duration, key journey, output format and
whether music or branding is desired. Use only user-provided or appropriately
licensed assets. Prepare a storyboard with shot durations, titles and
interaction steps. Never record secrets or personal data.

With available tools, record reproducible browser interactions and assemble
the clips, titles and optional music in the user's project. The agent may
use Playwright and a video editor such as Remotion when installed or approved;
no recording or editing template is bundled. Verify the rendered video plays
and check its duration, legibility, audio and key moments. Report the output
path, sources, assumptions and checks not performed. Do not publish without
explicit approval.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Secrets or personal data visible in the recording.
- Music or assets without a license.
- Reporting done before checking that the rendered file plays, with the right duration, legibility and audio.
- Publishing before explicit approval.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `prototype`, `journeys`, `personas`.
- **Writes:** `product/launch/demo-<name>.mp4` and storyboard.
- **Updates in `product.yaml`:** `artifacts` (video path, duration); and adds its output under `artifacts.prototype-to-video`.
- **Feeds:** `launch-plan`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Design and prototype (step 5 of 5). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `launch-plan` (`marketing` plugin) to use the video in the launch.
- **To embed the demo in a deck:** `presentation-slides` (`product-management` plugin).

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
