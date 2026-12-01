# Product Skills

Open-source [Claude skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
for product teams: discovery, definition, design, delivery, launch and
measurement, organized by function (product management, design, data,
marketing).

Each skill is a self-contained folder with a `SKILL.md`. Install the whole
pack as a Claude Code plugin, or copy only the skills you need.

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

## Skills

Four plugins, one per function. Install only the ones you need.

### `product-management`

| Skill | What it does |
|---|---|
| `product-lifecycle` | Product context, lifecycle stages, gates and next steps (start here) |
| `user-interviews` | Plan interviews, write a discussion guide, synthesize insights |
| `process-mapping` | Map current processes and pain points |
| `personas` | Evidence-based personas |
| `competitive-analysis` | Market-level competitor landscape and positioning |
| `feature-benchmark` | Compare how competitors implement one feature |
| `brd` | Business requirements document for a use case (incl. AI): processes, data, POC criteria, sign-off |
| `prd` | Write or review a product requirements document |
| `rice-prioritization` | Score and rank a backlog with RICE |
| `roadmap` | Outcome-based Now / Next / Later roadmap |
| `okr` | Draft, review or score OKRs |
| `user-journeys` | Target journeys, AI moments and success events |
| `scoping-deck` | Product scoping presentation (PPTX) |
| `presentation-slides` | General presentation creation and restyling (PPTX) |
| `product-docs` | Product documentation in Confluence |
| `jira-epic` | Jira epics |
| `jira-user-story` | Jira user stories with acceptance criteria and test scenarios |
| `jira-batch` | Plan, create, update or audit many Jira issues at once |
| `jira-uat-tester` | User acceptance testing of Jira stories in a browser |
| `figma-screen-builder` | Create, edit or audit Figma screens |
| `figma-to-prototype` | Build and test an interactive prototype from Figma |
| `prototype-to-design` | Align a prototype with your design system |
| `prototype-to-video` | Produce a short demo video of a prototype |
| `release-notes` | Release notes and changelogs for users or internal teams |
| `measurement-report` | KPI results vs targets and next iteration |

### `design`

| Skill | What it does |
|---|---|
| `ux-heuristic-review` | Heuristic UX review (Nielsen's 10 heuristics + basic accessibility) |

### `data`

| Skill | What it does |
|---|---|
| `kpi-definition` | North star, KPIs and guardrails with precise metric specs |

### `marketing`

| Skill | What it does |
|---|---|
| `launch-plan` | Go-to-market launch plan, messaging, channels and readiness |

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

## License

[MIT](LICENSE)
