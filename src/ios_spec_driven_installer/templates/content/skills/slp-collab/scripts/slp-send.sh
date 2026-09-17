#!/usr/bin/env bash
# Shared SLP sender. No queue, retry, state mutation, or completion waiting.
set -euo pipefail

fail() { printf 'slp-send: %s\n' "$*" >&2; exit 1; }

if [ "$#" -ne 2 ] || [ -z "$1" ] || [ -z "$2" ]; then
  printf 'Usage: bash .agents/skills/slp-collab/scripts/slp-send.sh <Lead|peer-name> "message"\n' >&2
  exit 2
fi

command -v jq >/dev/null 2>&1 || fail 'jq is required.'
command -v herdr >/dev/null 2>&1 || fail 'herdr is required.'

SLP_ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../../.." && pwd -P)
REGISTRY="$SLP_ROOT/herdr-context/_registry/peers.json"
[ -f "$REGISTRY" ] || fail "Registry not found: $REGISTRY"

[ "${HERDR_ENV:-}" = 1 ] || {
  # Auto-detect: outside a Herdr pane, try to infer context from the Herdr CLI.
  if herdr workspace list >/dev/null 2>&1; then
    export HERDR_ENV=1
  else
    fail 'Run inside a Herdr-managed pane.'
  fi
}
if [ -z "${HERDR_WORKSPACE_ID:-}" ]; then
  # Fall back to the first workspace, else the Lead pane_id prefix in the registry.
  DETECTED_WS=$(herdr workspace list 2>/dev/null | jq -r '.result.workspaces[0].workspace_id // .result.workspaces[0].id // empty' 2>/dev/null || true)
  if [ -z "$DETECTED_WS" ]; then
    DETECTED_WS=$(jq -r '.Lead.pane_id // empty' "$REGISTRY" 2>/dev/null | cut -d: -f1 || true)
  fi
  if [ -n "$DETECTED_WS" ]; then
    export HERDR_WORKSPACE_ID="$DETECTED_WS"
  else
    fail 'Missing HERDR_WORKSPACE_ID.'
  fi
fi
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

# Buffered-TUI quirk (pi/omp/cline hold `pane run` text in input buffer;
# claude verified 2026-09-09, cline 2026-09-07): resolve the target engine via
# registry → live agent → <role>-<engine> name parse, then nudge with ENTER.
# Best-effort only: must not change delivery exit code.
if [ "$TARGET" != Lead ]; then
  target_engine=$(jq -r --arg target "$TARGET" '.peers[$target].engine // empty' "$REGISTRY" 2>/dev/null || true)
  if [ -z "$target_engine" ]; then
    target_engine=$(jq -r --arg pane "$PANE" '.result.agents[]? | select(.pane_id == $pane) | .engine // .agent // empty' <<< "$LIVE" 2>/dev/null | head -1 || true)
  fi
  if [ -z "$target_engine" ]; then
    case "$TARGET" in
      *-pi|*-omp|*-cline|*-claude) target_engine="${TARGET##*-}" ;;
    esac
  fi
  case "$target_engine" in
    pi|omp|cline|claude) herdr pane send-keys "$PANE" ENTER >/dev/null 2>&1 || true ;;
  esac
fi

# Auto-update task dashboard on peer completion callbacks.
# Two [DONE] shapes are recognized:
#   STANDARD/FULL: "[DONE] <peer>: <answer-path> — <verdict>"  -> taskctl.sh callback
#   NOTICE/MICRO : "[DONE] <peer>: #<NNN> <verdict> — <note>"  -> taskctl.sh complete
# Best-effort only: transport already succeeded; a logging failure must not
# break delivery semantics or change the exit code.
if [ "$TARGET" = Lead ]; then
  taskctl_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
  verdicts='CONFIRM|CONFIRM_WITH_FIXES|PARTIAL|CHALLENGE|REJECT'
  if [ -x "$taskctl_dir/taskctl.sh" ]; then
    if done_line=$(printf '%s' "$MESSAGE" | grep -oE "^\[DONE\] [A-Za-z0-9._-]+: #[0-9]+ ($verdicts|$(printf '%s' "$verdicts" | tr '[:upper:]' '[:lower:]')) — .+$" 2>/dev/null); then
      # NOTICE/MICRO: no handback file; the task id and the evidence travel inline.
      done_id=$(printf '%s' "$done_line" | sed -E 's/^\[DONE\] [A-Za-z0-9._-]+: #([0-9]+) .*$/\1/')
      done_verdict=$(printf '%s' "$done_line" | sed -E "s/^\[DONE\] [A-Za-z0-9._-]+: #[0-9]+ ($verdicts|$(printf '%s' "$verdicts" | tr '[:upper:]' '[:lower:]')) — .*$/\1/" | tr '[:lower:]' '[:upper:]')
      done_note=$(printf '%s' "$done_line" | sed -E 's/^\[DONE\] [A-Za-z0-9._-]+: #[0-9]+ [A-Za-z_]+ — //')
      (cd -- "$SLP_ROOT" && HERDR_ENV=1 HERDR_WORKSPACE_ID="${HERDR_WORKSPACE_ID:-}" \
        bash "$taskctl_dir/taskctl.sh" complete "$done_id" "$done_verdict" "$done_note" >/dev/null 2>&1) \
        && printf 'slp-send: dashboard updated for task %s (NOTICE/MICRO)\n' "$done_id" >&2 \
        || printf 'slp-send: WARNING — dashboard update failed for task %s\n' "$done_id" >&2
    elif done_line=$(printf '%s' "$MESSAGE" | grep -oE "^\[DONE\] [A-Za-z0-9._-]+: [^ ]+ — ($verdicts|$(printf '%s' "$verdicts" | tr '[:upper:]' '[:lower:]'))$" 2>/dev/null); then
      done_peer=$(printf '%s' "$done_line" | sed -E 's/^\[DONE\] ([A-Za-z0-9._-]+): .*$/\1/')
      done_path=$(printf '%s' "$done_line" | sed -E 's/^\[DONE\] [A-Za-z0-9._-]+: ([^ ]+) — .*$/\1/' | tr -d "\"'\`")
      done_verdict=$(printf '%s' "$done_line" | sed -E 's/^\[DONE\] [A-Za-z0-9._-]+: [^ ]+ — ([A-Za-z_]+)$/\1/' | tr '[:lower:]' '[:upper:]')
      (cd -- "$SLP_ROOT" && HERDR_ENV=1 HERDR_WORKSPACE_ID="${HERDR_WORKSPACE_ID:-}"         bash "$taskctl_dir/taskctl.sh" callback "$done_peer" "$done_path" "$done_verdict" >/dev/null 2>&1)         && printf 'slp-send: dashboard updated for %s\n' "$done_peer" >&2         || printf 'slp-send: WARNING — dashboard update failed for %s\n' "$done_peer" >&2
    fi
  fi
fi
exit "$status"
