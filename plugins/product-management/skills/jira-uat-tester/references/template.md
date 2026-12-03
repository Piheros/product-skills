# UAT report and Jira comment

## UAT report: <issue key and title>

**Environment / URL:** ... · **Date:** ... · **Tester:** agent, user signed in

| # | Acceptance criterion | Prompt or steps | Expected | Observed (with figures) | Evidence | Result |
|---|---|---|---|---|---|---|
| AC1 | | | | | screenshot ref | Pass / Fail / Not testable |

**Summary:** X passed, Y failed, Z not testable.

**Proposed verdict:** Validated / Not validated / Validated with minor points.

**Proposed transition:** Closed (resolution Done) only if all required
criteria pass; otherwise none.

**Follow-ups:** bugs (`jira-bug`, "discovered while testing") and stories
(`jira-user-story`) to create.

## Jira comment (after approval)

```
@<assignee> <one-line verdict: Validated on <env> / Not validated on <env>>

Scenarios tested
- <prompt or steps> → <what was seen, figures>
- ...

Minor points (non-blocking)
- ...

Not covered
- <criterion> - <why: missing data, fixture, device>

Screenshots below.
```

## Recap for the user (in their language)

| Ticket | Validated / Not validated | Explanation |
|---|---|---|
