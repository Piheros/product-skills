# UAT report (worked example)

> Fictional example for "Fieldnote", an invented app for field maintenance
> technicians. Names, figures and dates are made up.

**Issue:** FN-42 Save a visit report without network · **Env:** staging

| AC | Test | Expected | Observed | Result |
|---|---|---|---|---|
| AC1 Save offline | Airplane mode, fill, save | "Waiting to sync" | As expected (screenshot 1) | Pass |
| AC2 Mandatory field | Empty "Work done", save | Error under field | Error shown at top only (screenshot 2) | Fail |
| AC3 App killed | Save, kill, reopen | Report still listed | No Android test device available | Blocked |

**Summary:** 1 pass, 1 fail, 1 blocked. **Proposed comment:** results table
above. **Transition:** none; stays "In review" until AC2 fixed and AC3 tested.
