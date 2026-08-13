---
name: herdr-roster
description: Assign worker roles and route Herdr tasks using a shared capability registry. Use when main starts workers, assigns or changes their roles, calibrates worker capability, or selects the best worker for a task or consultation.
---

# MANAGE WORKER ROLE ROSTER

## Authority and location

**Main is the only writer and authority** for worker roles. Workers read the registry but never change it.

Store it at `herdr-context/_registry/workers.json`. It is separate from per-worker runtime state: role/capability is shared routing data; `status.json` remains a worker-owned lifecycle record.

## Schema v1

```json
{
  "schema_version": 1,
  "updated_at": "2026-08-14T00:00:00Z",
  "coordinator": {
    "logical_name": "main",
    "pane_id": "w1:p1",
    "updated_at": "2026-08-14T00:00:00Z"
  },
  "workers": {
    "<worker-id>": {
      "logical_name": "worker-a",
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

`worker-id` is dynamic. `logical_name` and `pane_id` are transport targets; role is separate. Never infer a role from the name, model, pane label, or tier.

## Main workflow

1. Discover live workers and their availability through `herdr agent list`; use the result only for transport/status.
2. Set `coordinator.logical_name` to the main agent's actual logical name and `coordinator.pane_id` to its current pane ID. Refresh both whenever main is renamed or moved.
3. For every live worker, set its actual `logical_name` and `pane_id`; refresh both whenever it is renamed or moved.
4. Assign a role in the registry when starting or repurposing a worker. Set `confidence: provisional` unless evidence already exists.
5. Send the worker a bootstrap prompt naming its own role and instructing it to read the registry and `herdr-collaborate` before work.
6. After a bounded calibration task, update `strengths`, exclusions, evidence, and confidence. Main may increase, reduce, or remove the role.
7. Write registry changes atomically: write `<path>.tmp`, then rename to `workers.json`.

## Resolve main target

Workers must never assume the coordinator is named `main` or `codex`.

1. Read `.coordinator.logical_name` and `.coordinator.pane_id` from the registry.
2. In Tier 1, attempt `herdr agent get <logical_name>` only when `logical_name` is non-empty.
3. If that lookup fails, use `herdr pane run <pane_id> "<message>"` only when `pane_id` is present.
4. If neither target resolves, write the durable request/answer artifact and leave the worker state accurate; do not mark the parent task complete. Main will discover it by polling.

## Resolve worker target

For direct low-impact messages, resolve the recipient in the same order:

1. Read `.workers[<worker-id>].logical_name` and `.workers[<worker-id>].pane_id`.
2. Attempt `herdr agent get <logical_name>` only when the logical name is non-empty.
3. If it fails, use `herdr pane run <pane_id> "<message>"` only when the pane ID is present.
4. If neither target resolves, do not claim the fact was obtained; escalate to a consultation through main.

## Routing

For a task or consultation, main selects in this order:

1. An explicitly named worker, if available and not excluded by role constraints.
2. An idle worker whose `role` and `strengths` match the requested work, ranked by confidence (`established`, `calibrated`, `provisional`).
3. An idle generalist, only when the request does not require specialized judgment.
4. No assignment: report that no suitable worker is available rather than silently routing a high-risk task to an incompatible role.

Record why the worker was selected in the task request's `## Routing` section.

## Bootstrap prompt

```text
You are worker=<worker-id>. Your assigned role is <role>; confidence=<level>.
Read herdr-context/_registry/workers.json and the herdr-collaborate protocol before work.
You may direct-message another worker only for low-impact factual clarification.
When you receive a valid direct question, reply directly to its reply target before continuing work.
For a decision, scope change, or subtask, write a consultation request and notify main.
Never assign work, alter another worker's state, or edit overlapping files without main's scope.
```

## Constraints

- Keep the registry small and evidence-backed; it is a routing aid, not performance history.
- Do not put secrets, raw transcripts, or volatile live status in the registry.
- Do not alter `schema_version` without an explicit migration.
