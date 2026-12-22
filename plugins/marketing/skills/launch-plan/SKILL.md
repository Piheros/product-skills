---
name: launch-plan
description: "Build a go-to-market launch plan for a product or feature: launch tier, audience, positioning, messaging, channels, timeline, readiness checklist and success metrics. Use for launches, GTM plans or release communication plans."
---

# Launch plan

Collect what is launching, the target audience, date or window, goals and
constraints. Propose a launch tier (major, medium, minor) that sets the
level of effort, and confirm it with the user.

Produce the plan:

1. **Summary**: what, for whom, why it matters, tier and date.
2. **Audience and positioning**: segments, problem, value proposition,
   differentiation, proof points (only those supplied or verified).
3. **Messaging**: headline, key messages by audience, FAQ, objection handling.
4. **Channels and assets**: in-app, email, website, blog, social, sales and
   support enablement, documentation, press; owner and due date for each.
5. **Timeline**: pre-launch, launch day and post-launch steps.
6. **Readiness checklist**: product, documentation, support, sales, legal,
   pricing, tracking, rollback plan, go / no-go criteria.
7. **Success metrics**: adoption and business KPIs with targets and review
   dates.
8. **Risks and mitigations**.

Never invent customer quotes, figures or dates; mark them as to be provided.
Write `launch-plan.md` in the user's project (or `product/launch/` if a
`product/` folder exists). Offer `release-notes` for the announcement and
`presentation-slides` for a launch deck. Publish or send nothing without
explicit approval.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Invented customer quotes, figures or dates. Mark them as to be provided.
- Assets or channels without an owner and a due date.
- No rollback plan or go / no-go criteria in the readiness checklist.
- Publishing or sending anything before explicit approval.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `product`, `personas`, `metrics`, `roadmap`, `backlog`, `ux_findings`, `competitors`.
- **Writes:** `product/launch/launch-plan.md`.
- **Updates in `product.yaml`:** `launch` (date, tier, go / no-go criteria, status); and adds its output under `artifacts.launch-plan`.
- **Feeds:** `release-notes`, `presentation-slides`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Launch and measure (step 1 of 4). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `release-notes` (`product-management` plugin) to write the user-facing notes.
- **To present the plan:** `presentation-slides`.

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
