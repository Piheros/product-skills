# Story points review (worked example)

> Fictional example for "Fieldnote" (product code `FN`), an invented app for
> field maintenance technicians. Names, figures and dates are made up.

## Story points review - Sprint 12 (FN) - 7 tickets

| Key | Title | Assignee | Current | Suggested | Verdict | Known · Deps · Effort | Reason |
|---|---|---|---|---|---|---|---|
| FN-43 | [FN] Front - Save a visit report without network | Alex Martin | 3 | 3 | OK | some · a few · ~2 days | criteria and mockup linked; depends on FN-9 encryption |
| FN-44 | [FN] Back - Sync pending reports automatically | Alex Martin | 2 | 3 | Under-estimated | some · a few · ~2 days | retry and conflict rules still open in comments; similar to FN-43 |
| FN-45 | [FN] Front - Attach photos taken offline | Sam Lee | 5 | 3 | Over-estimated | almost everything · a few · ~2 days | photo picker reused from the online flow, 3 criteria |
| FN-46 | [FN] Infra - Migrate the build pipeline to the new CI | Sam Lee | 13 | 5 + 5 + 3 | To split | almost nothing · a few · > 1 week | three independent pipelines (Android, iOS, API) |
| FN-47 | [FN] Front - Show sync conflicts to the technician | Alex Martin | 4 | 5 | Invalid value | almost nothing · several · a few days | 4 is not on the scale; conflict rules not decided yet |
| FN-48 | [FN] Product - Study photo compression options | – | – | 2 | Missing | almost everything · none · half a day | short study, output = recommendation |
| FN-49 | Write unit tests (sub-task of FN-43) | Alex Martin | 2 | – | Wrong type | – | sub-tasks carry no points |

### Totals
| Scope | Current | Suggested |
|---|---|---|
| Sprint 12 | 29 | 29 (same total, redistributed) |
| Alex Martin | 11 | 11 |
| Sam Lee | 18 | 16 |
| Unassigned | 0 | 2 |

### Split proposals
- FN-46 → "Migrate the Android pipeline (5)", "Migrate the iOS pipeline (5)",
  "Migrate the API pipeline (3)": one per pipeline, each deliverable alone.

### To clarify before estimating
- FN-47: conflict rules (last write wins or manual merge?) to decide before
  sprint planning; meanwhile 5 reflects the uncertainty.

### Overall signals
- FN-48 has no assignee: to set in sprint planning.

**Apply? (all / pick keys / no)**
