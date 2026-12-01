<div align="center">

<img src="assets/banner.png" alt="Product Skills for Claude: 28 skills from discovery to launch" width="100%">

# Product Skills for Claude

**28 open-source Claude skills that run the product lifecycle with you: from user interviews to PRDs, Jira stories, Figma prototypes and launch plans.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-28-8ea4f5.svg)](#the-28-skills)
[![Latest release](https://img.shields.io/github/v/release/Piheros/product-skills)](https://github.com/Piheros/product-skills/releases/latest)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d97757.svg)](#install)
[![Tests](https://github.com/Piheros/product-skills/actions/workflows/tests.yml/badge.svg)](https://github.com/Piheros/product-skills/actions/workflows/tests.yml)

```text
/plugin marketplace add Piheros/product-skills
```

</div>

## Why this repo

- **Covers the whole lifecycle**, not one task: discovery, definition,
  delivery and measurement, with a shared `product/product.yaml` so each
  skill builds on the previous one.
- **Opinionated quality, not just prompts**: every skill ships a template, a
  quality checklist, a worked example and the frameworks it relies on
  (INVEST, Gherkin, RICE, Nielsen's heuristics, HEART, BABOK...).
- **Safe with your tools**: Jira, Confluence, Figma and deployments are only
  written to after you approve the exact change. Missing facts are flagged,
  never invented.
- **Take what you need**: install everything as a Claude Code plugin, or
  copy one folder. Works in Claude Code, claude.ai and the Claude desktop app.

## The 28 skills

| Phase | Skill | What it does |
|---|---|---|
| **Discover** | [`product-lifecycle`](plugins/product-management/skills/product-lifecycle) | Product context, stage gates and next step (start here) |
| | [`user-interviews`](plugins/product-management/skills/user-interviews) | Interview guide and evidence-based synthesis |
| | [`personas`](plugins/product-management/skills/personas) | Personas grouped by mission, facts vs hypotheses |
| | [`user-journeys`](plugins/product-management/skills/user-journeys) | Target journeys, AI moments, human checks, success events |
| | [`process-mapping`](plugins/product-management/skills/process-mapping) | As-is process and pain points |
| | [`competitive-analysis`](plugins/product-management/skills/competitive-analysis) | Market landscape and positioning |
| | [`feature-benchmark`](plugins/product-management/skills/feature-benchmark) | How competitors implement one feature |
| **Define** | [`brd`](plugins/product-management/skills/brd) | Business requirements for a use case (incl. AI) |
| | [`prd`](plugins/product-management/skills/prd) | Product requirements document |
| | [`rice-prioritization`](plugins/product-management/skills/rice-prioritization) | RICE scoring with sources and sensitivity |
| | [`roadmap`](plugins/product-management/skills/roadmap) | Outcome-based Now / Next / Later roadmap |
| | [`okr`](plugins/product-management/skills/okr) | Draft, review or score OKRs |
| | [`scoping-deck`](plugins/product-management/skills/scoping-deck) | Scoping presentation (PPTX) |
| | [`presentation-slides`](plugins/product-management/skills/presentation-slides) | Any presentation (PPTX) |
| **Deliver** | [`jira-epic`](plugins/product-management/skills/jira-epic) | Outcome-oriented epics |
| | [`jira-user-story`](plugins/product-management/skills/jira-user-story) | INVEST stories with Gherkin criteria and test data |
| | [`jira-batch`](plugins/product-management/skills/jira-batch) | Create, update or audit many issues after one approval |
| | [`product-docs`](plugins/product-management/skills/product-docs) | Product documentation in Confluence |
| | [`figma-screen-builder`](plugins/product-management/skills/figma-screen-builder) | Create or audit Figma screens |
| | [`figma-to-prototype`](plugins/product-management/skills/figma-to-prototype) | Interactive coded prototype from Figma frames |
| | [`prototype-to-design`](plugins/product-management/skills/prototype-to-design) | Align a prototype with your design system |
| | [`prototype-to-video`](plugins/product-management/skills/prototype-to-video) | Demo video of a prototype |
| | [`jira-uat-tester`](plugins/product-management/skills/jira-uat-tester) | Acceptance tests in the browser, with evidence |
| | [`ux-heuristic-review`](plugins/design/skills/ux-heuristic-review) | Nielsen heuristics review with severity |
| **Measure** | [`launch-plan`](plugins/marketing/skills/launch-plan) | Go-to-market plan, messaging and readiness |
| | [`release-notes`](plugins/product-management/skills/release-notes) | User-facing release notes and changelogs |
| | [`kpi-definition`](plugins/data/skills/kpi-definition) | North star, KPIs and guardrails with exact formulas |
| | [`measurement-report`](plugins/product-management/skills/measurement-report) | KPI actuals vs targets and next iteration |

Skills are grouped in four plugins: `product-management` (24), `design`,
`data` and `marketing`.

## See it in action

**You type:**

> Write the user story for saving a visit report offline. Technicians often
> have no network in basements. Parent epic: Offline mode.

**`jira-user-story` returns** (abridged), then waits for your OK before
creating anything in Jira:

```gherkin
As a field technician,
I want to complete and save my visit report when I have no network,
so that I don't lose my notes or re-type them at the end of the day.

Scenario: Save a report offline
  Given I am on a visit with no network
  When I fill the mandatory fields and tap "Save"
  Then the report is stored on my device
  And it appears in "My reports" with the status "Waiting to sync"

Scenario: Mandatory fields missing
  Given I am offline and the "Work done" field is empty
  When I tap "Save"
  Then the report is not saved
  And the "Work done" field shows "Required"
```

Plus validation scenarios with test data, out-of-scope items, analytics
events, and an INVEST check. Open questions (story points, sprint) are asked,
not guessed. Full output: [worked example](plugins/product-management/skills/jira-user-story/references/example.md).

## Install

### Option 1: Claude Code plugin (recommended)

```text
/plugin marketplace add Piheros/product-skills
/plugin install product-management@product-skills
/plugin install design@product-skills
/plugin install data@product-skills
/plugin install marketing@product-skills
```

Update later with `/plugin marketplace update product-skills`.

### Option 2: copy a single skill

Every skill folder works on its own. Copy it into one of these places:

| Where | Path |
|---|---|
| Claude Code, all your projects | `~/.claude/skills/<skill-name>/` |
| Claude Code, one project (shared with the repo) | `.claude/skills/<skill-name>/` |

Example with [degit](https://github.com/Rich-Harris/degit), no clone needed:

```sh
npx degit Piheros/product-skills/plugins/product-management/skills/jira-epic ~/.claude/skills/jira-epic
```

### Option 3: claude.ai or the Claude desktop app

Download a skill's zip from the [latest release](https://github.com/Piheros/product-skills/releases/latest)
(or zip the skill folder yourself), then upload it in the Skills section of
your Claude settings.

## Templates and quality criteria

Every skill ships a `references/` folder with the standards it applies:

- **Template**: the structure of the output (PRD, user story, interview
  guide, roadmap, metric spec, launch plan...).
- **Quality checklist**: the criteria the output is checked against before
  it is presented (for example INVEST for user stories, sourcing rules for
  competitive analysis, severity scale for UX reviews).
- **Worked example**, built on one fictional product ("Fieldnote", a
  field-technician app) so you can follow the same case from discovery to
  launch.
- **Sources**: the established frameworks and public references behind the
  method (INVEST, Gherkin, RICE, Nielsen's heuristics, HEART, Keep a
  Changelog, The Mom Test...).

Fork the repo and edit these files to apply your own team's standards.

## How the lifecycle skills fit together

Start with `product-lifecycle`. It creates `product/product.yaml` in your project
and tracks stages (discovery, definition, design, development, launch,
iteration), gates and stable IDs (`P1` personas, `PP1` pain points, `J1`
journeys, `K1` KPIs). The other skills read and update only the fields that
concern them. Every skill also works on its own. Missing information is
flagged for confirmation, never invented.

## Requirements

- Skills are instructions, not applications. What they can do depends on the
  tools and permissions available to Claude.
- Jira and Confluence skills need an Atlassian connector or MCP server. Figma
  skills need the Figma connector or MCP server. UAT and video skills need
  browser automation (for example Playwright). Deployment needs your own
  hosting account.
- Slide skills need Python 3.10+ and `python-pptx`
  (`pip install -r scripts/requirements.txt` from the skill folder).
- No design library, font, logo or template is bundled. Bring your own assets
  and make sure you have the rights to use them.
- Any write to an external tool (Jira, Confluence, Figma, deployment) asks for
  explicit confirmation first. Never paste credentials into a chat.

## Repository layout

```text
.claude-plugin/marketplace.json     # lists every plugin in this repo
plugins/
  product-management/               # one plugin per function
    .claude-plugin/plugin.json
    skills/<skill-name>/SKILL.md    # each skill is self-contained
  design/
  data/
  marketing/
tests/                              # tests for bundled scripts
```

More functions (engineering, sales, support...) can be added as new folders
under `plugins/`. See [CONTRIBUTING.md](CONTRIBUTING.md).


## Contributing

Ideas, fixes and new skills are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).
If these skills save you time, a star helps other product people find them.

## License

[MIT](LICENSE)
