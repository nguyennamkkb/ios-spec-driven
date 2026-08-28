#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# SLP Workspace Bootstrap & Multi-Agent Tab Automation Script
# 1. Enforces `<role>-<agent>` naming (e.g. scout-omp, engineer-codex, reviewer-pi)
# 2. Automatically creates Global MEMORY.md and Per-Peer _state/MEMORY.md
# 3. Automatically creates Herdr tabs/panes for each peer
# 4. Launches the agent CLI engine and primes mandatory skills: slp-peer, slp-state, slp-collab
# 5. Binds exact live pane_ids into _registry/peers.json
# ==============================================================================

WORKSPACE_ROOT="$(pwd)"
CONTEXT_DIR="$WORKSPACE_ROOT/herdr-context"
REGISTRY_FILE="$CONTEXT_DIR/_registry/peers.json"
SESSIONS_FILE="$CONTEXT_DIR/_registry/saved_sessions.json"
GLOBAL_MEMORY_FILE="$CONTEXT_DIR/MEMORY.md"
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)

echo "==> [1/5] Ensuring SLP directory hierarchy & Global MEMORY.md..."
mkdir -p "$CONTEXT_DIR/_registry"
mkdir -p "$CONTEXT_DIR/_attention"
mkdir -p "$CONTEXT_DIR/_decisions"

# Initialize Global Project MEMORY.md if missing
if [ ! -f "$GLOBAL_MEMORY_FILE" ]; then
  cat > "$GLOBAL_MEMORY_FILE" <<EOF
# Global Project Memory
> Bộ nhớ dài hạn chung của toàn bộ dự án. Mọi Agent (Lead và Peers) đều phải đọc trước khi thực hiện nhiệm vụ.

## 1. Core Architecture & Stack Invariants (Ràng buộc Kiến trúc Nền tảng)
- (Initialized on $NOW)

## 2. Discovered Framework & SDK Quirks (Điểm kỳ dị của Framework)
- (No framework quirks recorded yet)

## 3. Lessons Learned & Hard Prohibitions (Bài học Thực chiến & Điều Cấm)
- \`[Single Writer]\`: Mỗi module chỉ có duy nhất 1 write owner tại 1 thời điểm.
- \`[No Solo Lead]\`: Lead tuyệt đối không tự viết code hay tự tạo deliverable; bắt buộc dispatch sang Herdr pane riêng của Peer.
- \`[Mandatory Skills]\`: Mọi Peer bắt buộc bám sát tối thiểu 3 skill: \`slp-peer\`, \`slp-state\`, \`slp-collab\`.

## 4. Key Accepted Decisions (Các Quyết định Then chốt Đã Chốt)
- (No decisions recorded yet)
EOF
  echo "    ✔ Initialized Global Project MEMORY.md"
else
  echo "    ℹ Preserved existing Global Project MEMORY.md"
fi

TARGET_PEERS=()

# Determine peers to initialize / restore:
if [ $# -gt 0 ]; then
  TARGET_PEERS=("$@")
  echo "    → Target peers specified via arguments: ${TARGET_PEERS[*]}"
elif [ -f "$SESSIONS_FILE" ]; then
  SAVED=$(jq -r '.sessions[].name // empty' "$SESSIONS_FILE" 2>/dev/null || true)
  if [ -n "$SAVED" ]; then
    while IFS= read -r peer; do
      [ -n "$peer" ] && TARGET_PEERS+=("$peer")
    done <<< "$SAVED"
    echo "    → Auto-restoring existing saved sessions: ${TARGET_PEERS[*]}"
  fi
elif [ -f "$REGISTRY_FILE" ]; then
  REG_PEERS=$(jq -r '.peers | keys[] // empty' "$REGISTRY_FILE" 2>/dev/null || true)
  if [ -n "$REG_PEERS" ]; then
    while IFS= read -r peer; do
      [ -n "$peer" ] && TARGET_PEERS+=("$peer")
    done <<< "$REG_PEERS"
    echo "    → Re-activating existing peers from registry: ${TARGET_PEERS[*]}"
  fi
fi

if [ ${#TARGET_PEERS[@]} -eq 0 ]; then
  TARGET_PEERS=("scout-omp" "engineer-codex")
  echo "    → Defaulting to baseline peers: ${TARGET_PEERS[*]}"
fi

echo "==> [2/5] Initializing / Synchronizing _registry/peers.json & saved_sessions.json..."
if [ ! -f "$REGISTRY_FILE" ]; then
  cat > "$REGISTRY_FILE" <<EOF
{
  "schema_version": 1,
  "updated_at": "$NOW",
  "Lead": {
    "logical_name": "Lead",
    "engine": "lead-cli",
    "pane_id": "w1:p1",
    "updated_at": "$NOW"
  },
  "peers": {}
}
EOF
fi

# Register each peer with `<role>-<agent>` parsing
for PEER in "${TARGET_PEERS[@]}"; do
  ROLE="generalist"
  ENGINE="cli"

  if [[ "$PEER" =~ ^([^-]+)-(.*)$ ]]; then
    PREFIX="${BASH_REMATCH[1]}"
    ENGINE="${BASH_REMATCH[2]}"
    
    if [[ "$PREFIX" =~ scout ]]; then
      ROLE="scout"
    elif [[ "$PREFIX" =~ engineer|eng ]]; then
      ROLE="engineer"
    elif [[ "$PREFIX" =~ review|sec|audit ]]; then
      ROLE="reviewer"
    elif [[ "$PREFIX" =~ design|ui ]]; then
      ROLE="designer"
    else
      ROLE="$PREFIX"
    fi
  else
    if [[ "$PEER" =~ scout ]]; then ROLE="scout"; fi
    if [[ "$PEER" =~ engineer ]]; then ROLE="engineer"; fi
  fi

  STRENGTHS='["task execution"]'
  AVOID="[]"
  case "$ROLE" in
    scout)
      STRENGTHS='["architecture exploration", "spec audit", "framework research"]'
      AVOID='["code mutation"]'
      ;;
    engineer)
      STRENGTHS='["core implementation", "unit testing", "refactoring"]'
      AVOID='[]'
      ;;
    reviewer)
      STRENGTHS='["code review", "adversarial security audit", "contract verification"]'
      AVOID='["code mutation"]'
      ;;
    designer)
      STRENGTHS='["wireframe design", "ASCII UI mapping", "HIG compliance"]'
      AVOID='["code mutation"]'
      ;;
  esac

  EXISTS=$(jq --arg p "$PEER" '.peers[$p] // empty' "$REGISTRY_FILE")
  if [ -z "$EXISTS" ]; then
    jq --arg p "$PEER" --arg role "$ROLE" --arg eng "$ENGINE" --argjson str "$STRENGTHS" --argjson avoid "$AVOID" --arg ts "$NOW" \
      '.updated_at = $ts | .peers[$p] = {
        "logical_name": $p,
        "role": $role,
        "engine": $eng,
        "pane_id": "unknown",
        "mandatory_skills": ["slp-peer", "slp-state", "slp-collab"],
        "strengths": $str,
        "avoid_without_review": $avoid,
        "confidence": "provisional",
        "evidence": []
      }' "$REGISTRY_FILE" > "$REGISTRY_FILE.tmp" && mv "$REGISTRY_FILE.tmp" "$REGISTRY_FILE"
    echo "    ✔ Registered peer: $PEER (role: $ROLE, engine: $ENGINE, mandatory_skills: [slp-peer, slp-state, slp-collab])"
  else
    echo "    ℹ Preserved peer: $PEER (role: $(jq -r --arg p "$PEER" '.peers[$p].role' "$REGISTRY_FILE"), engine: $(jq -r --arg p "$PEER" '.peers[$p].engine // "unknown"' "$REGISTRY_FILE"))"
  fi
done

echo "==> [3/5] Automating Herdr Tabs & Launching Agent CLI Engines..."
HERDR_AVAILABLE=false
if command -v herdr >/dev/null 2>&1; then
  if herdr tab list >/dev/null 2>&1; then
    HERDR_AVAILABLE=true
  fi
fi

if [ "$HERDR_AVAILABLE" = true ]; then
  echo "    ✔ Connected to active Herdr daemon"
  CURRENT_PANES_JSON=$(herdr pane list 2>/dev/null || echo "{}")
  CURRENT_TABS_JSON=$(herdr tab list 2>/dev/null || echo "{}")

  for PEER in "${TARGET_PEERS[@]}"; do
    ENGINE=$(jq -r --arg p "$PEER" '.peers[$p].engine // "cli"' "$REGISTRY_FILE")
    ROLE=$(jq -r --arg p "$PEER" '.peers[$p].role // "generalist"' "$REGISTRY_FILE")
    
    EXISTING_PANE_ID=$(echo "$CURRENT_PANES_JSON" | jq -r --arg lbl "$PEER" '.result.panes[] | select(.label == $lbl) | .pane_id' | head -1 || true)
    
    if [ -z "$EXISTING_PANE_ID" ]; then
      EXISTING_TAB_ID=$(echo "$CURRENT_TABS_JSON" | jq -r --arg lbl "$PEER" '.result.tabs[] | select(.label == $lbl) | .tab_id' | head -1 || true)
      if [ -n "$EXISTING_TAB_ID" ]; then
        EXISTING_PANE_ID=$(echo "$CURRENT_PANES_JSON" | jq -r --arg tid "$EXISTING_TAB_ID" '.result.panes[] | select(.tab_id == $tid) | .pane_id' | head -1 || true)
      fi
    fi

    if [ -n "$EXISTING_PANE_ID" ]; then
      echo "    ℹ Tab already active for $PEER on pane $EXISTING_PANE_ID"
      PANE_ID="$EXISTING_PANE_ID"
    else
      echo "    🚀 Creating Herdr tab for $PEER..."
      TAB_RES=$(herdr tab create --label "$PEER" --cwd "$WORKSPACE_ROOT" --no-focus 2>/dev/null || true)
      PANE_ID=$(echo "$TAB_RES" | jq -r '.result.root_pane.pane_id // empty' 2>/dev/null || true)
      
      if [ -n "$PANE_ID" ]; then
        echo "       ✔ Tab created on pane: $PANE_ID"
        if command -v "$ENGINE" >/dev/null 2>&1; then
          echo "       🚀 Launching agent engine '$ENGINE' in pane $PANE_ID..."
          herdr pane send-text "$PANE_ID" "$ENGINE"$'\n' 2>/dev/null || true
        else
          echo "       ℹ Engine binary '$ENGINE' not in PATH. Pane left ready for manual launch."
        fi
      else
        echo "       ⚠️ Could not create tab automatically, fallback to pane ID placeholder."
        PANE_ID="w1:p?"
      fi
    fi

    jq --arg p "$PEER" --arg pane "$PANE_ID" \
      '.peers[$p].pane_id = $pane' "$REGISTRY_FILE" > "$REGISTRY_FILE.tmp" && mv "$REGISTRY_FILE.tmp" "$REGISTRY_FILE"
  done
else
  echo "    ⚠️ Herdr daemon not responsive. Saved pane templates for manual launch."
fi

# Update saved_sessions.json
cat > "$SESSIONS_FILE" <<EOF
{
  "updated_at": "$NOW",
  "sessions": [
$(
  INDEX=0
  TOTAL=${#TARGET_PEERS[@]}
  for PEER in "${TARGET_PEERS[@]}"; do
    INDEX=$((INDEX + 1))
    ENG=$(jq -r --arg p "$PEER" '.peers[$p].engine // "cli"' "$REGISTRY_FILE")
    ROLE=$(jq -r --arg p "$PEER" '.peers[$p].role // "generalist"' "$REGISTRY_FILE")
    PANE=$(jq -r --arg p "$PEER" '.peers[$p].pane_id // "unknown"' "$REGISTRY_FILE")
    COMMA=","
    if [ "$INDEX" -eq "$TOTAL" ]; then COMMA=""; fi
    echo "    {\"name\": \"$PEER\", \"role\": \"$ROLE\", \"engine\": \"$ENG\", \"pane_id\": \"$PANE\"}$COMMA"
  done
)
  ]
}
EOF
echo "    ✔ Synchronized session file: _registry/saved_sessions.json"

echo "==> [4/5] Ensuring per-peer _state & _state/MEMORY.md files..."
for PEER in "${TARGET_PEERS[@]}"; do
  PEER_STATE_DIR="$CONTEXT_DIR/$PEER/_state"
  PEER_MEMORY_FILE="$PEER_STATE_DIR/MEMORY.md"
  mkdir -p "$PEER_STATE_DIR"
  
  # Initialize per-peer _state/MEMORY.md if missing
  if [ ! -f "$PEER_MEMORY_FILE" ]; then
    cat > "$PEER_MEMORY_FILE" <<EOF
# Long-Term Memory — $PEER
> Bộ nhớ dài hạn của $PEER. Tự động tích lũy kinh nghiệm, pattern và bài học sau mỗi task.

## Mandatory Skills & Protocols
- \`.agents/skills/slp-peer/SKILL.md\`
- \`.agents/skills/slp-state/SKILL.md\`
- \`.agents/skills/slp-collab/SKILL.md\`

## 1. Discovered Framework & SDK Quirks (Điểm kỳ dị Nền tảng)
- (None recorded yet)

## 2. Hard Invariants & Lessons Learned (Bài học Xương máu)
- (None recorded yet)

## 3. Recurring Patterns & Workarounds (Mẫu thiết kế quen thuộc)
- (None recorded yet)

## 4. Key Personal Achievements (Các mốc hoàn thành then chốt)
- (Initialized on $NOW)
EOF
    echo "    ✔ Initialized memory: $PEER/_state/MEMORY.md"
  else
    echo "    ℹ Preserved memory: $PEER/_state/MEMORY.md"
  fi

  if [ ! -f "$PEER_STATE_DIR/status.json" ]; then
    cat > "$PEER_STATE_DIR/status.json" <<EOF
{
  "schema_version": 1,
  "peer": "$PEER",
  "tier": 1,
  "state": "idle",
  "current_task": null,
  "current_task_started_at": null,
  "last_task": null,
  "last_completed_at": null,
  "last_answer_path": null,
  "last_answer_summary": null,
  "queue_depth": 0,
  "pending": [],
  "known_risks": [],
  "known_constraints": {
    "do": [],
    "do_not": []
  },
  "open_questions": []
}
EOF
    echo "    ✔ Initialized state: $PEER/_state/status.json"
  else
    echo "    ℹ Preserved state: $PEER/_state/status.json"
  fi

  if [ ! -f "$PEER_STATE_DIR/context-compact.md" ]; then
    cat > "$PEER_STATE_DIR/context-compact.md" <<EOF
# Peer Compact — $PEER
**Generated:** $NOW
**Tier:** 1
**State:** idle

## Identity
- Name: $PEER
- Role: $(jq -r --arg p "$PEER" '.peers[$p].role // "generalist"' "$REGISTRY_FILE")
- Engine: $(jq -r --arg p "$PEER" '.peers[$p].engine // "cli"' "$REGISTRY_FILE")
- Mandatory Skills: [slp-peer, slp-state, slp-collab]

## Current State
- state: idle
- current_task: none
- last_completed: none
- last_summary: none

## Recurring Constraints
**DO:**
- none

**DO NOT:**
- none

## Recent Handbacks
- (No completed tasks yet)

## Active Risks
- none

## Open Questions
- none

---
*Initialized by slp-init. Source of truth remains status.json and handback artifacts.*
EOF
    echo "    ✔ Initialized cache: $PEER/_state/context-compact.md"
  fi
done

echo "==> [5/5] Final Validation & Live Coordinates..."
if [ -f "$REGISTRY_FILE" ]; then
  echo "✅ SLP Multi-Agent Topology & Long-Term Memory are READY!"
  echo
  echo "Active Peer Registry, Live Panes & Mandatory Skills:"
  jq -r '.peers | to_entries[] | "  • \(.key) [role=\(.value.role), engine=\(.value.engine)] -> pane: \(.value.pane_id) | skills: [slp-peer, slp-state, slp-collab]"' "$REGISTRY_FILE"
  echo
  echo "⚠️  ORCHESTRATION INVARIANT: Lead must NEVER self-execute tasks. Dispatch all assignments to the live panes above!"
fi
