# Feature page (worked example)

> Fictional example for "Fieldnote", an invented app for field maintenance
> technicians. Names, figures and dates are made up.

# Offline visit reports

| Status | Owner | Links |
|---|---|---|
| Live since 3.4 | Field Ops squad | Epic, designs, dashboard |

**What it does:** technicians can complete and save visit reports without
network; they sync automatically when the connection returns.

**Who uses it:** P1 on-site technicians.

**Business rules**
1. A report can be saved offline only if mandatory fields are filled.
2. Up to 50 reports can wait for sync on a device.
3. If the job was cancelled server-side, the report is kept as a draft.

**Data:** stored encrypted on the device until synced; deleted locally after
successful sync.

**Known limitations:** customer history is not available offline.
