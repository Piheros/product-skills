---
name: jira-epic
description: Create, update or bring into line Jira epics with the team's conventions and approval before writing. Use to create an epic or workstream, fix or audit existing epics, or when a story or bug needs a new parent epic.
---

# Jira epic

Create epics in Jira through a natural exchange, following the team
conventions in `references/jira-conventions.md`. An epic is a focused
workstream of several weeks (for example a feature), split into user
stories; it carries a type and a phase.

**Hard gate:** never create or edit an epic before showing a recap and
getting an explicit "yes".

## Team setup

Before the first Jira call, load the team's setup from
`${CLAUDE_PLUGIN_DATA}/jira-team.json` or `product/jira-team.json` in the
user's project, as described in `references/team-config.md`. Its values
override the defaults in `references/jira-conventions.md`. If neither file
exists, run the first-use setup described there (one message, defaults
proposed), then continue the request.

## Principles

- **Language:** epic content and the recap in English (or the team's agreed
  language).
- **Natural dialogue:** do not ask again for what the user gave; ask what is
  missing conversationally, with options when possible.
- **Is it really an epic?** Several weeks, several tickets. If a verb is
  needed in the title, it is a story (`jira-user-story`); a defect is a bug
  (`jira-bug`).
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

Follow `references/template.md`: Stake, Goal, Scope (in / out with links),
Planned breakdown (the first 3 to 6 stories), Done when (verifiable
criteria). After creation, offer to create the planned stories with
`jira-user-story`.

## Approval gate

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

and offer to create the stories under it with `jira-user-story`.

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

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- A title with a verb: an epic is a noun phrase.
- Story points or dates on an epic.
- `SCOPING` (epic phase) confused with `SCOPE` (story label), or two type or phase labels.
- An epic without a parent initiative.

When a Jira call fails:

- Project not found → list available projects, propose the closest.
- Epic type missing → look for the localized name; otherwise ask the user to
  check in Jira.
- Initiative link fails (or initiative in another project refused) → create
  without parent and link after; otherwise ask for a manual link and say
  clearly the epic breaks the rule until it has one.
- Assignee not found → propose the closest accounts; never assign at random.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `stage`, `requirements`, `use_cases`, `journeys`, `metrics`, `roadmap`.
- **Writes:** Jira epics (after approval).
- **Updates in `product.yaml`:** `backlog.epics` (key, title, requirement IDs); and adds its output under `artifacts.jira-epic`.
- **Feeds:** `jira-user-story`, `jira-batch`.

Default split to propose: one epic per journey or per group of use cases.
Add a line `Product: J1, UC1 · KPIs: K1, K2` and the design links to the
epic description when known.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Jira delivery (step 1 of 6). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `jira-user-story` to write the stories of the planned breakdown.
- **If there are many stories to create:** `jira-batch`.

## References

- `references/jira-conventions.md`: hierarchy, title format, epic type and phase labels, priority grid (shared by all Jira skills)
- `references/team-config.md`: where the team's setup is stored, first-use questions and JSON schema (shared by all Jira skills)
- `references/template.md`: structure of the epic description
- `references/example.md`: worked example on a fictional product
- `references/quality-checklist.md`: criteria to check before presenting the recap
- `references/sources.md`: established frameworks behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
