# Current process: closing a maintenance visit (worked example)

> Fictional example for "Fieldnote", an invented app for field maintenance
> technicians. Names, figures and dates are made up.

| # | Trigger | Actor | Action | Tool | Output | Handoff | Pain |
|---|---|---|---|---|---|---|---|
| 1 | Job done | Technician | Opens report in app | Fieldnote | Draft report | | PP1 no network on site |
| 2 | No network | Technician | Writes notes on paper | Notebook | Paper notes | | PP2 double entry |
| 3 | End of day | Technician | Re-types report at home | Fieldnote | Submitted report | Back office | PP3 unpaid time |
| 4 | Report received | Back office | Checks and invoices | ERP | Invoice | Customer | PP4 invoice delayed (hypothesis) |

```mermaid
flowchart LR
  A[Job done] --> B{Network?}
  B -->|yes| C[Submit in app]
  B -->|no| D[Paper notes] --> E[Re-type in evening] --> C
  C --> F[Back office check] --> G[Invoice]
```

| ID | Pain point | Source | Fact / Hypothesis |
|---|---|---|---|
| PP1 | No network in plant rooms and basements | 7/8 interviews | Fact |
| PP3 | ≈25 min/day re-typing | Interviews U2, U3, U5 | Fact (self-reported) |
| PP4 | Invoicing delayed by a day | Back-office lead | Hypothesis |
