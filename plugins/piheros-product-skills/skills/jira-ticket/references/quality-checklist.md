# Jira ticket quality checklist

Run the section of the ticket type; for a batch, run "Batch" plus each type.

## Epic

### Content
- [ ] It is a workstream of several weeks, not a single story or a bug.
- [ ] Title is `[CODE] <noun phrase>` with no verb; layer only if single-layer.
- [ ] Stake states the value and links the evidence.
- [ ] Goal is one sentence; KPI and target when known.
- [ ] Scope in and out are explicit, with links for what is out.
- [ ] Planned breakdown lists 3 to 6 stories.
- [ ] Done when criteria are verifiable and demoable.
- [ ] Sized to be delivered in weeks, not quarters (or split).

### Fields
- [ ] Parent initiative set.
- [ ] Assignee set (account resolved, not guessed).
- [ ] Priority chosen, justified, not below its highest open story.
- [ ] Exactly one type label and one phase label, in capitals.
- [ ] No story points and no dates on the epic.
- [ ] Duplicate check done against existing epics.

## User story (INVEST + team conventions)

### INVEST
- [ ] **Independent:** can be delivered and demoed without another open story,
      or the dependency is linked.
- [ ] **Negotiable:** describes the need and outcome, not the implementation
      (implementation details go in "How").
- [ ] **Valuable:** the "so that" names a real user, business or operational benefit.
- [ ] **Estimable:** the team has enough information to size it.
- [ ] **Small:** one person, at most 8 points; otherwise split into sibling stories.
- [ ] **Testable:** every acceptance criterion is observable, with a clear pass or fail.

### Acceptance criteria and tests
- [ ] Given / When / Then, one checkbox per criterion, describing a state reached.
- [ ] Happy path and at least one error or edge case covered.
- [ ] At least one validation test per criterion, with exact prompts or steps.
- [ ] Expected results are observable (text, figure, HTTP code), never "it works".
- [ ] AI behavior (if any) has example inputs and expected / forbidden outputs.
- [ ] Tracking criterion uses the exact journey success event (if any).

### Conventions
- [ ] Duplicate search done and shown.
- [ ] Right type (not a bug, not an epic; technical work = non-functional story).
- [ ] Title follows `[CODE] Layer - Title`; does not start with "As a".
- [ ] Parent epic set; exactly one type label (`SCOPE`, `BUILD` or `RUN`).
- [ ] Priority chosen and justified, consistent with sprint and status.
- [ ] Story points from the grid with the three-axis reading, or left to sprint planning.
- [ ] No invented assignee, sprint, component or contributor.
- [ ] Links point the right way; blocked story goes On Hold with a comment.

## Bug

- [ ] It is a defect (worked, or should have worked), not an evolution.
- [ ] Duplicate search done on open bugs and shown.
- [ ] Title = `[CODE] Layer - ` + observed symptom + condition; no "Fix" or cause.
- [ ] Environment names the version, date / time and component.
- [ ] Reproduction steps are numbered and repeatable.
- [ ] Observed quotes the exact message or code; no interpretation.
- [ ] Expected and impact (who, how often, workaround) are filled.
- [ ] Unknown information is marked `Unknown - to complete`, not invented.
- [ ] Parent epic set (or "Run & maintenance").
- [ ] Priority chosen from impact and justified; not Highest or Low by default.
- [ ] "discovered while testing" link to the tested ticket when relevant.
- [ ] Story points and type label marked optional unless the team decided otherwise.

## Batch

### Before the recap
- [ ] Project metadata (types, hierarchy, fields, priorities) read first.
- [ ] Each item typed with the decision tree; tasks converted and flagged.
- [ ] Duplicates searched; covered items become comments.
- [ ] Every ticket has a parent and a chosen priority.
- [ ] Stories: exactly one type label, at most 8 points, title `[CODE] Layer - Title`.
- [ ] Epics: initiative, assignee, one type and one phase label, no points or dates.
- [ ] Bugs: symptom title, parent epic, priority from impact.
- [ ] Sub-tasks: no points.
- [ ] Sprint end date confirmed by the user; sprint candidates proposed, not assigned.
- [ ] Missing values asked in one message, never invented.

### Execution
- [ ] The whole recap approved before any write.
- [ ] Parents created before children; links checked for direction.
- [ ] Each ticket re-read; failures, skipped items and partial changes reported.
