# Jira conventions (shared by the Jira skills)

Default team conventions used by `jira-epic`, `jira-user-story`, `jira-bug`,
`jira-batch`, `jira-story-points-review` and `jira-uat-tester`. The same file
ships in each of these skills so every folder stays self-contained.

**Adapt before use.** These are opinionated defaults. If the team already has
its own rules (labels, title format, priority names, estimation scale), follow
them: the Jira skills save them once in `jira-team.json` (see
`team-config.md`) and those values override this file. Always read the values that really exist in the
target Jira site (issue types, priorities, labels, components, custom field
IDs) before proposing one, and never create a value that requires project
admin rights.

## Hierarchy

Initiative (= the product or project, from assessment to run) › Epic ›
User Story / Bug › Sub-task (optional).

- **Initiative:** one per product or project, for as long as it lives. Its
  phase is read on its epics.
- **Epic:** a focused workstream of several weeks (for example a feature),
  split into user stories. It carries one type label and one phase label.
- **User story:** the unit of delivery. Functional (visible to an end user)
  or non-functional (technical, operational or study work). There are no
  "tasks": technical work is a non-functional story.
- **Bug:** a defect on something that worked, or should have worked.
- **Sub-task:** an execution step of a story or bug, the exception rather
  than the rule.

No orphan tickets: every story and bug has a parent epic; every epic has a
parent initiative. Each initiative in production has a "Run & maintenance"
epic for topics that have no other home. Links ("blocks", "relates to")
never replace the parent.

## Which type? (decision tree)

Ask in this order and stop at the first "yes".

| # | Question | Type | Skill |
|---|---|---|---|
| 0 | A new product or project? | Initiative | `jira-batch` (or by hand) |
| 1 | A defect on something that worked, or should have worked? | Bug | `jira-bug` |
| 2 | A workstream of several weeks that will group several tickets? | Epic (announced in the daily) | `jira-epic` |
| 3 | A result an end user can see or use? | Functional user story | `jira-user-story` |
| 4 | Technical, operational or study work? | Non-functional user story | `jira-user-story` |
| 5 | An execution step of an existing ticket? | Sub-task | `jira-user-story` |

Before creating anything, search for a duplicate (JQL text search on open
tickets). If one exists, comment on it or complete it instead of creating a
new one. A duplicate found after creation gets a "duplicates" link and moves
to Canceled (after approval).

## Title format

All tickets share one format: **`[CODE] Layer - Title`**, then the rule of
their type. Use a plain hyphen ` - ` and write titles in English.

- **CODE:** a short product code, one per initiative (for example `FN` for a
  product called Fieldnote). The initiative itself keeps its name without a
  prefix. Read the code from the parent epic's initiative; for a new
  initiative, ask the user. Never invent a code.
- **Layer** (closed list):

| Layer | For |
|---|---|
| `Front` | User interface, screens, web or mobile app |
| `Back` | API, agent backend, orchestration, integrations |
| `Data` | Semantic model, views, ground truth, evaluation sets, pipelines |
| `Infra` | Environments, cloud, CI/CD, technical security, deployments |
| `Design` | Mockups, UX / UI, design system |
| `Product` | Scoping, workshops, specifications, processes, business rules |
| `Ops` | Run: incidents, support, monitoring, costs, version upgrades |
| `Doc` | Documentation, training, communication |

| Type | Rule after the prefix | Example |
|---|---|---|
| Functional story | The action as the user sees it ("As a… so that…" stays in the description) | `[FN] Front - Save a visit report without network` |
| Non-functional story | Infinitive verb + object + scope (migrate, expose, document, study…) | `[FN] Infra - Migrate the build pipeline to the new CI - batch 1` |
| Sub-task | Verb + concrete step | `[FN] Front - Write the offline save unit tests` |
| Bug | Observed symptom + condition, never the fix | `[FN] Back - Sync returns a 504 after 30 s with more than 20 photos (prod)` |
| Epic | Workstream name, a noun phrase with no verb; layer only if the epic covers a single one | `[FN] Offline reporting`, `[FN] Front - Photo capture` |

Reject and rephrase: a title without a code or with a layer outside the list,
a title that starts with "As a", a vague title ("Update", "Work on…"), a
story title that describes a bug (use `jira-bug`). Project-specific labels
that only repeat the product name are replaced by the code: do not add them,
and offer to remove them when renaming a ticket.

## Story type label

One and only one label per story, in capitals, describing what the story
does, independently of its epic's phase.

| Label | Definition | Examples | Deliverable |
|---|---|---|---|
| `SCOPE` | Understand, frame, decide: the work before building | Workshop, interview, spec, mockup, study, data analysis, ground truth | A decision, a document, a spec |
| `BUILD` | Build or evolve the product | Development, integration, tests, evaluation, release of a new capability | A product increment |
| `RUN` | Keep what already runs in production running | Incident, user support, monitoring, costs, version upgrade, deprecated model update | A service that keeps running |

`SCOPING` is an epic phase, not a story type: never put a phase label on a
story.

## Epic labels

One **type** label (nature of the final deliverable) and one **phase** label
per epic.

| Type | Definition | Typical content |
|---|---|---|
| `FUNCTIONAL` | A capability or guideline visible to end users or the business | Journeys, features, functional description, mockups, business rules |
| `PROCESS` | Not visible to end users: speeds up or automates part of a process | Target (to-be) process, business rules; process steps become the stories |
| `TECHNICAL` | The product's technical foundation and architecture choices | Architecture, infra, environments, integrations, APIs, security, CI/CD, performance |
| `DATA` | A data capability serving a feature or a process | Semantic model, glossary, ground truth, evaluation sets, data access views |

| Phase | Role | Key question |
|---|---|---|
| `ASSESSMENT` | Assess value, tech and data feasibility, responsible-AI pre-assessment | Is it worth it, and feasible? |
| `SCOPING` | Frame scope, target process, data, success criteria | What do we build, and how will we know it works? |
| `PROTOTYPE` | Optional. Prove feasibility on a reduced scope | Does it work small? |
| `BUILD` | Build and evaluate until release | Does the product meet its success criteria? |
| `SCALE` | Extend to new users, countries, use cases; industrialize | Does it hold at scale? |
| `RUN` | Operate in production: support, incidents, monitoring, costs | Does it run well in production? |

`SCOPING` (epic phase) is not `SCOPE` (story type). `BUILD` and `RUN` exist
at both levels with different meanings. When a data access view or API could
be `DATA` or `TECHNICAL`, propose the dominant one and flag it for the user.

## Priority grid

Shared by every ticket type. **No ticket stays Low by default:** priority is
a choice, justified in a few words in the recap.

| Priority | Meaning | Expected reaction |
|---|---|---|
| Urgent | Production down, data leak, dated commitment that cannot be met | Interrupt current work; alert the team directly in parallel |
| Highest | Blocks someone or a milestone of the current sprint | Take it in the current sprint |
| High | Needed for the next milestone | Top candidate for the next sprint |
| Low | Useful, not dated | Backlog, prioritized in refinement |
| Lowest | Comfort, nice-to-have | Reviewed every quarter; closed if nobody defends it |

Use the site's exact priority names. If the site offers values outside the
grid (`Medium`, `P1`…`P4`), do not use them without the user's agreement.

**Consistency rules** (at creation and in reviews):

| Situation | Expected priority |
|---|---|
| Ticket in the current sprint, or in progress / in test | At least High (Low is inconsistent: it was committed) |
| Ticket that blocks a person or milestone of the current sprint | Highest, naming who or what is blocked |
| Out of sprint, useful, no date | Low, kept deliberately (say "deliberate"), or Lowest if comfort |
| Active epic with open High / Highest stories | Not below its highest active story |
| Follow-up copy of a ticket from another project | Grid value, and flag any gap with the source ticket's priority |

A bug is not Highest by default either. Closed or canceled tickets are never
reprioritized.

## Story points grid

Allowed values: **1 · 2 · 3 · 5 · 8**. 8 is the cap. Read the three axes and
take the column that fits best; **if several columns fit, take the higher
one**. The grid calibrates; never convert points into days.

| SP | What we know about the task | Dependencies | Effort |
|---|---|---|---|
| 1 | Everything | None | Under 2 hours |
| 2 | Almost everything | Almost none | Half a day |
| 3 | Some of it | A few | Up to two days |
| 5 | Almost nothing | Several | A few days |
| 8 | Nothing | Many | About a week → split if possible |
| 13 | Nothing | Unknown | More than a week → **not allowed: split into sibling stories** |

- Estimate the user story (and the bug, if the team decides so); never the
  epic, the initiative or the sub-task. A review earns no points.
- One story = one person (~80 % of the work) = at most 8 points. No 80/20
  split of points between two people. Sub-tasks never make an oversized story
  fit.
- Show the reading in the recap, for example
  `3 (proposed: some known · a few deps · ~2 days)`, and compare with sibling
  stories already estimated.
- If the team needs to discuss it, write `to set in sprint planning`.
- Some sites have several story points fields. Use the one that is editable
  on stories and filled on sibling stories; find its ID from the issue's edit
  metadata, never guess it.

## When to fill each field

| When | Fields | Rule |
|---|---|---|
| Always, at creation | Type, title, description, parent, priority, type label (and phase label for an epic, assignee for an epic) | Blocking: do not ask for the "yes" while one is missing |
| At creation if known, otherwise in sprint planning | Assignee, story points, sprint, component (team), contributors | Propose a value; if unknown, write `to set in sprint planning` and leave it empty. Never an invented value |
| Only if it adds value | Due date on a story (real deadline only: demo, commitment, dated dependency), links, other labels | Not by default. Never put dates on an epic |

- **Component** carries the team that does the work. Use existing values
  only; never create one (admin rights): if missing, say who can add it.
- **Contributors** (a people field, if the site has one): people besides the
  assignee, inferred only from evidence (assignees of linked tickets, people
  named in the description or comments). Never the assignee; never guessed.
- **Assignee:** resolve the account ID; if several accounts match, let the
  user choose. Never assign at random.

## Links

The parent says where a ticket lives; links say how it depends on others.

| Link | When | Effect |
|---|---|---|
| blocks / is blocked by | A cannot finish until B is done | The blocked ticket goes On Hold, with a comment: why, and who can unblock |
| relates to | Same topic, useful context, no delivery dependency | Navigation only |
| duplicates / is duplicated by | Duplicate found after creation | The duplicate goes to Canceled, linked to the original |
| discovered while testing | Bug found while testing another ticket | The bug points to the tested ticket |

With the REST API, for "A blocks B", `inwardIssue` = A and `outwardIssue` = B.
Always re-read the links after creation and fix them if reversed.

In reviews, flag two inconsistencies with a comment (why, who unblocks),
without changing the status without approval: a ticket On Hold whose blockers
are all closed, and a ticket "is blocked by" an open ticket without being On
Hold.

## Ticket hygiene

- Canceled tickets are not counted: leave them alone. Closed tickets count,
  but there is no need to revisit them.
- When a story closes, each open sub-task is closed, moved or canceled.
- Every sprint ticket is estimated and assigned after sprint planning. A
  leftover from a finished sprint goes to the current sprint or explicitly
  back to the backlog, then gets estimated.
- Any scope added to or removed from the current sprint is announced in the
  daily.
- Ticket references in descriptions are clickable links
  (`[FN-42](https://<site>.atlassian.net/browse/FN-42)`), never bare keys.
- Write descriptions in Markdown, ticket content in English (or the team's
  agreed language), and never create or edit without an explicit "yes".
