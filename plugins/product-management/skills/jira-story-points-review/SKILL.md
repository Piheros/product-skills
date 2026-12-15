---
name: jira-story-points-review
description: Review Jira story points against the team's estimation grid and give a verdict, a suggested value and split proposals per ticket; changes only after approval. Use to review, challenge or calibrate the estimates of a sprint, epic, backlog, person or list of tickets.
---

# Jira story points review

Read the story points of a set of tickets and say, ticket by ticket, whether
they follow the estimation grid and the rules in
`references/jira-conventions.md`.

**Hard gate:** read-only by default. Never edit a ticket (points, split,
comment) before showing the report and getting an explicit "yes".

## Team setup

Before the first Jira call, load the team's setup from
`${CLAUDE_PLUGIN_DATA}/jira-team.json` or `product/jira-team.json` in the
user's project, as described in `references/team-config.md`. Its values
override the defaults in `references/jira-conventions.md`. If neither file
exists, run the first-use setup described there (one message, defaults
proposed), then continue the request.

## Principles

- **Language:** the report and any Jira comment in English (or the team's
  agreed language).
- **An opinion, not a verdict:** the estimate belongs to the team. Show the
  three-axis reading and propose; the user decides.
- **Relative before absolute:** compare with sibling tickets already
  estimated (same epic, same assignee). Two similar tickets with different
  points are a signal in themselves.
- **Uncertainty pushes up:** a poorly described ticket (no criteria, no
  context) reads as "we know little", so more points, and the first
  recommendation is to describe it better (`jira-user-story`).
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
| `Too vague to estimate` | Not enough description to read the axes: complete it with `jira-user-story` first |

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

Full example in `references/example.md`. Also flag overall signals: load per
person well above usual velocity (if the user gives it), many 8s, many
`Missing` before sprint planning.

### 4. Apply (after "yes")

- Points: edit the story points field on approved tickets; remove points from
  types that carry none.
- Optional comment, if the user wants it:
  `Story points reviewed: 2 → 3 (some known · a few deps · ~2 days).`
- Splits: do not create them here; hand over to `jira-user-story` with the
  proposed sibling stories (titles, points, criteria taken from the original).
- Re-read each edited ticket and show `Key | Before | After | Status`.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Converting points into days.
- Points on epics, sub-tasks or reviews.
- Accepting 13 instead of a split, or splitting one story's points 80/20 between two people.
- Editing a ticket before the report is approved.

When a Jira call fails:

- Story points field not found or refused → read an estimated story to find
  the ID; otherwise list the tickets to update by hand.
- Active sprint not found → ask for the sprint or a list of keys.
- Ticket not readable (permissions) → list it separately, do not estimate it.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `backlog.epics`, `backlog.stories`.
- **Writes:** story points in Jira and optional comments (after approval).
- **Updates in `product.yaml`:** none besides its output under `artifacts.jira-story-points-review` (date, scope, totals before / after).
- **Feeds:** `jira-user-story` (splits and vague tickets), `jira-batch`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Jira delivery (step 3 of 6). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **If stories must be split or clarified:** `jira-user-story`.
- **Default, once the stories are developed:** `jira-uat-tester`.

## References

- `references/jira-conventions.md`: story points grid and team rules (shared by all Jira skills)
- `references/team-config.md`: where the team's setup is stored, first-use questions and JSON schema (shared by all Jira skills)
- `references/template.md`: structure of the review report
- `references/example.md`: worked review of a sprint on a fictional product
- `references/quality-checklist.md`: criteria to check before presenting the report
- `references/sources.md`: established references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
