#!/usr/bin/env bash
# statectl.sh — SLP Peer Durable State & Lifecycle Control CLI
#
# Provides atomic, standardized mutations for per-peer durable state
# at herdr-context/<peer>/_state/status.json.
# Automatically synchronizes context-compact.md on state transitions.
#
# Usage:
#   statectl.sh start <peer> <task_id>
#   statectl.sh complete <peer> <task_id> <answer_path> <summary> [--no-compact]
#   statectl.sh block <peer> <task_id> <reason> [--no-compact]
#   statectl.sh idle <peer> [--no-compact]
#   statectl.sh add-risk <peer> <risk_text>
#   statectl.sh add-constraint <peer> <do|do_not> <constraint_text>
#   statectl.sh add-question <peer> <question_text> [task_id]
#   statectl.sh show <peer>
#
# Exit codes:
#   0  success
#   1  generic error / precondition failure
#   2  usage error

set -euo pipefail

usage() {
  cat <<'USAGE_EOF' >&2
Usage: statectl.sh <command> [args...]

Commands:
  start <peer> <task_id>
      Transition peer to 'busy' for the specified task.

  complete <peer> <task_id> <answer_path> <summary> [--no-compact]
      Transition peer to 'idle', record task completion, and auto-refresh context-compact.md.

  block <peer> <task_id> <reason> [--no-compact]
      Transition peer to 'blocked' and append the blocking reason to known_risks.

  idle <peer> [--no-compact]
      Reset peer state to 'idle' without clearing last completed task records.

  add-risk <peer> <risk_text>
      Append a risk string to known_risks (deduplicated).

  add-constraint <peer> <do|do_not> <constraint_text>
      Append a constraint to known_constraints.do or known_constraints.do_not.

  add-question <peer> <question_text> [task_id]
      Append an open question with timestamp and originating task ID.

  show <peer>
      Display canonical status.json for the specified peer.

Options:
  --no-compact    Skip auto-compiling context-compact.md on complete/block/idle.
USAGE_EOF
  exit 2
}

[ "$#" -ge 1 ] || usage

SCRIPT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
SLP_ROOT=$(cd -- "$SCRIPT_DIR/../../../.." && pwd -P)
CONTEXT_DIR="$SLP_ROOT/herdr-context"

command -v jq >/dev/null 2>&1 || { echo "statectl: jq is required." >&2; exit 1; }

NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)

resolve_peer_state() {
  local peer="$1"
  local peer_state_dir="$CONTEXT_DIR/$peer/_state"
  local state_file="$peer_state_dir/status.json"

  if [ ! -f "$state_file" ]; then
    if [ -f "$SCRIPT_DIR/init_peer.sh" ]; then
      bash "$SCRIPT_DIR/init_peer.sh" "$peer" "$SLP_ROOT" >/dev/null 2>&1 || true
    fi
  fi

  if [ ! -f "$state_file" ]; then
    echo "statectl: cannot resolve status.json for peer '$peer' at $state_file" >&2
    exit 1
  fi
  printf '%s' "$state_file"
}

run_compile_compact() {
  local peer="$1"
  if [ -f "$SCRIPT_DIR/compile_compact.sh" ]; then
    bash "$SCRIPT_DIR/compile_compact.sh" "$peer" "$SLP_ROOT" >/dev/null 2>&1 || {
      echo "statectl: WARNING — compile_compact.sh failed for $peer" >&2
    }
  fi
}

atomic_jq_update() {
  local state_file="$1"
  shift
  local tmp_file="${state_file}.tmp.$$"
  jq "$@" "$state_file" > "$tmp_file"
  mv "$tmp_file" "$state_file"
}

CMD="$1"
shift

case "$CMD" in
  start)
    [ "$#" -eq 2 ] || usage
    PEER="$1"
    TASK_ID="$2"
    STATE=$(resolve_peer_state "$PEER")

    atomic_jq_update "$STATE" \
      --arg tid "$TASK_ID" \
      --arg ts "$NOW" \
      '.state = "busy"
       | .current_task = $tid
       | .current_task_started_at = $ts'

    echo "statectl: $PEER state -> busy (task=$TASK_ID, started_at=$NOW)"
    ;;

  complete)
    [ "$#" -ge 4 ] || usage
    PEER="$1"
    TASK_ID="$2"
    ANSWER_PATH="$3"
    SUMMARY="$4"
    NO_COMPACT="no"
    if [ "${5:-}" = "--no-compact" ]; then NO_COMPACT="yes"; fi

    STATE=$(resolve_peer_state "$PEER")

    atomic_jq_update "$STATE" \
      --arg tid "$TASK_ID" \
      --arg ans "$ANSWER_PATH" \
      --arg sum "$SUMMARY" \
      --arg ts "$NOW" \
      '.state = "idle"
       | .current_task = null
       | .current_task_started_at = null
       | .last_task = $tid
       | .last_completed_at = $ts
       | .last_answer_path = $ans
       | .last_answer_summary = ($sum | .[0:120])
       | .queue_depth = ([0, (((.queue_depth // 0) - 1))] | max)
       | .pending = (if .pending == null then [] else (.pending | map(select(.nnn != $tid and .id != $tid))) end)'

    if [ "$NO_COMPACT" != "yes" ]; then
      run_compile_compact "$PEER"
    fi

    # Best-effort dashboard sync: immediately link completion into tasks.json
    TASKCTL="$SLP_ROOT/.agents/skills/slp-collab/scripts/taskctl.sh"
    if [ -x "$TASKCTL" ]; then
      VERDICT=$(printf '%s' "$SUMMARY" | grep -oE '^(CONFIRM|CONFIRM_WITH_FIXES|PARTIAL|CHALLENGE|REJECT)' || echo "CONFIRM")
      (cd "$SLP_ROOT" && bash "$TASKCTL" callback "$PEER" "$ANSWER_PATH" "$VERDICT" >/dev/null 2>&1) || true
    fi

    echo "statectl: $PEER state -> idle (completed=$TASK_ID, answer=$ANSWER_PATH)"
    ;;

  block)
    [ "$#" -ge 3 ] || usage
    PEER="$1"
    TASK_ID="$2"
    REASON="$3"
    NO_COMPACT="no"
    if [ "${4:-}" = "--no-compact" ]; then NO_COMPACT="yes"; fi

    STATE=$(resolve_peer_state "$PEER")
    RISK_ENTRY="[BLOCKED] Task $TASK_ID: $REASON"

    atomic_jq_update "$STATE" \
      --arg tid "$TASK_ID" \
      --arg risk "$RISK_ENTRY" \
      --arg ts "$NOW" \
      '.state = "blocked"
       | .known_risks = (((.known_risks // []) + [$risk]) | unique)'

    if [ "$NO_COMPACT" != "yes" ]; then
      run_compile_compact "$PEER"
    fi

    echo "statectl: $PEER state -> blocked (task=$TASK_ID, reason=$REASON)"
    ;;

  idle)
    [ "$#" -ge 1 ] || usage
    PEER="$1"
    NO_COMPACT="no"
    if [ "${2:-}" = "--no-compact" ]; then NO_COMPACT="yes"; fi

    STATE=$(resolve_peer_state "$PEER")

    atomic_jq_update "$STATE" \
      '.state = "idle"
       | .current_task = null
       | .current_task_started_at = null'

    if [ "$NO_COMPACT" != "yes" ]; then
      run_compile_compact "$PEER"
    fi

    echo "statectl: $PEER state -> idle"
    ;;

  add-risk)
    [ "$#" -eq 2 ] || usage
    PEER="$1"
    RISK="$2"
    STATE=$(resolve_peer_state "$PEER")

    atomic_jq_update "$STATE" \
      --arg r "$RISK" \
      '.known_risks = (((.known_risks // []) + [$r]) | unique)'

    echo "statectl: added risk to $PEER: $RISK"
    ;;

  add-constraint)
    [ "$#" -eq 3 ] || usage
    PEER="$1"
    TYPE="$2"
    CONSTRAINT="$3"
    case "$TYPE" in
      do|do_not) ;;
      *) echo "statectl: constraint type must be 'do' or 'do_not'" >&2; exit 2 ;;
    esac
    STATE=$(resolve_peer_state "$PEER")

    atomic_jq_update "$STATE" \
      --arg t "$TYPE" \
      --arg c "$CONSTRAINT" \
      '.known_constraints[$t] = (((.known_constraints[$t] // []) + [$c]) | unique)'

    echo "statectl: added constraint ($TYPE) to $PEER: $CONSTRAINT"
    ;;

  add-question)
    [ "$#" -ge 2 ] || usage
    PEER="$1"
    QUESTION="$2"
    TASK_ID="${3:-unknown}"
    STATE=$(resolve_peer_state "$PEER")

    atomic_jq_update "$STATE" \
      --arg q "$QUESTION" \
      --arg tid "$TASK_ID" \
      --arg ts "$NOW" \
      '.open_questions = ((.open_questions // []) + [{"question":$q, "raised_in":$tid, "raised_at":$ts}])'

    echo "statectl: added question to $PEER: $QUESTION (task=$TASK_ID)"
    ;;

  show)
    [ "$#" -eq 1 ] || usage
    PEER="$1"
    STATE=$(resolve_peer_state "$PEER")
    jq . "$STATE"
    ;;

  -h|--help|help)
    usage
    ;;

  *)
    echo "statectl: unknown command '$CMD'" >&2
    usage
    ;;
esac
