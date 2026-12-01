# User story (worked example)

> Fictional example for "Fieldnote", an invented app for field technicians.

**Title:** Save a visit report without network

## Story

As a **field technician (`P1`)**,
I want **to complete and save my visit report when I have no network**,
so that **I don't lose my notes or re-type them at the end of the day**.

## Context

Implements PRD requirement `R1` (Offline visit reports). Journey `J2`
"Close a visit". Parent epic: Offline mode.

## Acceptance criteria

```gherkin
Scenario: Save a report offline
  Given I am on a visit with no network
  When I fill the mandatory fields and tap "Save"
  Then the report is stored on my device
  And it appears in "My reports" with the status "Waiting to sync"

Scenario: Mandatory fields missing
  Given I am offline and the "Work done" field is empty
  When I tap "Save"
  Then the report is not saved
  And the "Work done" field shows "Required"

Scenario: App closed before sync
  Given a report is "Waiting to sync"
  When I force-close and reopen the app
  Then the report is still listed with the same content
```

## Validation scenarios

| # | Steps | Test data | Expected result |
|---|---|---|---|
| 1 | Airplane mode on, create report, fill all fields, save | Visit #TEST-001 | Status "Waiting to sync" in My reports |
| 2 | Same with "Work done" empty | Visit #TEST-002 | Error under the field, nothing saved |
| 3 | Save offline, kill app, reopen | Visit #TEST-003 | Report still present, content identical |
| 4 | Save 50 reports offline | Script | All 50 listed; the 51st shows a storage warning |

## Out of scope

Automatic sync when the network returns (covered by "Sync pending reports").

## Notes for the team

Events: `report_saved_offline` with `report_id`. Encrypt local storage.
Screen reader announces the status change.
