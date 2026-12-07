#!/bin/bash
# Stop hook: sends the transcript of this Claude Code session to the office as an imported session.
# The first run creates the session, later runs extend it. When the hub cannot continue the session
# (it ended, or it has another schema), the next run starts a new session with the suffix -2, -3, ...
# Never blocks the session.
dir="$(cd "$(dirname "$0")" && pwd)"
input="$(cat)"
transcript="$(printf '%s' "$input" | jq -r '.transcript_path // empty')"
sid="$(printf '%s' "$input" | jq -r '.session_id // empty')"
[ -n "$transcript" ] && [ -f "$transcript" ] && [ -n "$sid" ] || exit 0
export OFFICE_WEB_TENANT="${OFFICE_WEB_TENANT:-lernapps}"
# The repository of the session, for the source line of the imported session.
export OFFICE_SYNC_REPO="${OFFICE_SYNC_REPO:-$(basename "${CLAUDE_PROJECT_DIR:-$PWD}")}"
# The setup of the environment puts office-web into the bin directory of the user.
PATH="$HOME/.local/bin:$PATH"
command -v office-web >/dev/null || exit 0
log="${TMPDIR:-/tmp}/coding-sessions.log"
state="${TMPDIR:-/tmp}/coding-sessions-${sid}.name"
base="cc2-${sid%%-*}"
name="$(cat "$state" 2>/dev/null || echo "$base")"
tmp="$(mktemp)"; trap 'rm -f "$tmp"' EXIT
python3 -I "$dir/cc2office.py" "$transcript" > "$tmp" || exit 0
for n in 2 3 4 5 6; do
  if out="$(office-web session import "$tmp" --session "$name" 2>&1)"; then
    echo "$name" > "$state"; printf '%s\n' "$out" >> "$log"; exit 0
  fi
  printf '%s: %s\n' "$name" "$out" >> "$log"
  printf '%s' "$out" | grep -qiE "failed_precondition|ended|schema|bad input|differs" || exit 0
  name="${base}-${n}"
done
exit 0
