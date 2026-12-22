---
name: jira-review
description: "Review existing Jira tickets and propose fixes, applied only after approval: story point estimates, compliance with the team's conventions, or priority consistency. Use to challenge or calibrate estimates, audit or clean up a backlog, or review the priorities of a sprint, epic, person or list of tickets. To write tickets use jira-ticket."
---

# Jira review

Read a set of existing tickets, compare them with the team conventions in
`references/jira-conventions.md`, and propose fixes.

**Hard gate:** read-only by default. Never edit a ticket (points, priority,
labels, comment) before showing the report and getting an explicit "yes".

## Team setup

Before the first Jira call, load the team's setup from
`${CLAUDE_PLUGIN_DATA}/jira-team.json` or `product/jira-team.json` in the
user's project, as described in `references/team-config.md`. Its values
override the defaults in `references/jira-conventions.md`. If neither file
exists, run the first-use setup described there (one message, defaults
proposed), then continue the request.

## Pick the review

Read **only** the file of the review requested:

| The user wants to | Review | Rules and report |
|---|---|---|
| Challenge, calibrate or fill in estimates | Story points | `references/story-points.md` |
| Check, clean up or bring tickets into line | Compliance audit | `references/compliance-audit.md` |
| Harmonize or fix priorities | Priority review | `references/priority-review.md` |

For a general request ("is the sprint ready?"), run the compliance audit
first, then the story points review, and present one report.

## Shared steps

1. **Scope:** state it (sprint, epic, person, keys). Exclude canceled
   tickets; include closed ones only if asked.
2. **Collect:** read the fields, links, comments and sibling tickets. Read
   custom field IDs from the edit metadata, never guess them.
3. **Report:** current value, proposed value and the reason with its
   evidence. Mark deduced values `(proposed)`.
4. **Apply:** only the approved lines, ticket by ticket, without overwriting
   other labels or fields. Re-read each one and show before and after.

Write the report in English (or the team's agreed language). It is an
opinion: the team owns its estimates and the user decides.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Touching tickets outside the agreed scope, including other people's tickets.
- Editing a ticket before the report is approved.
- Converting points into days.
- Points on epics, sub-tasks or reviews.
- Accepting 13 instead of a split, or splitting one story's points 80/20 between two people.
- A priority review that also changes a sprint, status, link or label.
- Comments on sprint names: only sprint membership matters.

When a Jira call fails:

- Story points field not found or refused → read an estimated story to find
  the ID; otherwise list the tickets to update by hand.
- Active sprint not found → ask for the sprint or a list of keys.
- Ticket not readable (permissions) → list it separately, do not review it.
- Cancel refused with "Resolution is mandatory" → read the resolutions
  allowed by the transition and pick an abandon / obsolete value.
- No transition to Canceled from the current status → do not force it;
  propose an intermediate status, only with the user's agreement.
- Post the cancellation comment **after** the transition succeeds, never
  before.

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `backlog.epics`, `backlog.stories`, `backlog.bugs`.
- **Writes:** approved fixes in Jira and optional comments.
- **Updates in `product.yaml`:** none besides its output under `artifacts.jira-review` (date, review, scope, totals before / after).
- **Feeds:** `jira-ticket` (splits and vague tickets), `jira-uat-tester`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Jira delivery (step 2 of 5). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **If stories must be split or clarified:** `jira-ticket`.
- **Default, once the stories are developed:** `jira-uat-tester`.

## References

- `references/story-points.md`: how to read the estimation grid, verdicts and report template
- `references/story-points-example.md`: worked review of a sprint on a fictional product
- `references/compliance-audit.md`: checks, gap table and example
- `references/priority-review.md`: consistency rules and report
- `references/jira-conventions.md`: hierarchy, type decision tree, title format, labels, priority and story points grids, links (shared by all Jira skills)
- `references/team-config.md`: where the team's setup is stored, first-use questions and JSON schema (shared by all Jira skills)
- `references/quality-checklist.md`: criteria to check before presenting the report
- `references/sources.md`: established references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
