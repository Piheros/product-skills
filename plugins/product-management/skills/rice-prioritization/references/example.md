# Prioritization: Fieldnote, Q1 2027 (worked example)

> Fictional example for "Fieldnote", an invented app for field technicians.

**Goal used for Impact:** reduce late reports (`K2`).
**Reach:** technicians affected per quarter (1,200 active).
**Effort:** person-months (design + engineering + QA).

| Rank | Item | Reach | Impact | Conf. | Effort | RICE | Sources and assumptions |
|---|---|---|---|---|---|---|---|
| 1 | Offline visit reports | 1,100 | 3 | 80% | 4 | **660** | Reach: 92% of users had at least one late report (analytics, Oct). Effort: tech lead estimate. |
| 2 | Voice notes in reports | 600 | 1 | 50% | 2 | **150** | Reach: users who type > 300 chars/report. Impact is a hypothesis (I2). |
| 3 | Report templates per job type | 900 | 0.5 | 80% | 1.5 | **240** | Support tickets mention it 34 times in Q4. |
| 4 | Dark mode | 1,200 | 0.25 | 50% | 1 | **75** | Requests in app reviews; no link to `K2`. |

Ranked by score: Offline (660) > Templates (240) > Voice notes (150) > Dark
mode (75).

## Sensitivity
Voice notes would pass templates if Impact were 2 instead of 1; run a
5-user test before deciding.

## Outside RICE
Mandatory: data-retention update for the new privacy policy (legal, due
February), 0.5 person-month, scheduled first regardless of score.

## Recommendation
1. Legal data-retention update. 2. Offline visit reports. 3. Report templates.
Revisit voice notes after the usability test.
