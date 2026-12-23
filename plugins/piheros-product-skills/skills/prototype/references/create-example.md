# Frame-to-route mapping (worked example, extract)

> Fictional example for "Fieldnote", an invented app for field technicians.

**Figma page:** "Offline reports, v3". **Technology:** React, already used by the project.

| # | Figma frame | Route | Interactions | Mock data | Status |
|---|---|---|---|---|---|
| 1 | Visit list | `/visits` | Tap visit to `/visits/:id` | 6 fake visits | Done |
| 2 | Visit detail | `/visits/:id` | "Start report" to `/report/new` | | Done |
| 3 | Report form | `/report/new` | Save; toggle offline banner | Offline flag in toolbar | Done |
| 4 | Report form, error | `/report/new` (state) | Empty "Work done" shows error | | Done |
| 5 | Sync conflict modal | | | | Skipped: interaction unclear, asked designer |

**Guided journey:** "Close a visit offline": `/visits` > `/visits/42` >
`/report/new` (offline on) > Save > "Waiting to sync" badge.

**Test report extract:** build OK; 4/5 frames implemented; frame 3 compared
with screenshot, button radius 8px vs 12px in Figma (fixed); keyboard
navigation OK; not put online (not requested).
