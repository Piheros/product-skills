# Story points review template

```markdown
## Story points review - <scope> (<project>) - <N> tickets

| Key | Title | Assignee | Current | Suggested | Verdict | Known · Deps · Effort | Reason |
|---|---|---|---|---|---|---|---|
| [KEY-1](link) | ... | ... | 2 | 3 | Under-estimated | some · a few · ~2 days | evidence, sibling ticket compared |

### Totals
| Scope | Current | Suggested |
|---|---|---|
| Sprint / epic | | |
| <assignee> | | |

### Split proposals
- KEY-n → "<sibling 1> (5)", "<sibling 2> (3)" - one per <topic>

### To clarify before estimating
- KEY-n: <what is missing> - complete it with `jira-user-story`

### Overall signals
- <load per person vs velocity, many 8s, many Missing before planning>

**Apply? (all / pick keys / no)**
```

Verdicts: `OK`, `Under-estimated`, `Over-estimated`, `Missing`,
`Invalid value`, `To split`, `Wrong type`, `Too vague to estimate`.

After applying: `Key | Before | After | Status`.
