# UAT (worked example)

> Fictional example for "Fieldnote" (product code `FN`), an invented app for
> field maintenance technicians. Names, figures and dates are made up.

## UAT report: FN-43 `[FN] Front - Save a visit report without network`

**Environment / URL:** staging web build, offline mode simulated in the
browser · **Date:** 10/03 · **Tester:** agent, user signed in

| # | Acceptance criterion | Prompt or steps | Expected | Observed | Evidence | Result |
|---|---|---|---|---|---|---|
| AC1 | Save offline | Offline, visit `TEST-001`, fill all fields, "Save" | "Waiting to sync" in My reports | As expected, report listed first | screenshot 1 | Pass |
| AC2 | Mandatory field | Same with "Work done" empty | "Required" under the field, nothing saved | Error shown in a banner at the top, not under the field; nothing saved | screenshot 2 | Fail |
| AC3 | App closed before sync | Save `TEST-003`, close the tab, reopen | Report still listed, identical | No way to force-close the native app in the web build | - | Not testable |
| AC4 | Tracking | Save offline, check analytics debugger | `report_saved_offline` with `report_id` | Event sent with `report_id` | screenshot 3 | Pass |

**Summary:** 2 passed, 1 failed, 1 not testable. **Proposed verdict:** Not
validated. **Transition:** none, status unchanged.

**Proposed comment:**

```
`@Alex Martin` Not validated on staging.

Scenarios tested
- Offline save of TEST-001 → "Waiting to sync", listed first in My reports (OK)
- "Work done" empty → nothing saved, but the error shows in a top banner instead of under the field (KO, AC2)
- Tracking → report_saved_offline sent with report_id (OK)

Not covered
- AC3 (app force-closed): needs an Android test device. Can you share a screen recording from a device?

Screenshots below.
```

**Follow-ups:** none (AC2 is inside the story's scope, so it stays on FN-43).

## Recap

| Ticket | Result | Explanation |
|---|---|---|
| FN-43 | Not validated | Mandatory field error in the wrong place; force-close not testable on web |
