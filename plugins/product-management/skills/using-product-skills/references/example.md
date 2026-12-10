# Routing and handoffs (worked example)

> Fictional example for "Fieldnote", an invented app for field maintenance
> technicians. Names, figures and dates are made up.

## 1. One skill fits

**User:** Technicians lose their visit notes when there is no network in
basements. Write the story for saving a report offline.

**Claude:** Using `jira-user-story` to write the offline-save story.

*(The skill runs: duplicate search, parent epic "Offline mode", recap,
creation after the user's yes: FN-142.)*

**Claude, at the end:** Next step (Jira delivery, step 3 of 6):
`jira-story-points-review` to challenge FN-142's 5 points against the other
stories of the epic. Go?

## 2. Two skills fit

**User:** Can you look at how other field-service apps handle offline mode?

**Claude:** This could be `competitive-analysis` (the whole market and
Fieldnote's positioning) or `feature-benchmark` (how 4-6 competitors
implement offline mode, screen by screen). I recommend `feature-benchmark`
because you asked about one feature. Which one?

## 3. A workflow fits

**User:** I have the PRD for offline reports. Get me to a sprint-ready
backlog.

**Claude:** Plan (Jira delivery), one step at a time, with your OK between
steps:

1. `jira-epic`: epic "Offline mode" with scope and planned breakdown
2. `jira-user-story`: one story per Must requirement (R1-R4)
3. `jira-story-points-review`: estimates challenged before sprint planning

Already available: `prd-offline-reports.md` (R1-R6), personas P1-P2.
Start with step 1?

## 4. A plugin is missing

**User:** Turn the PRD into screens.

**Claude:** That is `figma-screen-builder`, in the `design` plugin, which is
not installed (`/plugin install design@product-skills`). Without it, I can
list the screens and states each requirement needs, as input for your
designer. Want that list?

## 5. Not product work

**User:** Rename the `sync.ts` helpers to camelCase.

**Claude:** *(Does the refactor. No skill is mentioned.)*
