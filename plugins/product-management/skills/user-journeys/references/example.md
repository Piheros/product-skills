# Target journey J2: close a visit offline (worked example)

> Fictional example for "Fieldnote", an invented app for field maintenance
> technicians. Names, figures and dates are made up.

| Field | Value |
|---|---|
| Persona | P1 |
| Trigger | Job finished in a location with no network |
| Success event | `report_submitted` within 15 min of visit end, linked to `K3` |

| # | User action | System action | AI moment | Human check |
|---|---|---|---|---|
| 1 | Opens visit, taps "Report" | Loads cached form | | |
| 2 | Dictates work done | Transcribes speech offline | Speech-to-text | Technician reviews text |
| 3 | Adds 3 photos | Stores compressed copies | | |
| 4 | Taps "Save" | Saves locally, shows "Waiting to sync" | | |
| 5 | Walks to street level | Detects network, syncs | | Badge turns "Sent" |

| Step | Failure | System response | Recovery |
|---|---|---|---|
| 2 | Transcription wrong | Text stays editable | Technician corrects |
| 5 | Job cancelled server-side | Keeps report as draft, explains | Contact back office |
