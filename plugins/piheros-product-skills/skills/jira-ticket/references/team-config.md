# Team setup (shared by the Jira skills)

The defaults in `jira-conventions.md` are one team's rules. Each team has its
own project keys, product codes, labels and estimation scale, so the Jira
skills save the team's choices once and reuse them in every session. The
same file ships in each Jira skill so every folder stays self-contained.

## Where the setup lives

Look for `jira-team.json` in this order and use the first one found:

1. The path given in `SKILL.md` under **Team setup** (the plugin's data
   folder, kept across plugin updates). If that path still reads
   `${CLAUDE_PLUGIN_DATA}` literally, the skill runs outside the plugin
   (copied folder, claude.ai zip): skip it.
2. `product/jira-team.json` in the user's project, next to `product.yaml`.

If both exist, the project file wins: it is the team's shared version.

## First use (no file found)

Do not stop the user's request for a long questionnaire.

1. Read what the Jira site already shows: projects, issue types, priority
   names, labels in use on recent tickets, the story points field.
2. Ask **one** message with the values that cannot be read, each with the
   default from `jira-conventions.md` as the proposed answer: product code(s),
   title format, story type labels, epic type and phase labels, estimation
   scale and cap, ticket language.
3. Show the resulting JSON and save it only after the user agrees, at the
   first location that works. If nothing can be written (claude.ai), show
   the JSON so the user can keep it, and apply it for this conversation.
4. Then continue the original request.

If the user says "use the defaults", save the defaults below without asking
each value.

## Using it

- Values in `jira-team.json` override `jira-conventions.md`. Anything not set
  falls back to the defaults there.
- Never write to the file without showing the change. When a rule changes
  during the work ("we now use 13"), offer to update the file.
- Values that the Jira site defines (priority names, issue types, custom
  field IDs) are always read from the site; the file only records the
  team's choice among them.

## Schema and defaults

```json
{
  "version": 1,
  "site": "<site>.atlassian.net",
  "projects": ["FN"],
  "products": { "FN": "Fieldnote" },
  "ticket_language": "English",
  "title_format": "[CODE] Layer - Title",
  "layers": ["Front", "Back", "Data", "Infra", "Design", "Product", "Ops", "Doc"],
  "story_type_labels": ["SCOPE", "BUILD", "RUN"],
  "epic_type_labels": ["FUNCTIONAL", "PROCESS", "TECHNICAL", "DATA"],
  "epic_phase_labels": ["ASSESSMENT", "SCOPING", "PROTOTYPE", "BUILD", "SCALE", "RUN"],
  "priorities": ["Urgent", "Highest", "High", "Low", "Lowest"],
  "story_points": { "scale": [1, 2, 3, 5, 8], "cap": 8, "estimate_bugs": false },
  "run_epic_name": "Run & maintenance",
  "story_points_field_id": null,
  "notes": []
}
```

- `products` maps each product code to its initiative name.
- `story_points_field_id` is a cache: re-read it from the edit metadata if a
  call refuses it.
- `notes` holds short team rules that have no field ("no sub-tasks on bugs").
