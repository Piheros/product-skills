#!/usr/bin/env bash
# SessionStart hook for the product-management plugin.
# Adds the `using-product-skills` entry skill to the session context, so
# Claude checks for a relevant product skill before answering a product
# request. Uses only bash builtins: no external command, no network.

set -u

case "$0" in
  */*) hook_dir="${0%/*}" ;;
  *) hook_dir="." ;;
esac
skill_md="${CLAUDE_PLUGIN_ROOT:-$hook_dir/..}/skills/using-product-skills/SKILL.md"

content=""
if [ -r "$skill_md" ]; then
  IFS= read -r -d '' content < "$skill_md" || true
fi
[ -n "$content" ] || exit 0

intro="The product-management plugin is installed. Below is its entry skill, using-product-skills. Apply it only to product requests; load every other product skill with the Skill tool."
context="$intro"$'\n\n'"$content"

# Escape for JSON.
context="${context//\\/\\\\}"
context="${context//\"/\\\"}"
context="${context//$'\n'/\\n}"
context="${context//$'\r'/\\r}"
context="${context//$'\t'/\\t}"

printf '{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"%s"}}\n' "$context"
exit 0
