# Batch templates

## Batch recap (create / update / convert)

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

## Result

| Key | Type | Title | Parent | Sprint | Error |
|---|---|---|---|---|---|

## Compliance audit

```markdown
## Compliance audit - <N> tickets to fix

| Key | Type | Status | Missing | Proposed fix |
|---|---|---|---|---|

**Apply these fixes? (yes / edit / no)**
```

After applying: `Key | Fixed | Still missing (reason)`.

## Priority review

```markdown
## Priority review - <scope> - <N> tickets

| Key | Title | Status | Sprint | Current | Suggested | Reason |
|---|---|---|---|---|---|---|

Unchanged: <n> tickets already consistent.

**Apply? (all / pick keys / no)**
```
