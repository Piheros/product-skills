# Priority review

When the user asks to review, harmonize or fix the priorities of an epic, a
sprint, a person or a list of keys:

1. Read the site's priority values; use the grid; never propose an
   off-grid value without agreement.
2. Scope: the open tickets in scope plus their epics; exclude closed and
   canceled.
3. Read for each ticket: priority, status, sprint, "blocks" links, due date,
   parent epic, and the source ticket's priority for follow-up copies.
4. Apply the consistency rules of the priority grid in
   `references/jira-conventions.md`.
5. Report without editing:

```
## Priority review - Epic FN-12 - 9 tickets

| Key | Title | Status | Sprint | Current | Suggested | Reason |
|---|---|---|---|---|---|---|
| FN-44 | Sync pending reports automatically | In progress | Sprint 12 | Low | High | In the current sprint and in progress |
| FN-52 | Offline report search | Open | - | Low | Low (deliberate) | Useful, not dated, backlog |

Unchanged: 7 tickets already consistent.

**Apply? (all / pick keys / no)**
```

6. After the "yes": edit **priority only** (no sprint, status, link or label
   change), re-read each ticket and show `Key | Before | After`.

