---
name: herdr-roster
description: Assign peer roles and route Herdr tasks using a shared capability registry. Use when Lead starts peers, assigns or changes their roles, calibrates peer capability, or selects the best peer for a task or consultation.
---

# MANAGE PEER ROLE ROSTER

## Authority and location

**Lead is the only writer and authority** for peer roles. Peers read the registry but never change it.

Store it at `herdr-context/_registry/peers.json`. It is separate from per-peer runtime state: role/capability is shared routing data; `status.json` remains a peer-owned lifecycle record.

## Schema v1

```json
{
  "schema_version": 1,
  "updated_at": "2026-08-14T00:00:00Z",
  "Lead": {
    "logical_name": "Lead",
    "pane_id": "w1:p1",
    "updated_at": "2026-08-14T00:00:00Z"
  },
  "peers": {
    "<peer-id>": {
      "logical_name": "peer-a",
      "pane_id": "w1:p2",
      "role": "ux_ui_specialist",
      "strengths": ["native iOS UI review"],
      "avoid_without_review": ["security"],
      "confidence": "provisional",
      "evidence": []
    }
  }
}
```

`peer-id` is dynamic. `logical_name` and `pane_id` are transport targets; role is separate. Never infer a role from the name, model, pane label, or tier.

## Lead workflow

1. Discover live peers and their availability through `herdr agent list`; use the result only for transport/status.
2. Set `Lead.logical_name` to the Lead agent's actual logical name and `Lead.pane_id` to its current pane ID. Refresh both whenever Lead is renamed or moved.
3. For every live peer, set its actual `logical_name` and `pane_id`; refresh both whenever it is renamed or moved.
4. Assign a role in the registry when starting or repurposing a peer. Set `confidence: provisional` unless evidence already exists.
5. Send the peer a bootstrap prompt naming its own role and instructing it to read the registry and `herdr-collaborate` before work.
6. After a bounded calibration task, update `strengths`, exclusions, evidence, and confidence. Lead may increase, reduce, or remove the role.
7. Write registry changes atomically: write `<path>.tmp`, then rename to `peers.json`.

## Resolve Lead target

Peers must never assume the Lead is named `Lead` or `codex`.

1. Read `.Lead.logical_name` and `.Lead.pane_id` from the registry.
2. In Tier 1, attempt `herdr agent get <logical_name>` only when `logical_name` is non-empty.
3. If that lookup fails, use `herdr pane run <pane_id> "<message>"` only when `pane_id` is present.
4. If neither target resolves, write the durable request/answer artifact and leave the peer state accurate; do not mark the parent task complete. Lead will discover it by polling.

## Resolve peer target

For direct low-impact messages, resolve the recipient in the same order:

1. Read `.peers[<peer-id>].logical_name` and `.peers[<peer-id>].pane_id`.
2. Attempt `herdr agent get <logical_name>` only when the logical name is non-empty.
3. If it fails, use `herdr pane run <pane_id> "<message>"` only when the pane ID is present.
4. If neither target resolves, do not claim the fact was obtained; escalate to a consultation through Lead.

## Routing

For a task or consultation, Lead selects in this order:

1. An explicitly named peer, if available and not excluded by role constraints.
2. An idle peer whose `role` and `strengths` match the requested work, ranked by confidence (`established`, `calibrated`, `provisional`).
3. An idle generalist, only when the request does not require specialized judgment.
4. No assignment: report that no suitable peer is available rather than silently routing a high-risk task to an incompatible role.

Record why the peer was selected in the task request's `## Routing` section.

## Bootstrap prompt

```text
You are peer=<peer-id>. Your assigned role is <role>; confidence=<level>.
Read herdr-context/_registry/peers.json and the herdr-collaborate protocol before work.
You may direct-message another peer only for low-impact factual clarification.
When you receive a valid direct question, reply directly to its reply target before continuing work.
For a decision, scope change, or subtask, write a consultation request and notify Lead.
Never assign work, alter another peer's state, or edit overlapping files without Lead's scope.
```

## Constraints

- Keep the registry small and evidence-backed; it is a routing aid, not performance history.
- Do not put secrets, raw transcripts, or volatile live status in the registry.
- Do not alter `schema_version` without an explicit migration.
