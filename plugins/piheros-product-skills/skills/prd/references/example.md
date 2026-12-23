# PRD: Offline visit reports (worked example)

> Fictional example. "Fieldnote" is an invented mobile app that field
> maintenance technicians use to log site visits.

| Field | Value |
|---|---|
| Status | In review |
| Owner | Product manager, Field Ops squad |
| Last updated | 2026-11-20 |

## 1. Summary

Technicians lose visit reports when they work in basements and plant rooms
with no network. We will let them complete and save reports offline and sync
automatically when the connection returns. Goal: cut lost or re-typed reports
from 9% to under 1% of visits within one quarter of launch.

## 2. Problem and evidence

- **Who:** `P1` Field technician (about 1,200 active users).
- **Today:** reports fail to submit without network; technicians take notes
  on paper and re-type them at the end of the day (≈25 min/day).
- **Evidence:**
  - *Sourced:* 9.2% of reports created in October were submitted more than
    4 hours after the visit (product analytics, 2026-11-05).
  - *Sourced:* 7 of 8 interviewed technicians cited "no signal on site" as
    their top frustration (interviews `U1` to `U8`, November 2026).
  - *Hypothesis:* late reports delay customer invoicing by about one day.

## 3. Goals and non-goals

| Goal | KPI | Baseline | Target | By when |
|---|---|---|---|---|
| Fewer lost or late reports | `K2` Late report rate | 9.2% | < 1% | Q2 2027 |
| Less re-typing | `K3` Avg. time to submit | 4h10 | < 15 min | Q2 2027 |

**Non-goals:** offline access to the full customer history (too much data
for v1); offline editing of reports already submitted.

## 5. Requirements (extract)

| ID | Requirement | Priority | Acceptance criteria |
|---|---|---|---|
| R1 | A technician can create and complete a report with no network. | Must | Given airplane mode, when I fill and save a report, then it is stored on the device and marked "Waiting to sync". |
| R2 | Saved reports sync automatically when the network returns. | Must | Given 3 pending reports, when the device reconnects, then all 3 are submitted within 60 s without user action. |
| R3 | Photos taken offline are attached and synced. | Must | Given 5 photos of 4 MB, when syncing on 4G, then upload completes and the report shows 5 photos. |
| R4 | Sync conflicts are shown to the user. | Should | Given the job was cancelled server-side, when the report syncs, then the technician sees a clear message and the report is kept as a draft. |

**Non-functional:** reports stored encrypted on device; up to 50 pending
reports; sync events tracked (`report_saved_offline`, `report_synced`).

## 8. Open questions (extract)

| Type | Description | Owner | Due |
|---|---|---|---|
| Question | Maximum storage we can use on low-end Android devices? | Tech lead | 2026-11-30 |
| Risk | Duplicate submissions if sync is interrupted. Mitigation: idempotency key per report. | Engineering | Design review |
