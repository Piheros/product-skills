# Bug rules

Read with `SKILL.md`, which holds the approval gate and the shared steps.

## Principles

- **Is it really a bug?** A defect on something that worked, or should have
  worked. A new capability, an evolution or technical work is a story
  (`references/story.md`); a workstream is an epic (`references/epic.md`).
- **Factual:** the symptom, the environment and the exact error message.
  Never guess a cause or a fix in the title.
- **Not fixed inside the ticket under test:** a bug found while testing
  another ticket gets its own ticket, linked "discovered while testing".

## Rules

- **Parent mandatory:** a bug belongs to an epic, like a story. If no epic
  fits, use the initiative's "Run & maintenance" epic (propose it, or offer
  to create it with `references/epic.md`).
- **Priority decided at creation** from the grid and the impact (who is
  affected, how often, is there a workaround?), justified in a few words.
  Not Highest by default, never Low by default. A bug in the current sprint
  or being fixed is not Low. For a copy of a bug from another project, flag
  any gap with the source priority.
- **Title:** `[CODE] Layer - <observed symptom> <condition>` (where, when, for
  whom). "Fix…" or "Repair…" at the start is already a solution: rephrase as
  an observation.
- **Story points and type label are optional on bugs** unless the team has
  decided otherwise: propose them (grid; `RUN` if the product is in
  production, otherwise `BUILD`) and say they are optional in the recap. Do
  not block creation if they are missing.
- Assignee and sprint at creation if known, otherwise
  `to set in sprint planning`. Component and contributors: same rules as
  stories (for a UAT bug, the assignee of the tested ticket is a good
  contributor candidate).
- **Sub-tasks** allowed (parent = the bug), without points; closed, moved or
  canceled when the bug closes.

| Avoid | Prefer |
|---|---|
| `Fix the sync timeout` | `[FN] Back - Sync returns a 504 after 30 s with more than 20 photos (prod)` |
| `Photo bug` | `[FN] Front - Photo thumbnails stay grey after an offline save (Android 14)` |
| `Repair CSV export` | `[FN] Front - Visit export downloads an empty file above 10,000 rows` |

## Description

Follow the template below: Environment, Reproduction, Observed,
Expected and impact, Useful links. If information is missing (steps, exact
message, time), ask; if the user does not have it, write
`Unknown - to complete` rather than invent.

## Jira context

```
1. Accessible Atlassian resources → cloudId
2. Visible projects → project and the exact Bug type name (localized: "Bogue", "Anomalie")
3. Duplicate search on open bugs
4. Parent epic: the epic of the affected feature, or the initiative's
   "Run & maintenance" epic (JQL issuetype = Epic AND summary ~ "Run")
5. Tested ticket (if found during UAT): read it to link it
6. Priority values of the site; Sprint / Story points field IDs if needed
```

## Recap

```
## Summary

**Project:** FN | **Epic:** FN-30 Run & maintenance | **Duplicate check:** none found

| Title | Priority | Assignee | Sprint | SP / label (optional) |
|---|---|---|---|---|
| [FN] Back - Sync returns a 504 after 30 s with more than 20 photos (prod) | Highest - technicians hit it daily, partial workaround | to set in sprint planning | to set in sprint planning | 3 · RUN (proposed) |

**Description:** Environment / Reproduction / Observed / Expected and impact / Useful links (shown in full)
**Links:** discovered while testing → FN-44

**Create? (yes/no)**
```

Do not ask for the "yes" while the title describes a fix, the parent epic or
the priority is missing, or Observed is empty.

## Create and verify

Create with the site's Bug type, parent, priority, Markdown description, and
only if approved: assignee, sprint, story points, labels. Add the
"discovered while testing" link: read the site's link types (there may be
several variants; take the one whose label on the bug side is "discovered
while testing"; fall back to "relates to" and say so). If no link tool is
available, cite the ticket in Useful links and ask for a manual link.
Re-read the ticket and fix any field that was not taken. Then show:

```
Bug created: [FN-81](https://<site>.atlassian.net/browse/FN-81) Sync returns a 504 after 30 s with more than 20 photos (prod) · Epic FN-30 · Highest
```

If the priority is Urgent, remind the user to alert the team directly too.

## Bringing existing bugs into line

For keys given by the user: read each bug, rewrite the title as an
observation and the description to the template, propose the epic and
priority if missing or Low by default, keep existing information. Before /
after recap, "yes", then edit.

## Template

**Title:** `[CODE] Layer - <observed symptom> <condition>` (where, when, for
whom). Never the fix.

```markdown
## Environment
[Prod / pre-prod / dev - version, date and time of the observation,
component, device or browser]

## Reproduction
1. [step]
2. [step]
3. [step]

## Observed
[What happens, factually: the exact error message, HTTP code, screenshot reference]

## Expected and impact
**Expected:** [what should happen]
**Impact:** [who is affected, how often, workaround and its cost]

## Useful links
- [Logs, screenshot, payload, tested ticket ("discovered while testing")]
```

Unknown information: `Unknown - to complete`, never invented.

### Jira fields

| Field | Rule |
|---|---|
| Parent | The epic of the affected feature, or "Run & maintenance" |
| Priority | From the grid and the impact, justified; not Highest or Low by default |
| Link | "discovered while testing" → tested ticket, when found during testing |
| Story points, type label | Optional unless the team decided otherwise |
| Assignee, sprint | If known, otherwise `to set in sprint planning` |
