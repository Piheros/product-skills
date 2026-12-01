---
name: jira-batch
description: Plan, create, update or audit multiple Jira issues using project-specific metadata and explicit confirmation.
---

# Jira batch

Read the input list and existing issues where relevant. Discover target
project issue types, hierarchy, required fields and allowed values. Prepare a
table of proposed actions, parents, fields, unresolved values and dependencies.
Keep existing data unless a change is requested. Do not assign a sprint or
estimate from a deadline without an explicit user rule.

Ask for missing required information and obtain explicit approval of the
batch before any writes. Execute parents before children; stop and report
failures, skipped items and partial changes. Verify issue links and fields.
For audit mode, compare with user-supplied rules, report evidence and propose
fixes; do not make changes without approval.

## References

- `references/quality-checklist.md`: check the output against it before presenting
- `references/template.md`: structure to follow

Use the template for the output and run the quality checklist before
presenting results; list any unchecked item as an open point.
