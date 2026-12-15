---
name: jira-user-story
description: Create, update or convert Jira user stories (functional or non-functional) and their sub-tasks with the team's conventions, a duplicate check and approval before writing. Use to write stories or derive them from notes, a conversation, a PRD or a file. For a bug use jira-bug, for an epic jira-epic, for many tickets at once jira-batch.
---

# Jira user story

Create user stories (and their sub-tasks) in Jira through a natural
exchange, following the team conventions in
`references/jira-conventions.md`.

**Hard gate:** never create or edit a ticket before showing a recap and
getting an explicit "yes".

## Team setup

Before the first Jira call, load the team's setup from
`${CLAUDE_PLUGIN_DATA}/jira-team.json` or `product/jira-team.json` in the
user's project, as described in `references/team-config.md`. Its values
override the defaults in `references/jira-conventions.md`. If neither file
exists, run the first-use setup described there (one message, defaults
proposed), then continue the request.

## Principles

- **Language:** ticket content and the recap in English (or the team's
  agreed language).
- **Natural dialogue:** do not ask again for what the user already gave.
  Group missing questions in one message, with options (projects, epics,
  roles, labels, priorities). If everything is clear, go straight to the
  recap.
- **The ticket may already exist:** always search first (step 0). If it
  exists, comment on it or complete it instead of creating a new one.
- **Right type:** bug → `jira-bug`; workstream of several weeks →
  `jira-epic`. Technical, operational or study work is a **non-functional
  user story**, not a task.
- **No orphans:** every story has a parent epic. If none fits, create one
  (`jira-epic`) or use the initiative's "Run & maintenance" epic.
- **One story = one person = 8 points max.** Challenge the scope; above 8,
  split into sibling stories. Scan the epic's stories to avoid duplicates.
- **Challenge the content:** when the scope is unclear, propose 2-3
  approaches with pros and cons, lead with your recommendation and say why.
- **Validation tests:** every story has a checklist of tests to run after
  development, with the exact prompts or steps.
- **Batch-friendly:** handle several stories at once and present them for
  one grouped approval.

## Step 0: does it exist, and which type?

1. **Duplicate:** JQL text search, for example
   `project = <KEY> AND statusCategory != Done AND text ~ "<keywords>"`, plus
   the stories of the likely epic. If a ticket already covers the topic, show
   it and offer to comment on or complete it.
2. **Type:** use the decision tree in `references/jira-conventions.md`. If
   the request belongs to another skill, say so in one line and switch.

## Jira context

```
1. Accessible Atlassian resources → cloudId
2. Visible projects → project key and issue types
3. Step 0: duplicate search and type choice
4. Parent epic: check it; if unsure, JQL issuetype = Epic AND statusCategory != Done
   to recommend the closest one (always confirmed by the user)
5. Sibling stories of the epic (JQL parent = <EPIC>): avoid duplicates, refine the
   scope, read their labels, points, assignees and priorities as a baseline
6. Active / next sprint (openSprints() / futureSprints()) and the custom field IDs
   for Sprint and Story points (from edit metadata, never guessed)
```

## Fields

Follow "When to fill each field" in `references/jira-conventions.md`:
type, title, description, parent epic, priority and **exactly one** type
label (`SCOPE`, `BUILD` or `RUN`) are mandatory at creation. Assignee, story
points, sprint, component and contributors are set if known, otherwise
written `to set in sprint planning`. Never an invented value.

- **Title:** `[CODE] Layer - Title` with the rule for functional or
  non-functional stories. Ask for the product code if it cannot be read from
  the epic's initiative.
- **Priority:** from the grid, justified in a few words
  (`High - needed for the March demo`), consistent with the sprint and status.
  Never Low by default.
- **Story points:** from the grid, showing the three-axis reading, compared
  with sibling stories. Above 8: split.
- **Links:** add only when useful. A "blocks" link puts the blocked story On
  Hold with a comment, after approval.

## Description format

Follow `references/template.md`: Context, Need ("As a… I want… so that…";
the role can be a system or an operator for a non-functional story), How
(optional, once the scoping is done), acceptance criteria in Given / When /
Then, validation tests, useful links. Fields (parent, label, priority,
points, assignee, sprint) go in Jira fields, not in the description.

**Acceptance criteria:** one `- [ ]` box per criterion, yes/no verifiable,
describing a state reached ("done when…"), not an activity. For a
non-functional story, criteria describe a verifiable technical state. Say
what the story deliberately does not cover.

**Validation tests:**
- At least one test per criterion, plus at least one edge or error case
  (out-of-scope question, missing data, denied access).
- **Exact prompts:** the text to type word for word, in backticks, in the
  users' real language; never a paraphrase like "ask about sales".
- For a story without chat (screen, API, data, infra): exact steps (clicks,
  values, request, command).
- Observable expected result (text shown, chart, figure, HTTP code, error
  message), never "it works".
- Checklist format, so the tester can tick it during UAT; these tests feed
  `jira-uat-tester`.
- If exact prompts depend on unknown data, ask rather than invent.

## Sub-tasks

Optional, the exception rather than the rule: a story with several hands, or
an execution step worth tracking separately. Parent = the story or bug;
title = verb + step; **no story points**; short description with a
verifiable "Done when". Never used to make an oversized story fit. When the
user closes a story, list its open sub-tasks and propose to close, move or
cancel each one.

## Deriving stories from notes or a conversation

Ask only the missing questions, in one message. Useful opener: "Tell me what
you did as if I had to redo it, or undo it, without you."

1. **What is it?** In one sentence. Value for a user, technical or
   operational work, or a defect? Why now, and who asked (email, chat,
   service desk, refinement)? Which product and workstream?
2. **Where does it stop?** How do we see it is done (yes/no criteria)? The
   concrete end state? What is deliberately out?
3. **Urgency and dependencies:** is someone or a sprint milestone blocked? A
   real date? Does it depend on, or block, another ticket?
4. **Trace and rollback:** what was touched and where (repo and path,
   environment, platform)? What was created or granted (access, keys,
   rights) and to whom? Where are the traces (PR, commit, deployment, doc)?
   How to undo or migrate it? → goes into How / Useful links.
5. **A bundle?** Several requests of the same kind? How many, which ones?

Then identify distinct topics, propose a split into independent stories
(8 points max each) with your reasoning, write each one, map them to epics,
and show one grouped recap.

## Approval gate

```
## Summary

**Project:** FN | **Epic:** FN-12 Offline reporting | **Duplicate check:** none found (searched "offline save")

| Title | Kind | Type label | Priority | SP | Assignee | Sprint |
|---|---|---|---|---|---|---|
| [FN] Front - Save a visit report without network | Functional | BUILD (proposed) | High - needed for the pilot | 3 (proposed: some known · a few deps · ~2 days) | Alex Martin | to set in sprint planning |

**Need:** As a ..., I want ... so that ...
**Acceptance criteria:** - [ ] Given ..., when ..., then ...
**Validation tests:** - [ ] Test 1 - ... - Prompt / steps: `...` - Expected: ...
**Links:** is blocked by FN-9 (→ this story goes On Hold with a comment)

**Create? (yes/no)**
```

For a batch: one table of all stories grouped by epic, then the criteria and
tests of each story. Mark proposed values `(proposed)` and values left to
sprint planning. Do not ask for the "yes" while a mandatory field is missing
or a story exceeds 8 points. When a story is added to the active sprint,
remind the user to announce it in the daily.

## Create and verify

Create with the Atlassian connector, in the same call: parent, labels (type
label plus existing ones), priority, and only if known: assignee (account
ID), sprint (numeric ID) and story points. Sub-tasks use the site's exact
sub-task type name, parent = the story, no points. Create approved links with
the connector's link tool if available (check the direction); otherwise list
them in Useful links and tell the user which to add by hand.

Re-read each ticket and check parent, priority, exactly one type label and
the approved fields; fix anything that was not taken. Report clickable keys
and what remains for sprint planning:

```
| Key | Title | Epic | Type | Priority | SP | Assignee | Sprint |
To set in sprint planning: FN-44 (story points, assignee, sprint).
```

## Converting existing tickets

1. Read the ticket, its comments and sub-tasks.
2. Check the type with the decision tree (a technical task becomes a
   non-functional story; a defect goes to `jira-bug`).
3. One topic or several, or over 8 points? Propose sibling stories.
4. Rewrite the title and description to the format without losing any
   information.
5. Propose the parent epic (no orphans).
6. Fill missing fields, keep existing ones unless asked. Add the type label
   without overwriting other labels; if several type labels exist, ask which
   one to keep; a Low priority nobody chose is reconfirmed.
7. Before / after recap, approval, then edit (issue type change if needed).

## Import from a file

Read the CSV or Excel file (Python `csv` or `openpyxl`), map the columns
(epic, title, context, story, criteria, priority, type label, points,
assignee, sprint), list missing mandatory values and ask for them at once,
apply step 0 to each row, group by epic, show the full mapping, then create
epics first (`jira-epic`) and stories after approval.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Custom field IDs (Sprint, Story points) guessed instead of read from the edit metadata.
- Priority left at Low by default.
- Sub-tasks used to make an oversized story fit. Above 8 points, split into sibling stories.
- Validation tests that paraphrase the prompt ("ask about sales") instead of giving the exact text.
- Reversed links: with the REST API, for "A blocks B", `inwardIssue` = A and `outwardIssue` = B. Re-read the links after creation.

When a Jira call fails:

- Priority rejected → check the exact name on an existing ticket and retry;
  otherwise tell the user to set it in Jira.
- Parent link fails → create without parent, then link; otherwise ask for a
  manual link and say clearly that the story breaks the rule until it has one.
- Type label refused → check the exact spelling on an existing story.
- Sprint or story points rejected → check the field ID and format (numeric
  sprint ID, number for points), retry, otherwise name the field left to fill.
- Assignee or contributor not found → propose the closest accounts; never
  pick at random.
- Component missing → never create it; say who can (project admin).
- Do not use `notifyUsers=false`: it needs admin rights and fails the call.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `requirements`, `journeys`, `personas`, `backlog.epics`, `metrics`.
- **Writes:** Jira stories and sub-tasks (after approval).
- **Updates in `product.yaml`:** `backlog.stories` (key, epic, requirement IDs, status); and adds its output under `artifacts.jira-user-story`.
- **Feeds:** `figma-screen-builder`, `jira-story-points-review`, `jira-uat-tester`.

Measurement thread: for a story that implements a journey step, add the
criterion `- [ ] Tracking: event <success_event> is emitted when ...` with the
event name exactly as in `journeys[].success_event`, and cite the KPI IDs.
Never invent an event; if the journey has none, flag it in the recap.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Jira delivery (step 2 of 6). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `jira-story-points-review` to challenge the estimates before sprint planning.
- **If screens are missing:** `figma-screen-builder` (`design` plugin).
- **Once the stories are developed:** `jira-uat-tester`.

## References

- `references/jira-conventions.md`: hierarchy, type decision tree, title format, labels, priority and story points grids, links (shared by all Jira skills)
- `references/team-config.md`: where the team's setup is stored, first-use questions and JSON schema (shared by all Jira skills)
- `references/template.md`: structure of the story description
- `references/example.md`: worked functional and non-functional stories on a fictional product
- `references/quality-checklist.md`: criteria to check before presenting the recap
- `references/sources.md`: established frameworks behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
