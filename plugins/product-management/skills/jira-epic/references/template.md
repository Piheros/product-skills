# Epic template

**Title:** `[CODE] <workstream name>` (noun phrase, no verb, 2-5 words), or
`[CODE] Layer - <name>` if the epic covers a single layer.

```markdown
## Stake
[Why this workstream, what value for the users or the team, evidence]

## Goal
[The end state, in one sentence. KPI and target if known]

## Scope
**In:** [features, components, domains]
**Out:** [what is explicitly excluded, with links to the tickets that cover it]

## Planned breakdown
- [The first 3 to 6 user stories considered, created afterwards under this epic]

## Done when
- [ ] [verifiable criterion]
- [ ] [verifiable criterion]

Product: J1, UC1 · KPIs: K1 · Designs: [link]
```

## Jira fields (all mandatory at creation)

| Field | Rule |
|---|---|
| Parent | The initiative (= the product or project) |
| Assignee | One person |
| Priority | From the grid, never Low by default, not below its highest open story |
| Type label | Exactly one of `FUNCTIONAL`, `PROCESS`, `TECHNICAL`, `DATA` |
| Phase label | Exactly one of `ASSESSMENT`, `SCOPING`, `PROTOTYPE`, `BUILD`, `SCALE`, `RUN` |
| Story points | None (estimate the stories) |
| Dates | None |
