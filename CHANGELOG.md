# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow
[Semantic Versioning](https://semver.org/).

## [0.9.9] - 2026-12-23

### Changed
- Rewrote the `prototype` skill in plainer words. Its Build mode is now called
  Create. The approval, access and accessibility rules stay the same.

## [0.9.8] - 2026-12-23

### Changed
- `prototype` describes the technology choice and going online in plain words,
  because the plugin directory read the previous text as an install step. The
  skill works the same way.

## [0.9.7] - 2026-12-23

### Changed
- Removed install steps, tool names, variables and web addresses from the
  plugin text, as the plugin directory requires. Installation steps stay in
  the repository README.
- The Jira skills now save the team setup only in `product/jira-team.json`, in
  your project. If your setup was in the plugin data folder, copy the file
  there or answer the setup question again.

## [0.9.6] - 2026-12-23

### Changed
- New plugin icon: four arcs, one per phase of the product lifecycle.

## [0.9.5] - 2026-12-23

### Added
- A [privacy policy](PRIVACY.md), linked from the plugin and its README. The
  README also lists web research, browser use and prototype deployment.

## [0.9.4] - 2026-12-23

### Changed
- The author is now shown as Pierre Pavlovic, with the same GitHub link.

## [0.9.3] - 2026-12-23

### Changed
- The plugin is now displayed as "Product Lifecycle Skills". Its technical name,
  `piheros-product-skills`, and the install command stay the same.

## [0.9.2] - 2026-12-23

### Changed
- Reworded result labels and ID ranges in a few files that the plugin
  directory's checks misread as shell commands. No change in behavior.

## [0.9.1] - 2026-12-23

The plugin now contains only text files, as Anthropic's plugin directory
requires for community plugins.

### Removed
- The `SessionStart` hook. Claude still finds the right skill from the skill
  descriptions, and `using-product-skills` still routes product requests.
- The Python slide generator and its JSON format. `presentation-slides` now
  agrees on an outline with you, then builds the PPTX with the tools available
  in your session.

## [0.9.0] - 2026-12-23

One plugin instead of four. **Same 23 skills, same skill names.**

### Changed (breaking: plugin name)
- `product-management`, `design`, `data` and `marketing` are now one plugin,
  `piheros-product-skills`. The marketplace declares the rename, so recent versions
  of Claude Code can move an existing install. If yours does not, run
  `/plugin install piheros-product-skills@product-skills`.
- Commands take the new prefix, for example `/piheros-product-skills:prd`.
- The Jira team setup saved in the plugin's data folder may be asked again
  once. A `product/jira-team.json` in your project keeps working.
- The `SessionStart` hook prints a ready-made file instead of running a
  script. The context it adds is the same.

### Added
- Plugin icon and a README that lists what the plugin runs and accesses.

## [0.8.0] - 2026-12-22

Fewer skills to choose from: skills that shared rules, sources or tools are
now one skill with modes. **30 skills become 23, with no feature removed.**

### Changed (breaking: skill names)

| Former skill | Now |
|---|---|
| `jira-epic`, `jira-user-story`, `jira-bug` | `jira-ticket` |
| `jira-batch` (create, update, convert) | `jira-ticket` |
| `jira-batch` (compliance audit, priority review) | `jira-review` |
| `jira-story-points-review` | `jira-review` |
| `scoping-deck` | `presentation-slides` |
| `feature-benchmark` | `competitive-analysis` (feature mode) |
| `figma-to-prototype` | `prototype` (build mode) |
| `prototype-to-design` | `prototype` (align mode) |
| `kpi-definition` | `kpi` (define mode) |
| `measurement-report` | `kpi` (report mode), now in the `data` plugin |

- After updating, use the new names. If you copied skill folders by hand,
  delete the old ones. To keep measurement reports, install the `data` plugin.
- Existing `product.yaml` and `jira-team.json` files keep working.
- `jira-ticket` and `jira-review` load only the rules of the ticket type or
  review requested.

### Added
- **Challenge mode** in `brd`: six questions on the need, the premises
  without evidence, options that include "do nothing", and one
  recommendation (go, narrow, learn first or drop).
- **Drop, reuse, configure, build** check in `prd` and `jira-ticket`, before
  anything new is specified.
- **Excuses to refuse** in `brd`, `prd`, `rice-prioritization`,
  `jira-ticket`, `jira-uat-tester` and `kpi`: the usual reasons for skipping
  a step, each with its answer.
- Ideas credited in each skill's `sources.md`: gstack, Ponytail and Addy
  Osmani's Agent Skills.

### Fixed
- Descriptions containing a colon are now quoted: the front matter of five
  skills was not valid YAML for strict parsers.

## [0.7.0] - 2026-12-15

Review against community skill-writing practices (description as a trigger,
Gotchas section, setup stored once, lighter always-on context).

### Added
- **Gotchas** section in every skill: the places where Claude tends to go
  wrong with it, to check before presenting a result and to extend with real
  usage. In the Jira skills it replaces the former **Errors** section, which
  it now includes ("When a Jira call fails").
- **Team setup** for the six Jira skills: on first use they ask once for the
  team's conventions (product codes, title format, labels, estimation scale,
  ticket language), proposing the defaults of `jira-conventions.md`, and save
  them in `jira-team.json`, in `${CLAUDE_PLUGIN_DATA}` (kept across plugin
  updates) or in `product/` in the user's project (wins when both exist).
  Schema and first-use flow in the new shared `references/team-config.md`.
- Tests: every skill has Gotchas and a description with a "Use when/to/for"
  trigger under 400 characters; the Jira skills share identical conventions
  and setup files; the hook stays under 4 KB.

### Changed
- Descriptions rewritten as triggers: 12 skills that only said what they do
  now say when to use them; the six Jira descriptions are shorter, with the
  rules left in the body.
- The `SessionStart` hook now loads only the rule and routing table of
  `using-product-skills` (about 3 KB instead of the whole skill). Workflows
  and handoffs load with the skill when needed.
- CONTRIBUTING: descriptions written as triggers, Gotchas section required.

## [0.6.0] - 2026-12-10

### Added
- `using-product-skills` entry skill: checks every product request against a
  routing table before answering, announces the skill it uses, proposes a
  workflow when the goal spans several skills, and asks one question when two
  skills fit. Non-product requests are left alone.
- Six named workflows in `using-product-skills/references/workflows.md`:
  Discovery, Market research, Definition, Design and prototype, Jira delivery
  (`jira-epic` → `jira-user-story` → `jira-story-points-review` →
  `jira-uat-tester` → `jira-bug` → `product-docs`) and Launch and measure.
- `SessionStart` hook in the `product-management` plugin: loads the entry
  skill at the start of each session (startup, clear, compact), so routing
  works without naming a skill. Bash builtins only, no network.
- Tests for the hook output, the routing table and every handoff.

### Changed
- Every skill now ends with a **Next step** section: its place in a workflow,
  the default next skill and the conditional ones. The next skill is
  suggested in one line and starts only after the user agrees.
- `product-management` now has 24 skills: the 30 product skills plus the
  entry skill.

## [0.5.0] - 2026-12-03

### Added
- `jira-bug` skill: bugs titled by the observed symptom and condition (never
  the fix), Environment / Reproduction / Observed / Expected and impact
  template, parent epic, priority decided from impact, "discovered while
  testing" link to the tested ticket.
- `jira-story-points-review` skill: reviews the estimates of a sprint, epic,
  person or list of tickets with a three-axis grid (what is known,
  dependencies, effort), gives a verdict and suggested value per ticket,
  totals per assignee and split proposals, then applies approved changes.
- Shared `references/jira-conventions.md` in every Jira skill: ticket type
  decision tree, `[CODE] Layer - Title` format, story type labels
  (`SCOPE` / `BUILD` / `RUN`), epic type and phase labels, priority grid with
  consistency rules, story points grid (1-2-3-5-8, 13 must be split), when to
  fill each field, link rules. Edit it to apply your own team's rules.
- `backlog.bugs` key in `product.yaml`.

### Changed
- `jira-user-story`: duplicate check first, functional and non-functional
  stories, Context / Need / How / Given-When-Then / validation tests with
  exact prompts / useful links template, one type label, justified priority,
  story points from the grid, sub-task rules, interview questions to derive
  stories from notes, conversion of existing tickets.
- `jira-epic`: noun-phrase titles, Stake / Goal / Scope / Planned breakdown /
  Done when template, mandatory initiative, assignee, priority, type and
  phase labels; no points or dates on epics; mode to bring existing epics
  into line.
- `jira-batch`: initiatives and bugs in batches, deadline-based sprint
  suggestions, new **compliance audit** and **priority review** modes.
- `jira-uat-tester`: verdict rules (pass, fail, not testable, minor points),
  structured Jira comment, follow-up bugs linked "discovered while testing".
- `product-management` now has 23 skills (30 in total).

## [0.4.0] - 2026-12-01

### Added
- **All 28 skills are now chained through `product/product.yaml`.** Each
  skill has a "Product context" section listing what it reads, what it
  writes, the keys it updates and which skills it feeds. New shared keys:
  `insights`, `competitors`, `benchmarks`, `use_cases`, `requirements`,
  `priorities`, `roadmap`, `okrs`, `backlog`, `designs`, `prototype`,
  `ux_findings`, `docs`, `launch`, `releases` and `artifacts`.
- README: workflow diagram of the chain across the four plugins.
- Tests that check every skill's structure, references and context keys.

### Changed
- `product-lifecycle` template now documents the full `product.yaml`
  schema and the ID conventions (`I`, `PP`, `P`, `J`, `UC`, `R`, `K`, `UX`).
  Existing `product.yaml` files keep working; new keys are added when a skill
  first writes them.

## [0.3.0] - 2026-12-01

### Changed
- **Moved to the `design` plugin:** `figma-screen-builder`,
  `figma-to-prototype`, `prototype-to-design` and `prototype-to-video`.
  `product-management` now has 21 skills and `design` has 5.
  **Action required** if you use the plugin: run
  `/plugin install design@product-skills` to keep these four skills. If you
  copied single skills, their folders are now under `plugins/design/skills/`.
- README: per-skill prerequisites table (which connector each skill needs).

### Added
- Issue templates (bug report, skill idea) and GitHub Discussions.
- This changelog.

## [0.2.0] - 2026-12-01

### Added
- `brd` skill: business requirements document for a use case, including AI
  use cases (processes with human control points, data, POC criteria,
  sign-off).
- Every skill now has a `references/` folder: output template, quality
  checklist, worked example on the fictional "Fieldnote" product, and
  `sources.md` with the public frameworks it relies on.
- README: hero banner, badges, skills by phase, before/after demo.

## [0.1.1] - 2026-12-01

### Changed
- Uniform naming, `pdlc-` prefix dropped: `product-pdlc` is now
  `product-lifecycle`; `pdlc-process-mapping`, `pdlc-personas`,
  `pdlc-user-journeys` and `pdlc-measurement-report` are now
  `process-mapping`, `personas`, `user-journeys` and `measurement-report`.

## [0.1.0] - 2026-12-01

### Added
- First public release: 27 skills in four plugins (`product-management`,
  `design`, `data`, `marketing`), published as a Claude Code plugin
  marketplace.
- One zip per skill attached to each release for claude.ai.

[0.4.0]: https://github.com/Piheros/product-skills/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/Piheros/product-skills/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/Piheros/product-skills/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/Piheros/product-skills/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/Piheros/product-skills/releases/tag/v0.1.0
