# Story points review

Read the story points of a set of tickets and say, ticket by ticket, whether
they follow the estimation grid in `jira-conventions.md`.

## Principles

- **An opinion, not a verdict:** the estimate belongs to the team. Show the
  three-axis reading and propose; the user decides.
- **Relative before absolute:** compare with sibling tickets already
  estimated (same epic, same assignee). Two similar tickets with different
  points are a signal in themselves.
- **Uncertainty pushes up:** a poorly described ticket (no criteria, no
  context) reads as "we know little", so more points, and the first
  recommendation is to describe it better (`jira-ticket`).
- **Never convert to time:** the effort column calibrates; the report never
  turns points into days.

## Reading the three axes

Use the story points grid in `references/jira-conventions.md`: take the
column that fits best, and the higher one when several fit.

- **What we know:** precise, verifiable criteria, a filled "How", a linked
  mockup or spec, a similar ticket already delivered → "everything / almost
  everything". Vague description, open questions in comments, words like
  "investigate", "explore", "TBD" → "almost nothing / nothing".
- **Dependencies:** "is blocked by" links, another team, access or data to
  obtain, external service, business validation pending. Count dependencies
  written in the description or comments too, not only Jira links.
- **Effort:** volume of work described (number of criteria, screens,
  services, environments, tests) and comparable sibling tickets.

## Rules and verdicts

| Verdict | When |
|---|---|
| `OK` | Current = suggested, or one step apart and justified by a sibling ticket |
| `Under-estimated` | Suggested value is at least one step higher |
| `Over-estimated` | Suggested value is at least one step lower |
| `Missing` | No points on a story (or a bug, if the team estimates bugs) in a sprint |
| `Invalid value` | Not 1, 2, 3, 5 or 8 (e.g. 4, 6, 10, 0.5) |
| `To split` | 13 or more (mandatory), or 8 that reads "about a week" or covers several distinct topics |
| `Wrong type` | Points on an epic, initiative, sub-task or pure review |
| `Too vague to estimate` | Not enough description to read the axes: complete it with `jira-ticket` first |

Also flag points split between a story and its sub-task, or two "half"
stories for the same work (one story = one person).

## Workflow

### 1. Scope

Ask for or infer the scope; default is **the project's active sprint**:

- sprint: `project = <KEY> AND sprint in openSprints()` (or `futureSprints()`
  to prepare sprint planning)
- epic: `parent = <EPIC-KEY>`
- person: `assignee = <accountId> AND sprint in openSprints()`
- list of keys or JQL given by the user

Exclude canceled tickets. Include closed ones only for a retrospective
calibration, if the user asks. Above ~40 tickets, warn and offer to go epic
by epic or person by person.

### 2. Collect

```
1. Accessible Atlassian resources → cloudId
2. Story points field ID from the edit metadata of a story in scope, never guessed.
   If the site has several points fields, use the one editable on stories and
   filled on siblings; an empty field everywhere does not prove tickets are
   unestimated. Flag values sitting in the unused field and offer to clear them.
3. JQL search on the scope: key, type, title, status, assignee, points, parent,
   labels, links, sub-tasks
4. Each ticket: description (criteria, How), recent comments, links, sub-tasks
   and their points
5. Estimated sibling tickets (same epic) for relative comparison
```

### 3. Report

```
## Story points review - Sprint 12 (FN) - 14 tickets

| Key | Title | Assignee | Current | Suggested | Verdict | Known · Deps · Effort | Reason |
|---|---|---|---|---|---|---|---|
| [FN-44](https://<site>.atlassian.net/browse/FN-44) | Sync pending reports… | Alex Martin | 2 | 3 | Under-estimated | some · a few · ~2 days | retry and conflict rules, sibling FN-43 (similar) is 3 |

### Totals
| Scope | Current | Suggested |
|---|---|---|

### Split proposals

### To clarify before estimating

**Apply? (all / pick keys / no)**
```

Full example in `references/story-points-example.md`. Also flag overall signals: load per
person well above usual velocity (if the user gives it), many 8s, many
`Missing` before sprint planning.

### 4. Apply (after "yes")

- Points: edit the story points field on approved tickets; remove points from
  types that carry none.
- Optional comment, if the user wants it:
  `Story points reviewed: 2 → 3 (some known · a few deps · ~2 days).`
- Splits: do not create them here; hand over to `jira-ticket` with the
  proposed sibling stories (titles, points, criteria taken from the original).
- Re-read each edited ticket and show `Key | Before | After | Status`.


## Template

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
- KEY-n: <what is missing> - complete it with `jira-ticket`

### Overall signals
- <load per person vs velocity, many 8s, many Missing before planning>

**Apply? (all / pick keys / no)**
```

Verdicts: `OK`, `Under-estimated`, `Over-estimated`, `Missing`,
`Invalid value`, `To split`, `Wrong type`, `Too vague to estimate`.

After applying: `Key | Before | After | Status`.
