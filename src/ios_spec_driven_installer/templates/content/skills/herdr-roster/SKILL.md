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
  "workers": {
    "<worker-id>": {
      "role": "ux_ui_specialist",
      "strengths": ["native iOS UI review"],
      "avoid_without_review": ["security"],
      "confidence": "provisional",
      "evidence": []
    }
  }
}
```

`worker-id` is dynamic. Never infer a role from the name, model, pane label, or tier.

## Main workflow

1. Discover live workers and their availability through `herdr agent list`; use the result only for transport/status.
2. Assign a role in the registry when starting or repurposing a worker. Set `confidence: provisional` unless evidence already exists.
3. Send the worker a bootstrap prompt naming its own role and instructing it to read the registry and `herdr-collaborate` before work.
4. After a bounded calibration task, update `strengths`, exclusions, evidence, and confidence. Main may increase, reduce, or remove the role.
5. Write registry changes atomically: write `<path>.tmp`, then rename to `workers.json`.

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
For a decision, scope change, or subtask, write a consultation request and notify main.
Never assign work, alter another worker's state, or edit overlapping files without main's scope.
```

## Constraints

- Keep the registry small and evidence-backed; it is a routing aid, not performance history.
- Do not put secrets, raw transcripts, or volatile live status in the registry.
- Do not alter `schema_version` without an explicit migration.
