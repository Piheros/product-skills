# Epic rules

Read with `SKILL.md`, which holds the approval gate and the shared steps.

## Principles

- **Is it really an epic?** Several weeks, several tickets. If a verb is
  needed in the title, it is a story (`references/story.md`); a defect is a bug
  (`references/bug.md`).
- **Challenge the scope:** check whether it would be better as several
  focused epics. Propose 2-3 options with pros and cons, lead with your
  recommendation. Scan existing epics (JQL) to avoid duplicates.
- **All fields filled at creation:** parent initiative, assignee, priority,
  one type label, one phase label. Never left empty silently: if not given
  and not deducible, ask.
- **Announced in the daily:** remind it in the recap.
- **No estimate and no dates on an epic:** story points go on stories; never
  propose a start or due date. If the workflow refuses "In progress" without
  dates, leave the status and say so in one line.

## What you need before creating

| Information | How to get it |
|---|---|
| Project key and cloudId | Ask, or list visible projects |
| Name | Ask, then apply the title rule |
| Description (stake, goal, scope, breakdown, done when) | Ask or infer from context |
| Parent initiative | JQL `issuetype = Initiative AND statusCategory != Done`; recommend the closest, always confirmed |
| Assignee | Given by the user, or the usual owner of the initiative's other epics; resolve the account ID |
| Priority | From the grid; not below the highest priority of its open stories |
| Type label | One of `FUNCTIONAL`, `PROCESS`, `TECHNICAL`, `DATA` |
| Phase label | One of `ASSESSMENT`, `SCOPING`, `PROTOTYPE`, `BUILD`, `SCALE`, `RUN`, from the product's progress on this workstream (`stage` in `product.yaml` if present) |

Optional: component (if all stories belong to one team; existing values
only) and contributors (recurring people, inferred from stories and linked
tickets). Never two type labels or two phase labels; keep other existing
labels; write labels in capitals exactly as used in Jira.

## Title

`[CODE] Workstream name`, with a layer (`[CODE] Layer - Name`) only if the
epic covers a single one. The name is a stable noun phrase **without a
verb**, 2 to 5 words, readable in timelines and filters.

| Avoid | Prefer |
|---|---|
| `Update semester 1` | `[FN] Infra - CI migration` |
| `Improve the photo capture` | `[FN] Photo capture improvements` |
| `FN - Offline (Front)` | `[FN] Front - Offline mode` |

## Jira context

```
1. Accessible Atlassian resources → cloudId
2. Visible projects → project and issue types (localized names, e.g. "Épopée")
3. Open initiatives → recommend the parent (mandatory)
4. Existing epics (JQL issuetype = Epic) → avoid duplicates, recommend positioning,
   read their type / phase labels and assignees as a baseline
```

## Description

Follow the template below: Stake, Goal, Scope (in / out with links),
Planned breakdown (the first 3 to 6 stories), Done when (verifiable
criteria). After creation, offer to create the planned stories with
`references/story.md`.

## Recap

```
## Summary

| Field | Value |
|---|---|
| Project | FN |
| Name | [FN] Offline reporting (noun phrase, no verb) |
| Description | Stake / Goal / Scope / Planned breakdown / Done when (shown in full) |
| Parent initiative | FN-1 Fieldnote |
| Assignee | Sam Lee |
| Priority | High - needed for the pilot milestone (proposed) |
| Type label | FUNCTIONAL |
| Phase label | BUILD (proposed) |
| Duplicate check | none found |

Reminder: announce the new epic in the daily.

**Create this epic?**
```

Do not ask for the "yes" while a mandatory field is empty; mark proposed
values. Several epics from one split: one grouped recap, one approval.

## Create and verify

Create with the Atlassian connector in one call: parent (initiative key),
assignee (account ID), priority, labels (type + phase + existing ones). No
story points. Re-read each epic and check the five fields; fix any that was
not taken. Then show:

```
Epic created: [FN-12](https://<site>.atlassian.net/browse/FN-12) "[FN] Offline reporting" · Initiative FN-1 · FUNCTIONAL / BUILD · Sam Lee
```

and offer to create the stories under it with `references/story.md`.

## Bringing existing epics into line

1. Read each epic: title, description, assignee, priority, labels, parent,
   status, story points.
2. Skip canceled epics; touch closed epics only if the user asks.
3. List gaps (initiative, assignee, missing or default Low priority, type
   label, phase label, title with a verb, description off-template, points
   on the epic) and propose a value for each, inferred from the epic and its
   stories. Flag an oversized epic (many stories, several workstreams) and
   propose a re-split.
4. **Phase change:** updating the phase label or opening a new epic are both
   valid; present both options and let the user decide.
5. Recap (Key | Missing | Proposed) and approval, then edit, adding labels
   without overwriting existing ones.
6. Re-read and confirm each epic meets the rules.

## Template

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

### Jira fields (all mandatory at creation)

| Field | Rule |
|---|---|
| Parent | The initiative (= the product or project) |
| Assignee | One person |
| Priority | From the grid, never Low by default, not below its highest open story |
| Type label | Exactly one of `FUNCTIONAL`, `PROCESS`, `TECHNICAL`, `DATA` |
| Phase label | Exactly one of `ASSESSMENT`, `SCOPING`, `PROTOTYPE`, `BUILD`, `SCALE`, `RUN` |
| Story points | None (estimate the stories) |
| Dates | None |
