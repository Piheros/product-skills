# User stories (worked examples)

> Fictional examples for "Fieldnote" (product code `FN`), an invented app for
> field maintenance technicians. Names, figures and dates are made up.

## 1. Functional story

- **Title:** `[FN] Front - Save a visit report without network`
- **Parent:** FN-12 `[FN] Offline reporting` · **Type label:** `BUILD` ·
  **Priority:** High - needed for the pilot on 15/03 · **SP:** 3 (some known ·
  a few deps · ~2 days) · **Assignee:** to set in sprint planning

```markdown
## Context
Implements PRD requirement R1 (offline visit reports), journey J2 "Close a
visit". 9.2% of reports are submitted more than 4 h late because technicians
have no network in basements (interviews U1-U8).

## Need
As a field technician, I want to complete and save my visit report when I
have no network so that I don't lose my notes or re-type them at the end of
the day.

## How
Reports are stored encrypted on the device and listed with a "Waiting to
sync" status. Automatic sync is out of scope (covered by "Sync pending
reports").

## Acceptance criteria
- [ ] Given I am on a visit with no network, when I fill the mandatory fields
      and tap "Save", then the report appears in "My reports" with the status
      "Waiting to sync"
- [ ] Given I am offline and "Work done" is empty, when I tap "Save", then
      nothing is saved and the field shows "Required"
- [ ] Given a report is "Waiting to sync", when I force-close and reopen the
      app, then the report is still listed with the same content
- [ ] Tracking: event `report_saved_offline` is emitted when a report is
      saved offline (K2)

## Validation tests (after dev)
- [ ] **Test 1 - Save offline**
  - Where: staging build, airplane mode on
  - Steps: open visit `TEST-001`, fill all fields, tap "Save"
  - Expected: status "Waiting to sync" in My reports
- [ ] **Test 2 - Mandatory field missing**
  - Steps: same with "Work done" empty
  - Expected: "Required" under the field, nothing saved
- [ ] **Test 3 - App killed before sync**
  - Steps: save visit `TEST-003` offline, force-close, reopen
  - Expected: report still listed, content identical
- [ ] **Test 4 - Storage limit (edge case)**
  - Steps: save 50 reports offline with the test script
  - Expected: all 50 listed; the 51st shows the storage warning

## Useful links
- Mockup "Report - offline states" · PRD R1 · [FN-9](https://<site>.atlassian.net/browse/FN-9) local storage encryption
```

## 2. Non-functional story (`RUN`)

- **Title:** `[FN] Ops - Update the deprecated speech-to-text model to the supported version`
- **Parent:** FN-30 `[FN] Run & maintenance` · **Type label:** `RUN` ·
  **Priority:** High - the end of support is dated · **SP:** 3

```markdown
## Context
The speech-to-text model used for voice notes reaches end of support on
30/09. Two services still call it directly.

## Need
As the Fieldnote operator, I want both services to call the supported model
version so that voice notes keep working after the end of support without
quality loss.

## Acceptance criteria
- [ ] Given both services in pre-prod, when they transcribe a voice note,
      then they use the supported model version
- [ ] Given the evaluation set of 200 voice notes, when it runs against the
      new version, then the word error rate does not increase
- [ ] Given production, when the deployment is done, then the old model
      configuration is removed

## Validation tests (after dev)
- [ ] **Test 1 - Pre-prod model version**
  - Steps: open the deployment configuration of both services in pre-prod
  - Expected: the model name is the supported version, no reference to the old one
- [ ] **Test 2 - Transcription in the app**
  - Steps: record the voice note `"Replaced the pressure valve on boiler two"`
  - Expected: the transcript matches word for word

## Useful links
- Vendor deprecation notice · evaluation dashboard
```

## 3. Sub-task

- **Title:** `[FN] Front - Write the offline save unit tests` · parent: the
  functional story above · no story points
- **Description:** Cover save, validation and restore after restart.
  Done when: the three tests run green in CI.
