# Product Lifecycle Skills

23 skills that run the product lifecycle with you, from the first user
interview to the launch report. Describe what you need in plain words: Claude
picks the right skill, applies its template and quality checklist, and
suggests the next step. You approve each one.

## What it covers

- **Discover:** `product-lifecycle`, `user-interviews`, `process-mapping`,
  `personas`, `user-journeys`, `competitive-analysis`
- **Define:** `brd`, `prd`, `rice-prioritization`, `roadmap`, `okr`, `kpi`,
  `presentation-slides`
- **Deliver:** `jira-ticket`, `jira-review`, `jira-uat-tester`,
  `figma-screen-builder`, `prototype`, `ux-heuristic-review`, `product-docs`
- **Launch:** `launch-plan`, `release-notes`, `prototype-to-video`

An entry skill, `using-product-skills`, routes each request to the right one.

## Add it

In claude.ai or the desktop app, add it from **Customize > Plugins**. The
[documentation](https://github.com/Piheros/product-skills) covers the other
ways to add it.

## Try it

- "Challenge this idea before we invest in it: a chatbot for technicians."
- "Write the PRD for offline visit reports."
- "Turn this PRD into Jira stories with acceptance criteria."
- "Prioritize these ten features with RICE."

## What it needs

Most skills need nothing beyond Claude. The others use tools you already have:

- Jira and Confluence skills: an Atlassian connector
- Figma skills: a Figma connector; `prototype` also builds and runs a
  web app in your project
- `presentation-slides`: a way to create PPTX files, built into claude.ai and
  Cowork; elsewhere, a slides skill
- `jira-uat-tester` and `prototype-to-video`: browser automation

## What it runs and accesses

- The plugin contains only text: skills, templates and examples. It has no
  server and runs nothing by itself.
- **In your project**, skills read and write deliverables in a `product/`
  folder, including `product/product.yaml`, the context they share. The Jira
  skills save your team's conventions in `jira-team.json`.
- **With your connectors**, Claude reads Jira, Confluence or Figma, and writes
  there only after you approve the exact change.
- **On the web**, `competitive-analysis` looks up public sources, and the
  browser skills open the site you choose. `prototype` deploys only if you
  approve the destination.
- No analytics and no tracking. The plugin sends nothing to its author.

## Privacy

The author receives none of your data. Read the
[Privacy policy](https://github.com/Piheros/product-skills/blob/main/PRIVACY.md).

## Links

Full documentation, worked examples and changelog:
[github.com/Piheros/product-skills](https://github.com/Piheros/product-skills).
MIT license.
