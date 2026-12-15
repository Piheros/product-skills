#!/usr/bin/env bash
# SessionStart hook for the product-management plugin.
# Adds the routing part of the `using-product-skills` entry skill to the
# session context, so Claude checks for a relevant product skill before answering a product
# request. Uses only bash builtins: no external command, no network.

set -u

case "$0" in
  */*) hook_dir="${0%/*}" ;;
  *) hook_dir="." ;;
esac
skill_md="${CLAUDE_PLUGIN_ROOT:-$hook_dir/..}/skills/using-product-skills/SKILL.md"

# Keep only "The rule" and "Route the request": the routing table is enough
# to pick a skill. Workflows and handoffs load with the skill itself, so each
# session pays for about half of the entry skill instead of all of it.
content=""
keep=0
if [ -r "$skill_md" ]; then
  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in
      "## The rule"|"## Route the request") keep=1 ;;
      "## "*) keep=0 ;;
    esac
    [ "$keep" -eq 1 ] && content="$content$line"$'\n'
  done < "$skill_md"
fi
[ -n "$content" ] || exit 0

intro="The product-management plugin is installed. Below is the routing part of its entry skill, using-product-skills. Apply it only to product requests. Load the chosen skill with the Skill tool, and load using-product-skills itself for workflows, handoffs or when two skills fit."
context="$intro"$'\n\n'"$content"

# Escape for JSON.
context="${context//\\/\\\\}"
context="${context//\"/\\\"}"
context="${context//$'\n'/\\n}"
context="${context//$'\r'/\\r}"
context="${context//$'\t'/\\t}"

printf '{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"%s"}}\n' "$context"
exit 0
