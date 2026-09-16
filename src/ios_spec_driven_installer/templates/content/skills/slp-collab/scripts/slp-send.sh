#!/usr/bin/env bash
# Shared SLP sender. No queue, retry, state mutation, or completion waiting.
set -euo pipefail

fail() { printf 'slp-send: %s\n' "$*" >&2; exit 1; }

if [ "$#" -ne 2 ] || [ -z "$1" ] || [ -z "$2" ]; then
  printf 'Usage: bash .agents/skills/slp-collab/scripts/slp-send.sh <Lead|peer-name> "message"\n' >&2
  exit 2
fi

[ "${HERDR_ENV:-}" = 1 ] || fail 'Run inside a Herdr-managed pane.'
[ -n "${HERDR_WORKSPACE_ID:-}" ] || fail 'Missing HERDR_WORKSPACE_ID.'
command -v jq >/dev/null 2>&1 || fail 'jq is required.'
command -v herdr >/dev/null 2>&1 || fail 'herdr is required.'

SLP_ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../../.." && pwd -P)
REGISTRY="$SLP_ROOT/herdr-context/_registry/peers.json"
[ -f "$REGISTRY" ] || fail "Registry not found: $REGISTRY"
TARGET="$1"
MESSAGE="$2"
PANE=$(jq -er --arg target "$TARGET" '
  (if $target == "Lead" then .Lead else .peers[$target] end)
  | .pane_id | select(type == "string" and length > 0)
' "$REGISTRY") || fail "Missing or invalid registry target: $TARGET"
# Herdr IDs are opaque (for example w7:pR); validate against live data below.

LIVE=$(herdr agent list) || fail 'Cannot read live Herdr agents; nothing sent.'
MATCH=$(jq -ce --arg pane "$PANE" --arg workspace "$HERDR_WORKSPACE_ID" '
  [.result.agents[] | select(.pane_id == $pane and .workspace_id == $workspace)]
  | select(length == 1) | .[0]
' <<< "$LIVE") || fail "No unique live agent for $TARGET at $PANE in this workspace. Ask Lead to verify registry."
AGENT_STATUS=$(jq -r '.agent_status // "unknown"' <<< "$MATCH")
case "$AGENT_STATUS" in
  idle|done|working) ;;
  *) fail "Target $TARGET is $AGENT_STATUS; nothing sent." ;;
esac

# Keep the existing SLP transport; message is one literal argument, never eval'd.
# Herdr output/exit status are returned unchanged. Success is not a task ACK.
if herdr pane run "$PANE" "$MESSAGE"; then
  status=$?
else
  status=$?
  exit "$status"
fi

# Buffered-TUI quirk (verified 2026-09-07 for cline, 2026-09-09 for claude):
# engines `cline` / `claude` hold `pane run` text in input buffer without
# submitting. Nudge with ENTER. Best-effort only: must not change delivery exit code.
if [ "$TARGET" != Lead ]; then
  target_engine=$(jq -r --arg target "$TARGET" '.peers[$target].engine // empty' "$REGISTRY" 2>/dev/null || true)
  case "$target_engine" in
    cline|claude) herdr pane send-keys "$PANE" ENTER >/dev/null 2>&1 || true ;;
  esac
fi

# Auto-update task dashboard on peer completion callbacks.
# When a peer sends "[DONE] <peer>: <answer-path> — <verdict>" to Lead, record
# it via taskctl.sh callback so tasks.json and DASHBOARD.md stay in sync.
# Best-effort only: transport already succeeded; a logging failure must not
# break delivery semantics or change the exit code.
if [ "$TARGET" = Lead ]; then
  taskctl_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
  if done_line=$(printf '%s' "$MESSAGE" | grep -oE '^\[DONE\] [A-Za-z0-9._-]+: [^ ]+ — (CONFIRM|CONFIRM_WITH_FIXES|REJECT)$' 2>/dev/null); then
    done_peer=$(printf '%s' "$done_line" | sed -E 's/^\[DONE\] ([A-Za-z0-9._-]+): .*$/\1/')
    done_path=$(printf '%s' "$done_line" | sed -E 's/^\[DONE\] [A-Za-z0-9._-]+: ([^ ]+) — .*$/\1/')
    done_verdict=$(printf '%s' "$done_line" | sed -E 's/^\[DONE\] [A-Za-z0-9._-]+: [^ ]+ — ([A-Z_]+)$/\1/')
    if [ -x "$taskctl_dir/taskctl.sh" ]; then
      (cd -- "$SLP_ROOT" && HERDR_ENV=1 HERDR_WORKSPACE_ID="${HERDR_WORKSPACE_ID:-}"         bash "$taskctl_dir/taskctl.sh" callback "$done_peer" "$done_path" "$done_verdict" >/dev/null 2>&1)         && printf 'slp-send: dashboard updated for %s\n' "$done_peer" >&2         || printf 'slp-send: WARNING — dashboard update failed for %s\n' "$done_peer" >&2
    fi
  fi
fi
exit "$status"
