# UAT quality checklist

- [ ] Ticket description, criteria, validation tests and comments read.
- [ ] Every acceptance criterion has at least one scenario, using the ticket's own tests first.
- [ ] Exact prompts or steps used; figures quoted in the results.
- [ ] Each result is Pass, Fail or Not testable with observed evidence.
- [ ] Missing data, fixture, device or access = Not testable, never Pass.
- [ ] Each screenshot checked before attaching; no sensitive data in it.
- [ ] No credentials requested, typed or recorded; user signed in personally.
- [ ] No production-changing action without approval.
- [ ] Comment, transition and follow-ups shown and approved before writing to Jira.
- [ ] Closed only on pass (or explicit user decision); transition name discovered, not assumed.
- [ ] Out-of-scope defects go to `jira-ticket` with "discovered while testing".
- [ ] Temporary files cleaned up; recap table given in the user's language.
