# BRD: AI-drafted visit reports (worked example, extract)

> Fictional example for "Fieldnote", an invented app for field maintenance
> technicians. Names, figures and dates are made up.

| Field | Value |
|---|---|
| Use case ID | UC-REPORT-AI |
| Status | In review |
| Business owner | Head of field operations |
| Product owner | Product manager, Field Ops squad |
| Data / tech lead | TBC |

## 1. Context recap

| Field | Content |
|---|---|
| Problem statement | Technicians spend a median of 12 min per visit writing the report, often with gloves on; 30% of reports miss parts used, which delays invoicing. |
| Primary KPI | Median time to complete a report: 12 min to 4 min by Q3 (product analytics). Reports with parts listed: 70% to 95%. |
| Business value | Hypothesis: 8 min x 6 visits/day x 1,000 technicians ≈ 800 h/day returned to field work. |
| Confirmed scope (MVP) | Draft report from voice note + photos; technician reviews and submits. |
| Later phases | Automatic parts recognition from photos. |
| Out of scope | Sending reports to customers without review; diagnosis advice. |

## 2. Use cases

| ID | Priority | Description | Trigger | Type |
|---|---|---|---|---|
| UC1 | P0 | Transcribe the technician's voice note | Voice note recorded | Speech-to-text |
| UC2 | P0 | Draft the report fields (work done, parts, next steps) | Transcription ready | Generative AI |
| UC3 | P0 | Technician reviews, edits and submits | Draft ready | Interface |
| UC4 | Phase 2 | Suggest parts from photos | Photo added | Image recognition |

## 4. To-be process

| # | Step | Actor / system | AI role | Human control point |
|---|---|---|---|---|
| 1 | Record a 1-minute voice note | Technician | None | |
| 2 | Transcribe | AI service | Speech-to-text, works offline | Transcript visible and editable |
| 3 | Draft report | AI service | Fills fields from transcript and job data | Fields below 80% confidence highlighted |
| 4 | Submit | Technician | None | Nothing is submitted without the technician's tap |

**Escalation:** if a part number is not in the catalog, the field stays
empty and is flagged. **Fallback:** if the AI service is down, the normal
manual form is shown; the voice note is kept.

## 6. Data requirements (extract)

| Data source | Type | Owner | Availability | Personal data |
|---|---|---|---|---|
| Voice notes | Audio, 1 min | Product | New | Yes: voice; retention and legal basis to confirm with privacy team |
| Parts catalog | CSV export, 12k items | Operations | Available | No |

## 8. Proof-of-concept success definition

| Field | Content |
|---|---|
| Hypothesis | We believe that AI-drafted reports for technicians will cut report time by 60% without lowering accuracy, measured by median completion time and back-office correction rate. |
| POC scope | 30 technicians, 2 regions, 6 weeks. |
| Success | Median time ≤ 5 min; back-office corrections ≤ current rate (8%); ≥ 70% of technicians keep using it in week 6. |
| Failure | Corrections > 12% or usage < 40% in week 6. |
| Go / no-go | Head of field operations + product owner. |

## 9. Risks (extract)

| Risk | Category | Prob. | Impact | Mitigation | Level |
|---|---|---|---|---|---|
| Wrong part numbers invoiced | AI quality | Med | High | Catalog check + mandatory review of parts | High |
| Technicians uncomfortable recording voice | Adoption | Med | Med | Optional feature; text input kept | Medium |
