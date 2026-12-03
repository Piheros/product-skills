# User story template

**Title:** `[CODE] Layer - <action as the user sees it>` (functional) or
`[CODE] Layer - <infinitive verb> <object> <scope>` (non-functional).
See `jira-conventions.md`.

```markdown
## Context
[Where the need comes from, who asked for it (email, chat, service desk,
refinement…), which epic / workstream it belongs to]

## Need
As a [role: a person, or a system / operator for a non-functional story],
I want [action] so that [benefit].

## How (optional)
[Technical spec once the scoping is done: flow, service to call, data,
constraints. What the story deliberately does not cover. Omit otherwise]

## Acceptance criteria
- [ ] Given [situation], when [action], then [observable result]
- [ ] Given [situation], when [action], then [observable result]

## Validation tests (after dev)
- [ ] **Test 1 - [what is checked]**
  - Where: [screen / environment, e.g. test site URL]
  - Prompt or steps: `[exact text to type, or exact steps]`
  - Expected: [observable result that proves the criterion]
- [ ] **Test 2 - [edge or error case]**
  - Prompt or steps: `[...]`
  - Expected: [observable result]

## Useful links
- [Mockup, business rules, spec, original conversation, related tickets as
  clickable links]
```

## Jira fields (not in the description)

| Field | Rule |
|---|---|
| Parent | Epic (mandatory) |
| Type label | Exactly one of `SCOPE`, `BUILD`, `RUN` |
| Priority | From the grid, justified, never Low by default |
| Story points | 1, 2, 3, 5 or 8 from the grid, or `to set in sprint planning` |
| Assignee | The person doing ~80 %, or `to set in sprint planning` |
| Sprint | Active, next or backlog |
| Component | The team doing the work (existing values only) |

## Sub-task

Title `[CODE] Layer - <verb> <step>`, parent = story or bug, no story
points, description = what to do + "Done when: <verifiable state>".
