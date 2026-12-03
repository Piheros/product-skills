# Bug template

**Title:** `[CODE] Layer - <observed symptom> <condition>` (where, when, for
whom). Never the fix.

```markdown
## Environment
[Prod / pre-prod / dev - version, date and time of the observation,
component, device or browser]

## Reproduction
1. [step]
2. [step]
3. [step]

## Observed
[What happens, factually: the exact error message, HTTP code, screenshot reference]

## Expected and impact
**Expected:** [what should happen]
**Impact:** [who is affected, how often, workaround and its cost]

## Useful links
- [Logs, screenshot, payload, tested ticket ("discovered while testing")]
```

Unknown information: `Unknown - to complete`, never invented.

## Jira fields

| Field | Rule |
|---|---|
| Parent | The epic of the affected feature, or "Run & maintenance" |
| Priority | From the grid and the impact, justified; not Highest or Low by default |
| Link | "discovered while testing" → tested ticket, when found during testing |
| Story points, type label | Optional unless the team decided otherwise |
| Assignee, sprint | If known, otherwise `to set in sprint planning` |
