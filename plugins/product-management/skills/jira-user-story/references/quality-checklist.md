# User story quality checklist (INVEST + team conventions)

## INVEST
- [ ] **Independent:** can be delivered and demoed without another open story,
      or the dependency is linked.
- [ ] **Negotiable:** describes the need and outcome, not the implementation
      (implementation details go in "How").
- [ ] **Valuable:** the "so that" names a real user, business or operational benefit.
- [ ] **Estimable:** the team has enough information to size it.
- [ ] **Small:** one person, at most 8 points; otherwise split into sibling stories.
- [ ] **Testable:** every acceptance criterion is observable and pass/fail.

## Acceptance criteria and tests
- [ ] Given / When / Then, one checkbox per criterion, describing a state reached.
- [ ] Happy path and at least one error or edge case covered.
- [ ] At least one validation test per criterion, with exact prompts or steps.
- [ ] Expected results are observable (text, figure, HTTP code), never "it works".
- [ ] AI behavior (if any) has example inputs and expected / forbidden outputs.
- [ ] Tracking criterion uses the exact journey success event (if any).

## Conventions
- [ ] Duplicate search done and shown.
- [ ] Right type (not a bug, not an epic; technical work = non-functional story).
- [ ] Title follows `[CODE] Layer - Title`; does not start with "As a".
- [ ] Parent epic set; exactly one type label (`SCOPE`, `BUILD` or `RUN`).
- [ ] Priority chosen and justified, consistent with sprint and status.
- [ ] Story points from the grid with the three-axis reading, or left to sprint planning.
- [ ] No invented assignee, sprint, component or contributor.
- [ ] Links point the right way; blocked story goes On Hold with a comment.
