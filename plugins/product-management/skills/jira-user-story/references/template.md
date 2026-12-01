# User story template

**Title:** <verb> <object> <context> (max ~70 characters, user-facing words)

## Story

As a **<persona>**,
I want **<capability>**,
so that **<outcome / benefit>**.

## Context

Why this matters, link to the PRD requirement (`R1`), journey (`J1`),
designs and epic. One short paragraph.

## Acceptance criteria

Write each criterion as an observable rule or a Gherkin scenario.

```gherkin
Scenario: <happy path>
  Given <starting state>
  When <user action>
  Then <observable result>

Scenario: <edge or error case>
  Given ...
  When ...
  Then ...
```

## Validation scenarios

| # | Steps | Test data | Expected result |
|---|---|---|---|
| 1 | | | |

For AI behavior, add concrete prompts or inputs and the expected or
forbidden outputs.

## Out of scope

What this story does not cover (and which story does).

## Notes for the team

Analytics events, feature flag, accessibility notes, dependencies, open
questions.

## Fields (discover in the target project)

Issue type, parent epic, priority, labels, components, story points, sprint,
assignee. Leave unknown values empty and ask.
