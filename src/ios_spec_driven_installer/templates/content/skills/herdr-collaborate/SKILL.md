---
name: herdr-collaborate
description: Coordinate safe worker-to-worker collaboration in Herdr. Use when a worker needs information or review from another worker, when main must route a consultation or child task, or when deciding whether a direct message is sufficient versus a durable request and answer.
---

# COORDINATE WORKER COLLABORATION

## Authority

- **Main** is the only scheduler: it assigns roles, creates consultation/child tasks, changes priorities, and resolves dependency conflicts.
- A worker may choose a communication channel, but may not assign work, modify another worker's state, or change another worker's scope.
- The owner of the parent task remains accountable after receiving consultation.

## Triage

| Need | Use | Durable artifact |
|---|---|---|
| One factual clarification; wrong answer has no/low impact | Direct message | No; owner cites it in final answer if used |
| Evidence, review, a decision, or possible scope change | Consultation | Yes: consultation request + answer |
| Independent implementation/research work | Child task | Yes: standard request + answer |

Never use a direct message when the answer changes architecture, UI direction, data behavior, security, cost, or scope.

## Direct message

1. Read `herdr-context/_registry/workers.json` and select a worker with the relevant role.
2. If `HERDR_ENV` is not `1`, do not attempt Herdr control. Write a consultation request for main instead.
3. Send only this compact envelope:

```text
[QUESTION] parent=<owner>/<NNN> impact=<none|low>
Need: <one answerable fact>
Reply: <fact and file:path:line when available>
```

4. Do not wait indefinitely. If no answer is available promptly or the impact becomes medium/high, escalate to consultation.
5. The recipient answers the fact only; it does not start a task or edit files.

## Consultation

The parent owner writes `herdr-context/<owner>/<NNN>-consultation-YYYY-MM-DD-<topic>.md`:

```markdown
# Consultation — <topic>
**Parent:** <owner>/<NNN>
**Requested role:** <role>
**Impact:** <medium|high>

## Question
<precise decision or evidence needed>

## Context
- <relevant files/answers>

## Required answer
- <decision/facts and file:path:line evidence>
- <assumptions or unverified points>
```

Then notify main with the file path. Main selects a worker through `herdr-roster`, creates a normal request in that worker's directory with `task_kind: consultation`, and gives the resulting answer path to the parent owner. Do not ping a peer directly for this class of work.

## Child task

The parent owner sends main: parent task ID, desired role, bounded task, expected output, affected files, and whether it blocks the parent. Main alone creates the child request. The child request contains `parent_task`, `owner`, and `task_kind: child`.

## Safety rules

- Each worker writes only `herdr-context/<self>/_state/status.json`; use atomic temp-file plus rename.
- Do not edit the same file in parallel without a main-defined file boundary or separate worktree.
- If a consultant needs the parent owner's input, notify main. Do not create a peer-to-peer wait cycle.
- Answers that affect the parent task must be represented by an answer artifact or cited source, never terminal scrollback alone.
