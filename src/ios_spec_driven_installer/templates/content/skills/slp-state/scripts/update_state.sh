#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# SLP State Transition Script
# Atomic lifecycle state operations on herdr-context/<peer>/_state/status.json
# ==============================================================================

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE_ROOT="$(cd "$SCRIPT_DIR/../../../../" && pwd)"

usage() {
  cat << 'HELP'
Usage: update_state.sh <action> [arguments...]

Actions:
  start <peer> <task_id>
      Transition to "busy", assign current_task and current_task_started_at.

  done <peer> <task_id> <answer_path> <summary>
      Transition to "idle", update last_task, last_answer_path,
      last_answer_summary, and auto-compile context-compact.md.

  idle <peer>
      Transition to "idle", reset current_task = null.

  constraint <peer> <do|do_not> "<text>"
      Add a norm to known_constraints.do or known_constraints.do_not.

  risk <peer> "<text>"
      Add a risk to known_risks.

  question <peer> <task_id> "<text>"
      Add an open question to open_questions.

Examples:
  bash .agents/skills/slp-state/scripts/update_state.sh start engineer-agy 024
  bash .agents/skills/slp-state/scripts/update_state.sh done engineer-agy 024 "herdr-context/engineer-agy/024-answer.md" "Finished convert screen"

Fingerprint (cheap staleness check, see slp-state SKILL.md §5):
  bash .agents/skills/slp-state/scripts/state_fingerprint.sh engineer-agy

Note: every mutating action below also prints a fresh fingerprint on
success — record it and skip re-reading unchanged state later.
HELP
  exit 1
}

if [ $# -lt 2 ]; then
  usage
fi

ACTION="$1"
PEER="$2"
STATE="$WORKSPACE_ROOT/herdr-context/$PEER/_state/status.json"

if [ ! -f "$STATE" ]; then
  echo "❌ Error: State file not found at $STATE" >&2
  exit 1
fi

NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)

atomic_update() {
  local jq_expr="$1"
  shift
  local tmp="$STATE.tmp.$$"
  trap 'rm -f "$tmp"' EXIT INT TERM
  if jq "$jq_expr" "$@" "$STATE" > "$tmp"; then
    mv "$tmp" "$STATE"
    trap - EXIT INT TERM
  else
    rm -f "$tmp"
    trap - EXIT INT TERM
    echo "❌ Error: Failed to execute atomic JSON update" >&2
    return 1
  fi
}

case "$ACTION" in
  start)
    if [ $# -lt 3 ] || [ -z "${3:-}" ]; then
      echo "❌ Usage: $0 start <peer> <task_id>" >&2
      exit 1
    fi
    TASK_ID="$3"
    atomic_update \
      '.state = "busy" | .current_task = $task_id | .current_task_started_at = $now' \
      --arg task_id "$TASK_ID" \
      --arg now "$NOW"
    echo "✔ [$PEER] State transitioned to BUSY (task: $TASK_ID)"
    ;;

  done)
    if [ $# -lt 5 ] || [ -z "${3:-}" ] || [ -z "${4:-}" ] || [ -z "${5:-}" ]; then
      echo "❌ Usage: $0 done <peer> <task_id> <answer_path> <summary>" >&2
      exit 1
    fi
    TASK_ID="$3"
    ANSWER_PATH="$4"
    SUMMARY="$5"
    atomic_update \
      '.state = "idle"
       | .current_task = null
       | .current_task_started_at = null
       | .last_task = $task_id
       | .last_completed_at = $now
       | .last_answer_path = $ans
       | .last_answer_summary = $sum' \
      --arg task_id "$TASK_ID" \
      --arg ans "$ANSWER_PATH" \
      --arg sum "$SUMMARY" \
      --arg now "$NOW"
    echo "✔ [$PEER] State transitioned to IDLE (last_task: $TASK_ID)"

    # Auto-update context-compact.md
    if [ -f "$SCRIPT_DIR/compile_compact.sh" ]; then
      bash "$SCRIPT_DIR/compile_compact.sh" "$PEER" "$WORKSPACE_ROOT"
    fi
    ;;

  idle)
    atomic_update \
      '.state = "idle" | .current_task = null | .current_task_started_at = null'
    echo "✔ [$PEER] State transitioned to IDLE"
    ;;

  constraint)
    if [ $# -lt 4 ] || [ -z "${3:-}" ] || [ -z "${4:-}" ]; then
      echo "❌ Usage: $0 constraint <peer> <do|do_not> <text>" >&2
      exit 1
    fi
    TYPE="$3"
    TEXT="$4"
    if [ "$TYPE" != "do" ] && [ "$TYPE" != "do_not" ]; then
      echo "❌ Error: Type must be 'do' or 'do_not'" >&2
      exit 1
    fi
    atomic_update \
      '(.known_constraints // {}) as $c | .known_constraints = $c | .known_constraints[$type] = (((.known_constraints[$type] // []) + [$text]) | unique)' \
      --arg type "$TYPE" \
      --arg text "$TEXT"
    echo "✔ [$PEER] Added constraint to '\''$TYPE'\'': $TEXT"
    ;;

  risk)
    if [ $# -lt 3 ] || [ -z "${3:-}" ]; then
      echo "❌ Usage: $0 risk <peer> <text>" >&2
      exit 1
    fi
    TEXT="$3"
    atomic_update \
      '.known_risks = (((.known_risks // []) + [$text]) | unique)' \
      --arg text "$TEXT"
    echo "✔ [$PEER] Added risk: $TEXT"
    ;;

  question)
    if [ $# -lt 4 ] || [ -z "${3:-}" ] || [ -z "${4:-}" ]; then
      echo "❌ Usage: $0 question <peer> <task_id> <text>" >&2
      exit 1
    fi
    TASK_ID="$3"
    TEXT="$4"
    atomic_update \
      '.open_questions = ((.open_questions // []) + [{"question": $text, "raised_in": $task_id, "raised_at": $now}])' \
      --arg text "$TEXT" \
      --arg task_id "$TASK_ID" \
      --arg now "$NOW"
    echo "✔ [$PEER] Added open question for task $TASK_ID"
    ;;

  *)
    echo "❌ Unknown action: $ACTION" >&2
    usage
    ;;
esac

# Emit a fresh fingerprint so the caller can record it and skip re-reading
# unchanged state later (see state_fingerprint.sh + slp-state SKILL.md §5).
# Gated + failure-proof: never fails the state transition itself.
if [ -f "$SCRIPT_DIR/state_fingerprint.sh" ]; then
  bash "$SCRIPT_DIR/state_fingerprint.sh" "$PEER" "$WORKSPACE_ROOT" 2>/dev/null || true
fi
