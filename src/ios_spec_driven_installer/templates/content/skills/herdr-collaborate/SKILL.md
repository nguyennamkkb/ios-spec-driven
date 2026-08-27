---
name: herdr-collaborate
description: Coordinate safe peer-to-peer collaboration in Herdr. Use when a peer needs information or review from another peer, when Lead must route a consultation or child task, or when deciding whether a direct message is sufficient versus a durable request and answer.
---

# COORDINATE PEER COLLABORATION

## Authority

- **Lead** is the only scheduler: it assigns roles, creates consultation/child tasks, changes priorities, and resolves dependency conflicts.
- A peer may choose a communication channel, but may not assign work, modify another peer's state, or change another peer's scope.
- The owner of the parent task remains accountable after receiving consultation.

## Triage

| Need | Use | Durable artifact |
|---|---|---|
| One factual clarification; wrong answer has no/low impact | Direct message | No; owner cites it in final answer if used |
| Evidence, review, a decision, or possible scope change | Consultation | Yes: consultation request + answer |
| Independent implementation/research work | Child task | Yes: standard request + answer |

Never use a direct message when the answer changes architecture, UI direction, data behavior, security, cost, or scope.

## Direct message

Use direct message only for a one-fact, low-impact question. Both peers must be live Tier 1 Herdr agents.

1. Read `herdr-context/_registry/peers.json`; select a peer with the relevant role and resolve its `logical_name`, then `pane_id`, through `herdr-roster`.
2. If `HERDR_ENV` is not `1`, the recipient target does not resolve, or the recipient is not live, do not attempt a direct message. Write a consultation request for Lead instead.
3. Send this compact envelope. `reply_to_*` is mandatory so the recipient can return the message without guessing the sender name or pane.

```text
[QUESTION] parent=<owner>/<NNN> impact=<none|low>
Need: <one answerable fact>
Reply-to-name: <sender logical name>
Reply-to-pane: <sender pane ID>
Reply: [REPLY] parent=<owner>/<NNN> fact=<answer> evidence=<file:path:line|none>
```

4. Send through `herdr agent prompt <logical_name> "<envelope>" --wait --timeout 60000`. If name resolution fails, send through `herdr pane run <pane_id> "<envelope>"` and wait for `[REPLY]` in that pane for at most 60 seconds.
5. The recipient must reply directly to `Reply-to-name` using `herdr agent prompt`; if that target does not resolve, it replies to `Reply-to-pane` using `herdr pane run`. It answers the fact only; it does not start a task or edit files.
6. Sender treats a reply as usable only after receiving `[REPLY]` during the 60-second window. If there is no reply, reply transport fails, or the impact increases, do not use the fact; create a consultation request for Lead.
7. If the sender uses the fact, it acknowledges the direct reply in its final answer with the fact and any evidence. The message itself remains non-durable transport, not the source of truth.

## Consultation

The parent owner writes `herdr-context/<owner>/<NNN>-consultation-YYYY-MM-DD-<topic>.md`:

```markdown
# Consultation — <topic>
**Parent:** <owner>/<NNN>
**Requested role:** <role>
**Impact:** <medium|high>
**Blocking:** <true|false>

## Question
<precise decision or evidence needed>

## Context
- <relevant files/answers>

## Required answer
- <decision/facts and file:path:line evidence>
- <assumptions or unverified points>
```

Then notify Lead with the file path through the Lead target resolved by `herdr-roster`. Lead selects a peer through `herdr-roster`, creates a normal request in that peer's directory with `task_kind: consultation`, and gives the resulting answer path to the parent owner. Do not ping a peer directly for this class of work.

### Completion gate

For `Blocking: true`:

1. Parent owner records the consultation path in its answer draft and remains `busy`; it must not publish its final answer or transition to `idle`.
2. Lead returns the consultant answer path to the parent owner.
3. Parent owner reads that answer, incorporates its conclusion and evidence into the final answer, then follows normal completion order.
4. Only Lead may cancel a blocking consultation. The owner records the cancellation reason in its final answer before completion.

For `Blocking: false`, the owner may complete without waiting, but must cite the consultation answer if it later uses it.

## Child task

The parent owner sends Lead: parent task ID, desired role, bounded task, expected output, affected files, and whether it blocks the parent. Lead alone creates the child request. The child request contains `parent_task`, `owner`, and `task_kind: child`.

## Sealed Council (Blind Design)

Use this when **Lead** needs independent technical judgment on a complex architectural decision or review to avoid "Coordination Theater" (where agents just agree with the loudest voice).

1. **Setup:** Lead creates 2 or more independent Assignment Envelopes with identical `Objective` but potentially different `Role/Disposition` (e.g., Peer A as Scout, Peer B as Reviewer).
2. **First View Isolation:** Lead delegates to the peers concurrently. Crucially, Lead must enforce that Peer A and Peer B do not read each other's directories or answer drafts until both are `idle`.
3. **Reconcile:** Once all council members are done, Lead reads all independent handbacks, identifies contradictions or missed edge cases, and produces a single reconciled final decision.
4. **No Direct Ping:** Peers in a Sealed Council must NEVER ping each other directly. All questions are escalated back to Lead.

## Safety rules

- Each peer writes only `herdr-context/<self>/_state/status.json`; use atomic temp-file plus rename.
- Do not edit the same file in parallel without a Lead-defined file boundary or separate worktree.
- If a consultant needs the parent owner's input, notify Lead. Do not create a peer-to-peer wait cycle.
- Answers that affect the parent task must be represented by an answer artifact or cited source, never terminal scrollback alone.
- A visible answer file is not a done signal. Lead accepts a task only when its state is `idle` and `last_task` matches.
- Lead may audit a direct exchange through the peer transcripts, but does not relay or acknowledge a successful low-impact reply.

## Smoke scenarios

Run these after changing collaboration behavior; create only `herdr-context/` artifacts and do not edit source or commit.

1. **Blocking consultation:** owner creates `Blocking: true`; verify it remains busy until Lead returns the consultant answer and its final answer cites that result.
2. **Direct reply:** owner sends a `[QUESTION]` to a live peer; verify the recipient sends `[REPLY]` to the supplied reply target within 60 seconds. Verify the owner does not use a missing reply and Lead can audit both transcripts.
3. **Peer target fallback:** invalidate the recipient logical name while retaining its pane ID; verify question delivery and direct reply use the fallback without changing task ownership.
4. **Fresh timestamps:** compare the smoke-run UTC time with answer, `last_completed_at`, and compact `Generated`; each must be generated at its own write, not copied from examples or earlier state.
