# Batch plan (worked example)

> Fictional example for "Fieldnote", an invented app for field maintenance
> technicians. Names, figures and dates are made up.

**Project:** FN · **Mode:** create · **Source:** PRD requirements R1-R4

| # | Action | Type | Summary | Parent | Missing values | Depends on |
|---|---|---|---|---|---|---|
| 1 | Create | Epic | Technicians can report from sites with no network | Initiative? | Parent initiative | |
| 2 | Create | Story | Save a visit report without network | #1 | Story points | 1 |
| 3 | Create | Story | Sync pending reports automatically | #1 | Story points | 2 |
| 4 | Create | Story | Attach photos taken offline | #1 | | 2 |
| 5 | Create | Story | Show sync conflicts to the technician | #1 | Priority | 3 |

**Questions before writing:** parent initiative for #1? Estimate now or in
refinement? Execution order: 1, then 2-5.
