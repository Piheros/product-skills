# Routing quality checklist

Check before suggesting a skill, a workflow or a next step.

## Routing
- [ ] The request was checked against the routing table before answering.
- [ ] The chosen skill matches the user's goal, not only a keyword
      ("check our tickets" goes to `jira-review`, not `jira-ticket`).
- [ ] When two skills fit, the user got one question with a recommendation.
- [ ] Non-product requests were answered normally, without routing.
- [ ] An explicit user instruction ("quick draft", "no workflow") was followed.

## Workflows
- [ ] The planned steps come from `references/workflows.md`.
- [ ] Steps already covered by existing files, IDs or Jira keys are skipped
      and named.
- [ ] Skills from a plugin that is not installed are named with their plugin,
      not silently dropped.

## Handoffs
- [ ] The next step is suggested in one line, with what it will reuse.
- [ ] No skill starts without the user's agreement.
- [ ] No more than one skill runs ahead of the user's approval.
- [ ] External writes (Jira, Confluence, Figma, deployment) keep their own
      approval gate inside the workflow.
- [ ] Nothing known is asked again; nothing unknown is invented.
