---
name: lsp-init
description: Bootstrap, initialize, and kickoff a new project workspace for SLP orchestration in Herdr. Contains the complete end-to-end Project Kickoff Playbook (Intake -> Bootstrap -> Architecture -> Delivery) and automated scripts to initialize the `herdr-context/` hierarchy.
---

# SLP INIT: WORKSPACE BOOTSTRAP, ENGINE SELECTION & TAB AUTOMATION

## Overview
Use `lsp-init` when:
- **Starting a brand new project:** Ask Human for backend agent engines (`omp`, `codex`, `pi`, `opencode2`, `claude`, etc.), auto-create Herdr tabs, and launch agents.
- **Resuming an existing project:** Auto-restore exact saved sessions, verify active panes, and reconnect without overwriting historical state.
- **Onboarding dynamic peers:** Register specialized agents on the fly (e.g. `designer-omp`, `sec-codex`).

Detailed kickoff playbook: [Project Kickoff Playbook](references/PROJECT_KICKOFF_PLAYBOOK.md).

---

## 1. Engine Selection & Naming Standard: `<role>-<agent>`

To maintain strict visibility and control over what engine runs what role, **all peers MUST be named as `<role>-<agent>`**:

| Role Prefix | Allowed Actions | Engine Suffix Examples | Standard Peer Name |
| :--- | :--- | :--- | :--- |
| `scout-` | `no-write` (Research, spec audit, HIG) | `omp`, `codex`, `pi`, `claude` | `scout-omp`, `scout-codex` |
| `engineer-` | `write-bounded` (Code implementation, tests) | `codex`, `pi`, `opencode2`, `agy` | `engineer-codex`, `engineer-pi` |
| `reviewer-` | `no-write` (Security review, contract audit) | `pi`, `claude`, `codex` | `reviewer-pi`, `reviewer-claude` |
| `designer-` | `no-write` (Wireframes, UX flow) | `omp`, `claude` | `designer-omp`, `designer-claude` |

---

## 2. 100% Automated Multi-Agent Setup (`scripts/bootstrap.sh`)

### 2.1 Fresh Setup with Automated Herdr Tab Creation
When starting, Lead asks Human and passes the chosen `<role>-<agent>` pairs:
```bash
bash .agents/skills/lsp-init/scripts/bootstrap.sh scout-omp engineer-codex reviewer-pi
```

**What the script does automatically:**
1. **Creates `herdr-context/` hierarchy** (`_registry/`, `_attention/`, `_decisions/`).
2. **Auto-creates physical tabs in Herdr** via `herdr tab create --label <peer>`.
3. **Launches the agent engine CLI** (`omp`, `codex`, `pi`, etc.) directly inside each pane via `herdr pane send-text`.
4. **Binds exact live `pane_id`s** into `herdr-context/_registry/peers.json`.
5. **Initializes clean `_state/`** (`status.json` and `context-compact.md`) for every peer.
6. **Saves session snapshot** to `_registry/saved_sessions.json`.

### 2.2 Instant Auto-Restore (When Reopening Workspace)
When reopening an existing project:
```bash
bash .agents/skills/lsp-init/scripts/bootstrap.sh
```
*Effect:* Reads `_registry/saved_sessions.json`, detects/re-creates tabs if closed, reconnects live pane IDs, and preserves 100% of historical state.

---

## 3. 4-Phase Kickoff Summary

For complete step-by-step guidance, refer to [references/PROJECT_KICKOFF_PLAYBOOK.md](references/PROJECT_KICKOFF_PLAYBOOK.md):

```
Phase 1: Intake & Engine Selection
├── Problem Statement (1 câu)
├── Review PDR/Spec in spec/
└── Ask Human for Agent Engines (omp, codex, pi, etc.)

Phase 2: Automated Bootstrap & Pane Setup
├── Run scripts/bootstrap.sh <role>-<agent>...
└── Script auto-creates Herdr tabs & launches engines

Phase 3: Architecture Discovery (Scout Lane: no-write)
├── Task 001 for scout-<agent> (dispatched via herdr pane run)
└── Lead creates 001-architecture-baseline.md

Phase 4: Vertical Slicing & Delivery Dispatch
├── Task 002 for engineer-<agent> (dispatched via herdr pane run)
└── Activate lsp-supervisor monitoring
```

---

## 4. Invariant Guarantees
- **Never Solo:** Lead NEVER self-executes peer tasks; all tasks are dispatched to live Herdr panes.
- **Physical Isolation:** Each peer runs in its own Herdr tab with its own isolated context.
- **Zero Configuration Drift:** Pane IDs are tracked in real-time in `_registry/peers.json`.
