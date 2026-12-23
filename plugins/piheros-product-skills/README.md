# Piheros Product Skills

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

## Install

In Claude Code:

```text
/plugin install piheros-product-skills --marketplace Piheros/product-skills
```

In claude.ai or the desktop app, add it from **Customize > Plugins**.

## Try it

- "Challenge this idea before we invest in it: a chatbot for technicians."
- "Write the PRD for offline visit reports."
- "Turn this PRD into Jira stories with acceptance criteria."
- "Prioritize these ten features with RICE."

## What it needs

Most skills need nothing beyond Claude. The others use tools you already have:

- Jira and Confluence skills: an Atlassian connector
- Figma skills: a Figma connector; `prototype` also uses Node.js
- `presentation-slides`: Python 3.10+ with `python-pptx`
- `jira-uat-tester` and `prototype-to-video`: browser automation

## What it runs and accesses

- **At session start** (Claude Code and Cowork), a hook prints one text file
  bundled with the plugin, `hooks/session-start.json`, so Claude knows which
  skill fits which request. It runs no script and uses no network.
- **In your project**, skills read and write deliverables in a `product/`
  folder, including `product/product.yaml`, the context they share. The Jira
  skills save your team's conventions in `jira-team.json`.
- **With `presentation-slides`**, Claude runs the bundled Python script
  `build_deck.py` to create the PPTX file locally.
- **With your connectors**, Claude reads Jira, Confluence or Figma, and writes
  there only after you approve the exact change.
- The plugin has no server, no analytics and no tracking. It sends nothing to
  its author.

## Links

Full documentation, worked examples and changelog:
[github.com/Piheros/product-skills](https://github.com/Piheros/product-skills).
MIT license.
