# Metric specification: K2 Late report rate (worked example)

> Fictional example for "Fieldnote", an invented app for field technicians.

| Field | Value |
|---|---|
| Question | Are technicians able to report on site? |
| Type | KPI (supports north star "visits closed same day") |
| Formula | reports submitted > 4 h after visit end / all reports submitted |
| Unit | % |
| Population | active technicians; excludes test and internal accounts |
| Time window | weekly, by visit end date |
| Data source | `visit_ended`, `report_submitted` events (product analytics, owner: data team) |
| Baseline | 9.2% (October 2026) |
| Target | < 1% by end of Q2 2027, offline mode removes the main cause |
| Leading / lagging | Leading for invoicing delay |
| Gaming risk | Submitting empty reports on time. Guardrail: report completeness rate |
| Instrumentation | Add `report_saved_offline` to separate offline saves from late submits |
