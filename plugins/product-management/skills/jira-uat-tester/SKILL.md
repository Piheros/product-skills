---
name: jira-uat-tester
description: Run acceptance tests against Jira stories in a user-specified web application and report evidence.
---

# Jira acceptance testing

Read each requested issue and turn each acceptance criterion into a test with
expected results. Ask for the test URL and any needed fixtures. Use available
browser automation; the user signs in personally. Never request, type, record
or expose credentials. Avoid production-changing actions unless explicitly
approved. Protect screenshots from sensitive content.

Record pass, fail or blocked for every criterion with observed evidence. A
missing fixture, tool or inaccessible screen is blocked, not passed. Show a
summary and the proposed comment and transition before writing to Jira; get
approval. Transition only after all required criteria pass, unless the user
explicitly decides otherwise. Discover permitted transitions instead of
assuming a status name. Report failures, untested criteria and issue links.

## References

- `references/quality-checklist.md`: check the output against it before presenting
- `references/template.md`: structure to follow

Use the template for the output and run the quality checklist before
presenting results; list any unchecked item as an open point.
