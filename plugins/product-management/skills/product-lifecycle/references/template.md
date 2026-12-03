# product.yaml template

Created by `product-lifecycle` in the user's project at `product/product.yaml`.
Every skill reads the keys it needs and updates only its own keys. Unknown
values stay `null` or empty; never invent them.

```yaml
product:
  name: <product name>
  owner: null              # role or name, if the user provides it
  language: en
  summary: null            # one sentence
stage: discovery           # discovery | definition | design | development | launch | iteration
cycle: 1
links:
  repository: null
  designs: null            # Figma file
  prototype: null          # deployed prototype URL
  backlog: null            # Jira project
  docs: null               # Confluence space or page
  dashboard: null
gates:                     # status: open | done | waived (waived needs a note)
  discovery:   {status: open, evidence: [], decided_on: null, note: null}
  definition:  {status: open, evidence: [], decided_on: null, note: null}
  design:      {status: open, evidence: [], decided_on: null, note: null}
  development: {status: open, evidence: [], decided_on: null, note: null}
  launch:      {status: open, evidence: [], decided_on: null, note: null}
  iteration:   {status: open, evidence: [], decided_on: null, note: null}

# Discover
insights:      # user-interviews
  - {id: I1, statement: null, evidence: "0/0", confidence: null}
pain_points:   # process-mapping
  - {id: PP1, persona: P1, description: null, severity: null, source: null}
personas:      # personas
  - {id: P1, name: <role-based name>, share_of_users: null}
competitors:   # competitive-analysis
  - {name: null, type: direct, positioning: null, source_date: null}
benchmarks:    # feature-benchmark
  - {feature: null, recommendation: null, file: null}
journeys:      # user-journeys
  - {id: J1, persona: P1, name: null, success_event: null, kpi: K1}

# Define
use_cases:     # brd
  - {id: UC1, title: null, priority: P0, status: draft}
requirements:  # prd
  - {id: R1, feature: null, priority: must, status: draft, use_case: UC1}
priorities:    # rice-prioritization
  - {item: R1, reach: null, impact: null, confidence: null, effort: null, score: null, rank: null}
roadmap:       # roadmap
  now: []
  next: []
  later: []
okrs:          # okr
  - {id: O1, objective: null, key_results: [{id: KR1.1, kpi: K1, target: null}]}
metrics:       # kpi-definition, measurement-report (actuals)
  north_star: {id: K0, name: null, definition: null, baseline: null, target: null, actual: null}
  kpis:
    - {id: K1, name: null, definition: null, baseline: null, target: null, actual: null, source: null}
  guardrails: []

# Deliver
backlog:       # jira-epic, jira-user-story, jira-bug, jira-batch, jira-uat-tester
  epics:
    - {key: null, title: null, requirements: [R1]}
  stories:
    - {key: null, epic: null, requirements: [R1], status: todo, uat: null}
  bugs:
    - {key: null, epic: null, tested_story: null, status: todo}
designs:       # figma-screen-builder
  - {screen: null, frame: null, journey_step: J1-1, status: draft}
prototype:     # figma-to-prototype, prototype-to-design
  path: null
  url: null
  routes: []
  alignment: null
ux_findings:   # ux-heuristic-review
  - {id: UX1, severity: null, status: open}
docs:          # product-docs
  - {title: null, url: null}

# Launch and measure
launch:        # launch-plan
  date: null
  tier: null
  go_no_go: []
  status: planned
releases:      # release-notes
  - {version: null, date: null, stories: [], file: null}

# Every skill records the files it produced
artifacts:
  prd: [product/definition/prd-<feature>.md]
decisions:
  - {date: null, decision: null, rationale: null}
```
