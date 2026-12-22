# Batch rules (many tickets at once)

Read with `SKILL.md`, which holds the approval gate and the shared steps.
The content of each ticket follows the rules of its type.

## Principles

- **No tasks:** technical, operational or study work is a non-functional
  story; a defect is a bug. A "task" in the input is converted to one of the
  two (say so in the recap).
- **Split and deduplicate:** propose splits for oversized or vague items;
  search duplicates with JQL. An item already covered becomes a comment on
  the existing ticket.
- **The user decides:** never assign a sprint, change a status or cancel a
  ticket automatically.

## Rules per type

| Type | Rule |
|---|---|
| All | No duplicate; **parent mandatory**; **priority chosen**, never Low by default |
| Initiative | One per product or project; description Context / Requester / Goal / Scope / Success criteria |
| Epic | Noun-phrase title; parent initiative, assignee, priority, one type label, one phase label; no points, no dates |
| Story | Parent epic, priority, exactly one `SCOPE` / `BUILD` / `RUN` label; assignee, points (1-8) and sprint if known, otherwise `to set in sprint planning` |
| Bug | Title = symptom, never the fix; parent epic (or "Run & maintenance"); priority decided at creation; points and label optional |
| Sub-task | Optional; parent = story or bug; never points; closed, moved or canceled when the parent closes |
| Sprint | Every sprint ticket estimated and assigned after sprint planning; leftovers go to the current sprint or explicitly back to the backlog |
| Canceled / closed | Canceled: not counted, leave alone. Closed: counted, no need to revisit |

## Steps

### 1. Analyze the input

Accepts a text list, a file (CSV, Excel, Markdown), existing keys or raw
workshop notes. Identify each item and its type with the decision tree in
`references/jira-conventions.md`; confirm unclear types. Search duplicates.
Detect implicit parent-child relations.

### 2. Structure the hierarchy

```
Initiative A
  ├── Epic A.1
  │   ├── Story A.1.1
  │   └── Story A.1.2
  └── Epic A.2
      ├── Story A.2.1 (non-functional)
      │   └── Sub-task A.2.1.a
      └── Bug A.2.2
```

### 3. Deadlines and sprint

The reference sprint can be a different board from the one the tickets are
created in (for example a team board fed by filters across several
projects): ask which board is the reference if unclear.

1. Find the active sprint (`sprint in openSprints() AND project = <KEY>`).
2. **Ask the user to confirm or correct its end date.**
3. A ticket whose deadline is at most one week after the confirmed sprint end
   is a candidate for the current sprint.
4. Show the candidates (`Ticket | Deadline | Reason`) and let the user decide.

### 4. Write the content

- **Initiatives:** Context (why this product, why now) / Requester / Goal
  (end state in one sentence) / Scope (in / out) / Success criteria
  (measurable).
- **Epics, stories, bugs, sub-tasks:** the templates and field rules of
  `references/epic.md`, `references/story.md` and `references/bug.md`.
- Ask everything uncertain in one message.

### 5. Approval gate

Recap grouped by hierarchy, following the template below: one table
per type (initiatives, epics, stories, bugs, sub-tasks) with parent,
priority, labels, points, assignee and sprint. Values left to sprint
planning are written `to set in sprint planning`. Do not ask for the "yes"
while a ticket breaks the rules (missing parent or priority, zero or several
type labels, story above 8 points, title off-format, points on a sub-task).

### 6. Ordered creation

1. Initiatives → keys
2. Epics (under initiatives) → keys
3. Stories and bugs (under epics)
4. Sub-tasks (under their story or bug)
5. Approved links (blocks, relates to, discovered while testing)
6. Approved sprint assignments
7. Re-read created tickets, check the rules, fix fields that were not taken

Then show `Key | Type | Title | Parent | Sprint` with clickable keys. On
partial failure, list created vs failed and offer to retry the failures.

## Import from a file

Read the file (Python `csv`, or `openpyxl` for .xlsx), map the columns
(type, title, description, parent, priority, deadline), then follow the
steps above.

## Template

### Batch recap (create / update / convert)

```markdown
## Summary - <N> tickets to create

**Project:** <KEY> · **Source:** <list, file, notes> · **Duplicate check:** <result>

### Initiatives (N)
| Title | Summary |
|---|---|

### Epics (N)
| Title | Parent initiative | Assignee | Priority | Type | Phase | Summary |
|---|---|---|---|---|---|---|

### Stories (N)
| Title | Kind (F / NF) | Epic | As a | I want | Type label | Priority | SP | Assignee | Sprint | Tests |
|---|---|---|---|---|---|---|---|---|---|---|

### Bugs (N)
| Title (symptom) | Epic | Priority | Observed | Assignee | Sprint |
|---|---|---|---|---|---|

### Sub-tasks (N)
| Title | Parent | Done when |
|---|---|---|

**Sprint candidates** (deadline ≤ sprint end + 1 week, end date confirmed: <date>)
| Ticket | Deadline | Reason |
|---|---|---|

**Order of execution:** initiatives → epics → stories / bugs → sub-tasks → links → sprint.

**Create these <N> tickets? (yes/no)**
```

### Result

| Key | Type | Title | Parent | Sprint | Error |
|---|---|---|---|---|---|

