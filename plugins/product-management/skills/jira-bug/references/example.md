# Bug (worked example)

> Fictional example for "Fieldnote" (product code `FN`), an invented app for
> field maintenance technicians. Names, figures and dates are made up.

- **Title:** `[FN] Back - Sync returns a 504 after 30 s with more than 20 photos (prod)`
- **Parent:** FN-30 `[FN] Run & maintenance` · **Priority:** Highest -
  technicians hit it daily, partial workaround · **Link:** discovered while
  testing → [FN-44](https://<site>.atlassian.net/browse/FN-44) "Sync pending
  reports automatically" · **SP / label (optional):** 3 · `RUN`

```markdown
## Environment
Prod, app 2.4.1 (Android 14), observed on 12/03 around 3 pm, sync API v3.

## Reproduction
1. Create a visit report offline with 25 photos
2. Reconnect to the network
3. Wait for the automatic sync

## Observed
After 30 s the sync call returns HTTP 504 "Gateway Timeout". The report stays
"Waiting to sync"; server logs show the upload completes about 45 s later.

## Expected and impact
**Expected:** the report syncs, or the upload continues in the background
until it completes.
**Impact:** about 15 reports a day stay stuck (reports with many photos,
mostly boiler inspections). Workaround: send photos in two reports, which
splits the visit history.

## Useful links
- Gateway logs 12/03 3:02 pm · test report with 25 photos attached
- Discovered while testing [FN-44](https://<site>.atlassian.net/browse/FN-44)
```
