# product.yaml template

Created by `product-lifecycle` in the user's project at `product/product.yaml`.
Unknown values stay `null` or empty; never invent them.

```yaml
product:
  name: <product name>
  owner: null            # role or name, if the user provides it
  language: en
  summary: null          # one sentence
stage: discovery         # discovery | definition | design | development | launch | iteration
cycle: 1
links:
  repository: null
  designs: null
  backlog: null
  docs: null
  dashboard: null
gates:
  discovery:   {status: open, evidence: [], decided_on: null, note: null}
  definition:  {status: open, evidence: [], decided_on: null, note: null}
  design:      {status: open, evidence: [], decided_on: null, note: null}
  development: {status: open, evidence: [], decided_on: null, note: null}
  launch:      {status: open, evidence: [], decided_on: null, note: null}
  iteration:   {status: open, evidence: [], decided_on: null, note: null}
# status: open | done | waived (waived needs a note)
personas:
  - {id: P1, name: <role-based name>, source: product/discovery/personas.md}
pain_points:
  - {id: PP1, persona: P1, description: null, severity: null, source: null}
journeys:
  - {id: J1, persona: P1, name: null, success_event: null, kpi: K1}
metrics:
  north_star: {id: K0, name: null, definition: null, baseline: null, target: null, actual: null}
  kpis:
    - {id: K1, name: null, definition: null, baseline: null, target: null, actual: null, source: null}
decisions:
  - {date: null, decision: null, rationale: null}
```
