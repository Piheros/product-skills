<div align="center">

<img src="assets/hero.png" alt="Product Skills for Claude: my product process in four phases, with the Claude skill used at each step" width="100%">

# Product Skills for Claude

**30 open-source Claude skills that run the product lifecycle with you: from user interviews to PRDs, Jira stories, Figma prototypes and launch plans.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-30-8ea4f5.svg)](#the-30-skills)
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
- **Chained into workflows**: an entry skill picks the right skill for your
  request, and every skill ends by suggesting the next one (for example
  story → estimate review → acceptance test → bug → docs). You approve
  each step.
- **Opinionated quality, not just prompts**: every skill ships a template, a
  quality checklist, a worked example and the frameworks it relies on
  (INVEST, Gherkin, RICE, Nielsen's heuristics, HEART, BABOK...).
- **Safe with your tools**: Jira, Confluence, Figma and deployments are only
  written to after you approve the exact change. Missing facts are flagged,
  never invented.
- **Take what you need**: install everything as a Claude Code plugin, or
  copy one folder. Works in Claude Code, claude.ai and the Claude desktop app.

## The 30 skills

**Start here:** you don't need to remember the names. With the plugin
installed, [`using-product-skills`](plugins/product-management/skills/using-product-skills)
is loaded when a session starts and routes each product request to the right
skill. Just describe what you need.

| Phase | Skill | What it does |
|---|---|---|
| **Discover** | [`product-lifecycle`](plugins/product-management/skills/product-lifecycle) | Product context, stage gates and status |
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
| **Deliver** | [`jira-epic`](plugins/product-management/skills/jira-epic) | Epics with initiative, type and phase labels |
| | [`jira-user-story`](plugins/product-management/skills/jira-user-story) | Stories with Given/When/Then criteria and exact validation tests |
| | [`jira-bug`](plugins/product-management/skills/jira-bug) | Bugs titled by symptom, with reproduction and impact |
| | [`jira-story-points-review`](plugins/product-management/skills/jira-story-points-review) | Challenge a sprint's estimates with a three-axis grid |
| | [`jira-batch`](plugins/product-management/skills/jira-batch) | Bulk create, compliance audit and priority review |
| | [`product-docs`](plugins/product-management/skills/product-docs) | Product documentation in Confluence |
| | [`figma-screen-builder`](plugins/design/skills/figma-screen-builder) | Create or audit Figma screens |
| | [`figma-to-prototype`](plugins/design/skills/figma-to-prototype) | Interactive coded prototype from Figma frames |
| | [`prototype-to-design`](plugins/design/skills/prototype-to-design) | Align a prototype with your design system |
| | [`prototype-to-video`](plugins/design/skills/prototype-to-video) | Demo video of a prototype |
| | [`jira-uat-tester`](plugins/product-management/skills/jira-uat-tester) | Acceptance tests in the browser, with evidence |
| | [`ux-heuristic-review`](plugins/design/skills/ux-heuristic-review) | Nielsen heuristics review with severity |
| **Measure** | [`launch-plan`](plugins/marketing/skills/launch-plan) | Go-to-market plan, messaging and readiness |
| | [`release-notes`](plugins/product-management/skills/release-notes) | User-facing release notes and changelogs |
| | [`kpi-definition`](plugins/data/skills/kpi-definition) | North star, KPIs and guardrails with exact formulas |
| | [`measurement-report`](plugins/product-management/skills/measurement-report) | KPI actuals vs targets and next iteration |

Skills are grouped in four plugins: `product-management` (23, plus the
`using-product-skills` entry skill), `design` (5), `data` (1) and
`marketing` (1).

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

## How the skills work together

### Workflows

Skills chain in six workflows. Every skill ends with a **Next step**
section: when you approve its output, Claude suggests the next skill in one
line, reusing what was just produced, and starts it only if you agree.

| Workflow | Chain |
|---|---|
| Discovery | `user-interviews` → `process-mapping` → `personas` → `user-journeys` |
| Market research | `competitive-analysis` → `feature-benchmark` → `prd` |
| Definition | `brd` → `prd` → `rice-prioritization` → `roadmap` → `okr` → `kpi-definition` |
| Design and prototype | `figma-screen-builder` → `figma-to-prototype` → `ux-heuristic-review` → `prototype-to-design` → `prototype-to-video` |
| Jira delivery | `jira-epic` → `jira-user-story` → `jira-story-points-review` → `jira-uat-tester` → `jira-bug` (if a test fails) → `product-docs` |
| Launch and measure | `launch-plan` → `release-notes` → `measurement-report` → `product-lifecycle` |

Ask for a goal ("from this PRD to a sprint-ready backlog") and Claude
proposes the steps before running the first one. Details and handoffs:
[workflows.md](plugins/product-management/skills/using-product-skills/references/workflows.md).

The routing part of the entry skill (its rule and routing table, about
3 KB) is loaded by a `SessionStart` hook in the `product-management` plugin;
the workflows load only when needed. The idea is borrowed from
[Superpowers](https://github.com/obra/superpowers). If you copy skills one
by one instead, copy `using-product-skills` too: its description makes
Claude load it for product requests.

### Shared product context

All 30 skills share one file in your project, `product/product.yaml`. Each
skill reads what earlier skills produced, writes its deliverable under
`product/`, and records stable IDs (`I` insights, `PP` pain points, `P`
personas, `J` journeys, `UC` use cases, `R` requirements, `K` KPIs, `UX`
findings, Jira keys) so the next skill picks them up without asking again.
A Jira story links back to its requirement, the requirement to its journey,
the journey to its persona and KPI.

<img src="assets/workflow.png" alt="The 30 skills chained through product.yaml across four phases and four plugins" width="100%">

<details>
<summary>Detailed dependency graph</summary>

```mermaid
flowchart LR
  LC([product-lifecycle<br/>stages & gates]):::pm

  subgraph D[1 · Discover]
    UI[user-interviews]:::pm --> PE[personas]:::pm
    UI --> PM[process-mapping]:::pm --> PE
    CA[competitive-analysis]:::pm --> FB[feature-benchmark]:::pm
    PE --> UJ[user-journeys]:::pm
  end

  subgraph F[2 · Define]
    BRD[brd]:::pm --> PRD[prd]:::pm --> RICE[rice-prioritization]:::pm --> RM[roadmap]:::pm --> OKR[okr]:::pm
    KPI[kpi-definition]:::data
    RM --> DECK[scoping-deck / presentation-slides]:::pm
  end

  subgraph V[3 · Deliver]
    EP[jira-epic / jira-batch]:::pm --> US[jira-user-story]:::pm
    FS[figma-screen-builder]:::des --> FP[figma-to-prototype]:::des --> PD[prototype-to-design]:::des
    FP --> UX[ux-heuristic-review]:::des
    US --> SP[jira-story-points-review]:::pm
    US --> UAT[jira-uat-tester]:::pm
    UAT --> BUG[jira-bug]:::pm
    FP --> UAT
    DOC[product-docs]:::pm
  end

  subgraph M[4 · Launch & measure]
    LP[launch-plan]:::mkt --> RN[release-notes]:::pm --> MR[measurement-report]:::pm
    VID[prototype-to-video]:::des --> LP
  end

  LC --> UI
  UJ --> BRD
  UJ --> KPI
  FB --> PRD
  KPI --> PRD
  OKR --> KPI
  PRD --> EP
  PRD --> FS
  FP --> VID
  UAT --> LP
  UX --> US
  MR -. next cycle .-> LC

  classDef pm fill:#e8edff,stroke:#3b5bdb,color:#1b1b1f
  classDef des fill:#fff0e6,stroke:#d9480f,color:#1b1b1f
  classDef data fill:#e6fcf5,stroke:#0ca678,color:#1b1b1f
  classDef mkt fill:#fff9db,stroke:#f08c00,color:#1b1b1f
```

</details>

**Colors = plugins:** blue `product-management`, orange `design`, green
`data`, yellow `marketing`. **The full chain needs all four plugins**
(`kpi-definition` is in `data`, `launch-plan` in `marketing`, Figma and
prototype skills in `design`). With fewer plugins installed, the chain skips
the missing links and the skills tell you which one would come next.

Every skill also works on its own: without `product.yaml` it runs standalone
and offers to create the file at the end. Missing information is flagged for
confirmation, never invented.

## Requirements

Skills are instructions, not applications: what they can do depends on the
tools available to Claude. **14 of the 30 skills need nothing beyond Claude**, and 2 more only need web search.
The others need the connectors below.

| Needs | Skills |
|---|---|
| Nothing (works in any Claude) | `product-lifecycle`, `user-interviews`, `personas`, `user-journeys`, `process-mapping`, `brd`, `prd`, `rice-prioritization`, `roadmap`, `okr`, `kpi-definition`, `launch-plan`, `measurement-report`, `release-notes`¹ |
| Web search | `competitive-analysis`, `feature-benchmark` |
| Python 3.10+ and `python-pptx` | `scoping-deck`, `presentation-slides` |
| Atlassian connector (Jira) | `jira-epic`, `jira-user-story`, `jira-bug`, `jira-story-points-review`, `jira-batch` |
| Atlassian connector (Confluence) | `product-docs` |
| Atlassian connector + browser automation | `jira-uat-tester` |
| Figma connector | `figma-screen-builder` |
| Figma connector + Node.js (+ hosting account to deploy) | `figma-to-prototype` |
| Figma connector or code access | `prototype-to-design` |
| Browser automation (e.g. Playwright) + video tool (e.g. Remotion) | `prototype-to-video` |
| Screenshots, Figma connector or browser automation | `ux-heuristic-review` |

¹ `release-notes` can also read completed issues from Jira or merged pull
requests from GitHub when those connectors are available.

- Install slide dependencies with `pip install -r scripts/requirements.txt`
  from the skill folder.
- No design library, font, logo or template is bundled. Bring your own assets
  and make sure you have the rights to use them.
- The Jira skills ask once for your team's conventions (product codes,
  labels, estimation scale), proposing the defaults of
  `references/jira-conventions.md`, and save them in `jira-team.json`: in the
  plugin's data folder, or in `product/` in your project to share it with the
  team. See `references/team-config.md` in any Jira skill.
- Any write to an external tool (Jira, Confluence, Figma, deployment) asks for
  explicit confirmation first. Never paste credentials into a chat.

## Repository layout

```text
.claude-plugin/marketplace.json     # lists every plugin in this repo
plugins/
  product-management/               # one plugin per function
    .claude-plugin/plugin.json
    hooks/                          # SessionStart hook loading the entry skill's routing
    skills/<skill-name>/SKILL.md    # each skill is self-contained
      references/                   # template, checklist, example, sources
  design/
  data/
  marketing/
tests/                              # tests for bundled scripts and the skill chain
```

More functions (engineering, sales, support...) can be added as new folders
under `plugins/`. See [CONTRIBUTING.md](CONTRIBUTING.md).


## Changelog

See [CHANGELOG.md](CHANGELOG.md). Questions and ideas: [Discussions](https://github.com/Piheros/product-skills/discussions).

## Contributing

Ideas, fixes and new skills are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).
If these skills save you time, a star helps other product people find them.

## License

[MIT](LICENSE)
