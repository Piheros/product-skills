---
name: jira-uat-tester
description: Run user acceptance tests (UAT) on Jira stories in the web application under test with browser automation, then post the verdict in Jira after approval. Use to test, validate or accept a Jira ticket or a board filter of tickets on a test site, to explain how to test a ticket by hand, or to create follow-up bugs and stories from UAT findings.
---

# Jira acceptance testing

Functional acceptance of Jira stories on a running web application, with
screenshots posted in Jira as evidence. Uses the validation tests written by
`jira-ticket` and the conventions in `references/jira-conventions.md`.

**Hard gates:**
- Never request, type, record or expose credentials. The user signs in
  personally in the test browser, then says "ok".
- Never write generated files (screenshots, scripts, JSON) in the user's
  project folder, a synced cloud folder or the skill folder: use a temporary
  work folder.
- Show the verdict, the proposed comment and the transition before writing to
  Jira, and get approval. Move a ticket to Closed only when the test passes,
  or when the user explicitly decides so.
- Avoid production-changing actions unless explicitly approved; keep
  sensitive data out of screenshots.

## Team setup

Before the first Jira call, load the team's setup from
`${CLAUDE_PLUGIN_DATA}/jira-team.json` or `product/jira-team.json` in the
user's project, as described in `references/team-config.md`. Its values
override the defaults in `references/jira-conventions.md`. If neither file
exists, run the first-use setup described there (one message, defaults
proposed), then continue the request.

## Verdict rules

| Case | Jira action | Status |
|---|---|---|
| Pass | Comment "validated" + evidence screenshots, mention the assignee | → Closed (resolution Done) |
| Fail | Comment describing the problem + screenshot of the problem, mention the assignee | Unchanged |
| Not testable (data, fixture, device or access missing) | Say so in the comment; ask the assignee for the missing evidence | Unchanged, unless the user decides otherwise |
| Pass with minor issues | Comment "validated" + "Minor points (non-blocking)" + "Not covered" | → Closed if the user agrees |

When the verdict is partial, show the results first and let the user choose:
post a fail comment, validate and close, or post nothing. Always end with a
recap table in the user's language: `Ticket | Validated / Not validated | Explanation`.

## Workflow

### 1. Read the tickets

- One key, a list of keys, or a board filter (e.g.
  `project = <KEY> AND assignee = "<accountId>" AND status = "<UAT status>" ORDER BY key`;
  discover the real status name).
- Read the description, acceptance criteria, validation tests and comments:
  developers often give the environment and how to test there.
- Turn each acceptance criterion into one concrete scenario; use the ticket's
  own validation tests first. List the ones that need fixtures or data that
  do not exist in the environment. Ask for the test URL if missing.

### 2. Open the test browser

Use the available browser automation (for example Playwright attached to a
dedicated browser profile, or a browser extension). Open the site in a
separate window and ask the user to sign in, then to say "ok". If a control
is out of reach, resize the window or zoom out rather than asking again.

### 3. Run the scenarios

- Type the exact prompts or perform the exact steps from the ticket.
- For a long series, save each result as you go so a crash does not lose
  the run.
- If an answer is captured mid-generation ("working on it…"), wait or reopen
  the page and capture the final state.
- Look at each screenshot before attaching it: the right element visible,
  readable, at the right scroll position.

### 4. Judge

For each criterion, check that the result meets it **exactly**: values,
period, scope, unit, order, labels, consistency between views (a chart and
its table, a total and its breakdown). Also note figures that do not
reconcile, messages left without an answer, follow-ups that lose context.
A limitation the product explains honestly (missing data) is expected
behavior, not a failure. A criterion you did not observe is "Not covered",
never "validated".

### 5. Post in Jira (after approval)

1. Upload the screenshots to the ticket, one copy per ticket.
2. Comment, following `references/template.md`: one-line verdict → scenarios
   tested (prompt or steps + what was seen, with figures) → "Minor points
   (non-blocking)" → "Not covered" → "Screenshots below". Mention the
   assignee.
3. Pass only: find the Closed transition from the allowed transitions (never
   assume its name), set the resolution, and check the new status.

### 6. Follow-ups

- A problem outside the ticket's scope: propose a dedicated ticket and a
  comment mentioning the developer with links to it. Use
  `jira-ticket`: a bug for a defect, linked "discovered while testing" to the
  tested ticket, or a story for missing work or an evolution. Never fix it inside the
  ticket under test.
- "How do I test this ticket?": give a short list of manual tests (prompt or
  steps, expected result) and the evidence to request from the developer for
  what the UI cannot show (API, security, logs).

### 7. Clean up

Delete temporary scripts and result files; remind the user they can close
the test browser window.

## Rules

- Jira comments in English (or the team's language); recap in the user's
  language.
- No invented result; quote the figures you saw so the developer can
  reproduce.
- No personal data in comments beyond the assignee mention.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Asking for or typing credentials. The user signs in personally, then says "ok".
- Screenshots, scripts or JSON written in the user's project or a synced folder instead of a temporary work folder.
- "Validated" for a criterion that was not actually tested: list it under "Not covered".
- Closing a ticket on a fail or a partial result without the user's decision. Pick the Closed transition from the allowed ones.
- Fixing the issue found during the test instead of logging it with `jira-ticket`.

## Excuses to refuse

Reasons that sound sensible for skipping a step, and the answer to give.

| Excuse | Answer |
|---|---|
| "The code was reviewed, so it passes." | A verdict needs the behavior seen on the test site, with a screenshot. |
| "The happy path works, that's enough." | Run every validation test, including the edge case. Mark what was not run as not tested. |
| "It's a small gap, I'll pass it." | Report it as a minor point in the comment, so the team decides. |
| "The test data is missing, I'll assume it works." | The verdict is "not testable", with what is missing. |

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `backlog.stories`, `prototype`.
- **Writes:** `product/launch/uat-<issue-key>.md`; Jira comments, attachments and transitions (after approval).
- **Updates in `product.yaml`:** `backlog.stories[].uat` (pass / fail / blocked, date); and adds its output under `artifacts.jira-uat-tester`.
- **Feeds:** `jira-ticket` (follow-ups), `launch-plan`, `release-notes`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Jira delivery (step 3 of 5). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **If a test fails:** `jira-ticket` to log a bug for each failure, linked to the tested story.
- **Default, when every story passes:** `product-docs` to document the feature.
- **If the feature is ready to launch:** `launch-plan` (`marketing` plugin).

## References

- `references/jira-conventions.md`: links, priority grid and ticket hygiene (shared by all Jira skills)
- `references/team-config.md`: where the team's setup is stored, first-use questions and JSON schema (shared by all Jira skills)
- `references/template.md`: structure of the UAT report and Jira comment
- `references/example.md`: worked UAT on a fictional product
- `references/quality-checklist.md`: criteria to check before posting
- `references/sources.md`: established references behind this skill

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
