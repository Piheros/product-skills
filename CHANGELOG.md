# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow
[Semantic Versioning](https://semver.org/).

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
