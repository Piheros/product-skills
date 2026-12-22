# Routing and handoffs (worked example)

> Fictional example for "Fieldnote", an invented app for field maintenance
> technicians. Names, figures and dates are made up.

## 1. One skill fits

**User:** Technicians lose their visit notes when there is no network in
basements. Write the story for saving a report offline.

**Claude:** Using `jira-ticket` to write the offline-save story.

*(The skill runs: duplicate search, parent epic "Offline mode", recap,
creation after the user's yes: FN-142.)*

**Claude, at the end:** Next step (Jira delivery, step 2 of 5):
`jira-review` to challenge FN-142's 5 points against the other
stories of the epic. Go?

## 2. One skill, two modes

**User:** Can you look at how other field-service apps handle offline mode?

**Claude:** Using `competitive-analysis` in feature mode, because you asked
about one feature: how 4-6 competitors implement offline mode, screen by
screen.

## 3. A workflow fits

**User:** I have the PRD for offline reports. Get me to a sprint-ready
backlog.

**Claude:** Plan (Jira delivery), one step at a time, with your OK between
steps:

1. `jira-ticket`: epic "Offline mode" with scope and planned breakdown
2. `jira-ticket`: one story per Must requirement (R1-R4)
3. `jira-review`: estimates challenged before sprint planning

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

## 6. Two skills fit

**User:** The boss wants a chatbot for technicians. Can you write it up?

**Claude:** This could be `brd` in challenge mode (six questions to check the
need first) or `prd` (the requirements straight away). I recommend `brd`
because nothing shows the need yet. Which one?
