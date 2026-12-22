---
name: jira-ticket
description: Create, update or convert Jira epics, user stories, sub-tasks and bugs, one at a time or in bulk, with the team's conventions, a duplicate check and approval before writing. Use to write a ticket, log a bug, open an epic, or turn notes, a PRD, a list or a file into a backlog. To audit or re-estimate existing tickets use jira-review.
---

# Jira ticket

Write Jira tickets through a natural exchange, following the team
conventions in `references/jira-conventions.md`.

**Hard gate:** never create or edit a ticket before showing a recap and
getting an explicit "yes".

## Team setup

Before the first Jira call, load the team's setup from
`${CLAUDE_PLUGIN_DATA}/jira-team.json` or `product/jira-team.json` in the
user's project, as described in `references/team-config.md`. Its values
override the defaults in `references/jira-conventions.md`. If neither file
exists, run the first-use setup described there (one message, defaults
proposed), then continue the request.

## Step 1: which type?

Use the decision tree in `references/jira-conventions.md`, then read
**only** the rules file of the type you need:

| The request is | Type | Rules and template | Example |
|---|---|---|---|
| A workstream of several weeks | Epic | `references/epic.md` | `references/epic-example.md` |
| A result a user can see, or technical, operational or study work | User story (functional or non-functional) | `references/story.md` | `references/story-example.md` |
| An execution step of an existing ticket | Sub-task | `references/story.md` | `references/story-example.md` |
| A defect on something that worked, or should have worked | Bug | `references/bug.md` | `references/bug-example.md` |
| A list, a file, notes with several topics, a new initiative | Batch | `references/batch.md`, plus the rules of each type in it | `references/batch-example.md` |

There are no "tasks": technical work is a non-functional story. If the type
is unclear, ask one question with your recommendation.

## Step 2: does it already exist?

Search open tickets before writing, for example
`project = <KEY> AND statusCategory != Done AND text ~ "<keywords>"`, plus
the children of the likely parent. If a ticket already covers the topic,
offer to comment on it or complete it instead of creating a new one.

## Step 3: should it be built?

For a story or an epic that adds something new, stop at the first "yes":

1. **Drop:** does nobody lose anything if we skip it? Say so and suggest dropping it.
2. **Reuse:** does the product, or a ticket in progress, already cover it? Link it.
3. **Configure:** does a setting or an existing tool do the job? Write that smaller story.
4. **Build:** write the smallest story that delivers the outcome.

Give the result in one line of the recap. It is advice: the user decides.
Skip this step for bugs, and for requirements a PRD has already checked.

## Step 4: write, recap, create

- **Language:** ticket content and the recap in English (or the team's
  agreed language).
- **Natural dialogue:** do not ask again for what the user gave. Group the
  missing questions in one message, with options when possible.
- **Challenge the content:** when the scope is unclear, propose 2-3
  approaches with pros and cons, and lead with your recommendation.
- **Never invent** an assignee, sprint, figure or date. Mark deduced values
  `(proposed)` and the rest `to set in sprint planning`.
- **Several tickets at once:** one grouped recap, one approval.
- Show the recap of the type's rules file, wait for the "yes", create, then
  re-read each ticket and fix any field that was not taken.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

All types:

- Custom field IDs (Sprint, Story points) guessed instead of read from the edit metadata.
- Priority left at Low by default, or Highest without a reason.
- Reversed links: with the REST API, for "A blocks B", `inwardIssue` = A and `outwardIssue` = B. Re-read the links after creation.
- Assigning a sprint, changing a status or canceling without the user's explicit decision.

Epics:

- A title with a verb: an epic is a noun phrase.
- Story points or dates on an epic, or an epic without a parent initiative.
- `SCOPING` (epic phase) confused with `SCOPE` (story label), or two type or phase labels.

Stories:

- Sub-tasks used to make an oversized story fit. Above 8 points, split into sibling stories.
- Validation tests that paraphrase the prompt ("ask about sales") instead of giving the exact text.

Bugs:

- A title that describes the fix or a guessed cause instead of the observed symptom.
- The "discovered while testing" link forgotten when the bug comes from UAT.

When a Jira call fails:

- Project not found → list available projects, propose the closest.
- Issue type missing → look for the localized name ("Épopée", "Anomalie"), otherwise report it.
- Parent or link refused → create without it, link after; otherwise ask for a
  manual link and say clearly the ticket breaks the rule until it has one.
- Priority or type label refused → check the exact name on an existing ticket
  and retry, otherwise ask the user to set it in Jira.
- Sprint or story points rejected → check the field ID and format (numeric
  sprint ID, number for points), retry, otherwise name the field left to fill.
- Assignee or contributor not found → propose the closest accounts; never
  assign at random.
- Component missing → never create it; say who can (project admin).
- Do not use `notifyUsers=false`: it needs admin rights and fails the call.
- Cancel refused with "Resolution is mandatory" → read the resolutions allowed
  by the transition and pick an abandon / obsolete value. If there is no
  transition to Canceled, do not force it. Comment only **after** it succeeds.

## Excuses to refuse

Reasons that sound sensible for skipping a step, and the answer to give.

| Excuse | Answer |
|---|---|
| "It's a small ticket, no need for acceptance criteria." | Then one criterion is enough, but it must be checkable. Without it nobody can say it is done. |
| "The tests can be written after development." | They are what the developer builds against and what `jira-uat-tester` runs. Write them now. |
| "I searched quickly, there is no duplicate." | Show the search terms in the recap, so the user can judge. |
| "The user is in a hurry, I'll skip the recap." | The recap takes seconds; a wrong ticket is seen by the whole team. The gate stays. |
| "It's 13 points but it can't be split." | Split by scenario, data type or environment. If it still cannot, the scope is unclear: write a study story first. |

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `stage`, `requirements`, `use_cases`, `journeys`, `personas`, `metrics`, `roadmap`, `backlog`, `prototype`.
- **Writes:** Jira tickets (after approval).
- **Updates in `product.yaml`:** `backlog.epics` (key, title, requirement IDs), `backlog.stories` (key, epic, requirement IDs, status) and `backlog.bugs` (key, epic, tested story, status); and adds its output under `artifacts.jira-ticket`.
- **Feeds:** `jira-review`, `jira-uat-tester`, `figma-screen-builder`, `release-notes`.

- **Epics:** propose one epic per journey or per group of use cases. Add a
  line `Product: J1, UC1 · KPIs: K1, K2` and the design links when known.
- **Stories that implement a journey step:** add the criterion
  `- [ ] Tracking: event <success_event> is emitted when ...` with the event
  name exactly as in `journeys[].success_event`, and cite the KPI IDs. Never
  invent an event; if the journey has none, flag it in the recap.
- **Bugs from `jira-uat-tester`:** hand back to it when done.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Jira delivery (step 1 of 5, then step 4 for bugs). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **After an epic:** `jira-ticket` again, to write the stories of the planned breakdown.
- **Default, after stories:** `jira-review` to challenge the estimates before sprint planning.
- **If screens are missing:** `figma-screen-builder` (`design` plugin).
- **Once the stories are developed, or the bug is fixed:** `jira-uat-tester`.

## References

- `references/epic.md`, `references/story.md`, `references/bug.md`, `references/batch.md`: rules, recap and template per type; read only the one you need
- `references/epic-example.md`, `references/story-example.md`, `references/bug-example.md`, `references/batch-example.md`: worked examples on a fictional product
- `references/jira-conventions.md`: hierarchy, type decision tree, title format, labels, priority and story points grids, links (shared by all Jira skills)
- `references/team-config.md`: where the team's setup is stored, first-use questions and JSON schema (shared by all Jira skills)
- `references/quality-checklist.md`: criteria per type, to check before presenting the recap
- `references/sources.md`: established frameworks behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
