# User story and sub-task rules

Read with `SKILL.md`, which holds the approval gate and the shared steps.

## Principles

- **No orphans:** every story has a parent epic. If none fits, create one
  (`references/epic.md`) or use the initiative's "Run & maintenance" epic.
- **One story = one person = 8 points max.** Challenge the scope; above 8,
  split into sibling stories. Scan the epic's stories to avoid duplicates.
- **Validation tests:** every story has a checklist of tests to run after
  development, with the exact prompts or steps.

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

Follow the template below: Context, Need ("As a… I want… so that…";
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

## Recap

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
   non-functional story; a defect goes to `references/bug.md`).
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
epics first (`references/epic.md`) and stories after approval.

## Template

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

### Jira fields (not in the description)

| Field | Rule |
|---|---|
| Parent | Epic (mandatory) |
| Type label | Exactly one of `SCOPE`, `BUILD`, `RUN` |
| Priority | From the grid, justified, never Low by default |
| Story points | 1, 2, 3, 5 or 8 from the grid, or `to set in sprint planning` |
| Assignee | The person doing ~80 %, or `to set in sprint planning` |
| Sprint | Active, next or backlog |
| Component | The team doing the work (existing values only) |

### Sub-task

Title `[CODE] Layer - <verb> <step>`, parent = story or bug, no story
points, description = what to do + "Done when: <verifiable state>".
