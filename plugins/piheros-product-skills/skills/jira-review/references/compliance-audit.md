# Compliance audit

When the user asks to check, clean up or bring tickets into line:

1. **Scope:** by default the user's open tickets (`assignee = currentUser()`,
   and for epics also `reporter = currentUser()`). If the user gives keys,
   handle **only** those keys; never touch other people's tickets. Exclude
   canceled tickets; closed ones only if asked.
2. **Checks** (adapt the canceled status name to the site):
   - Stories without a type label:
     `issuetype = Story AND statusCategory != Done AND (labels is EMPTY OR labels not in (SCOPE, BUILD, RUN))`;
     also check ticket by ticket for **several** type labels (JQL cannot).
   - Stories and bugs without parent: `... AND parent is EMPTY`.
   - Priority missing; Low to reconfirm (ask, it is not an error);
     inconsistent priorities: see `references/priority-review.md`.
   - Story points off-rule: above 8, values outside 1-2-3-5-8, points on
     epics or sub-tasks. For a full estimate review, use
     `references/story-points.md`.
   - Open tickets of type Task: convert to a non-functional story (or bug).
   - Titles off `[CODE] Layer - Title`: propose the new title (code from the
     initiative, layer from the content, old prefixes or suffixes removed)
     and the removal of product-name labels. Never rename an initiative;
     unknown code → ask.
   - Empty component: propose from the epic and siblings (existing values
     only; if the list is empty, say so and point to a project admin).
   - Contributors: propose only people proven by linked tickets or named in
     the description.
   - Blocked links: On Hold with all blockers closed, or "is blocked by" an
     open ticket without being On Hold → comment (why, who unblocks), status
     unchanged without approval.
   - Epics: assignee, priority, type and phase labels, parent initiative.
   - Current sprint tickets with no assignee or no points.
   - Canceled or closed epic with open children: propose an active epic for
     the children.
   - Stale tickets (old, no activity, no assignee or description): propose to
     cancel them as a batch with an "obsolete" comment, only after approval.
   - Sprint leftovers:
     `sprint in closedSprints() AND sprint not in openSprints() AND statusCategory != Done`
     → current sprint or backlog? Always let the user choose.
   - Do not comment on sprint names; only sprint membership matters.
3. **Gap table** grouped by rule (`Key | Type | Status | Missing | Proposed fix`),
   values inferred from the ticket, its epic and siblings, marked
   `(proposed)`. Example below.
4. **After the "yes":** edit ticket by ticket (add labels without
   overwriting, parent, sprint, points, assignee), re-read each one and show
   `Key | Fixed | Still missing`, with the reason for anything not fixed.

## Example

> Fictional example for "Fieldnote" (product code `FN`).

| Key | Type | Status | Missing | Proposed fix |
|---|---|---|---|---|
| FN-52 | Story | To Do | Type label | BUILD (proposed) |
| FN-53 | Story | In Progress | Epic; priority Low in current sprint | FN-12 Offline reporting · High (proposed) |
| FN-30 | Epic | In Progress | Phase label | RUN (proposed) |
| FN-38 | Story | To Do | Sprint 11 leftover, no SP | Sprint 12 or backlog? · 2 SP (proposed) |
| FN-40 | Task | To Do | Wrong type, title off-format | Story `[FN] Infra - Rotate the API keys of the sync service` (NF, RUN) |
| FN-41 | Story | On Hold | Blocker FN-39 is closed | Comment: can restart; status unchanged |

**Apply these fixes? (yes / edit / no)**
