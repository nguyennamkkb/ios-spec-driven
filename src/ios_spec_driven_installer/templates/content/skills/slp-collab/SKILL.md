---
name: slp-collab
description: Send SLP assignments, callbacks, consultations, and attention notices through the shared slp-send.sh wrapper. Also open (slp-open.sh) and close (slp-close.sh) peer agents gracefully.
---

# SLP communication

The shared sender lives only in this skill's `scripts/` directory. All Lead, Peer, and Supervisor messages use it. Run these commands from the project root:

```bash
bash .agents/skills/slp-collab/scripts/slp-send.sh engineer-codex "Read herdr-context/engineer-codex/001-request-YYYY-MM-DD-topic.md and follow it."
bash .agents/skills/slp-collab/scripts/slp-send.sh Lead "[DONE] engineer-codex: herdr-context/engineer-codex/001-answer-YYYY-MM-DD-topic.md — CONFIRM"
```

Use `Lead` or an exact key in `peers.json` under `peers`. To contact Supervisor, Lead first registers it as a named entry under `peers`. The script resolves the registered pane, checks that it hosts a recognized agent in the caller's Herdr workspace, rejects blocked/unknown targets, then calls `herdr pane run` once. Do not send SLP messages with raw Herdr commands or guess pane IDs.

Lead remains responsible for keeping the registry bound to the intended agent; a live pane check does not prove its occupant has not changed. A target may be working when receiving a callback. Assignment availability and scope checks remain the caller's responsibility.

Pass the message as one quoted argument. Prefer single quotes for literal text containing `$`, backticks, or double quotes. Request/answer files, completion sequence, and role boundaries remain unchanged. Council seats still communicate through Lead.

On a nonzero exit, report the error; do not silently skip the message, guess another target, or retry automatically. If transport fails after input may have been sent, delivery is uncertain: verify before sending again. Preserve existing artifacts and task state for reconciliation. A successful send is not proof of receipt or task completion.

No inbox, ACK, queue, daemon, or polling is added. [Sender](scripts/slp-send.sh).

## Opening a peer agent

Use `slp-open.sh` to spin up (or reopen) a peer in Herdr without bypassing the shared transport layer:

```bash
bash .agents/skills/slp-collab/scripts/slp-open.sh engineer-pi --engine pi --role engineer
bash .agents/skills/slp-collab/scripts/slp-open.sh scout-omp --restored   # reopen a closed peer
```

- Creates (or reuses) a Herdr tab labelled `<peer-name>`, launches the engine CLI inside the pane, binds the live `pane_id` into `peers.json`, and writes/refreshes `saved_sessions.json`.
- Initializes `herdr-context/<peer>/_state/{status.json, context-compact.md, MEMORY.md}` if missing.
- **Idempotent**: a peer already live is a no-op (exit 0); a peer in `closed_session` state is reopened (pass `--restored` to tag it explicitly).
- Flags `--engine` and `--role` are optional; both are inferred from the existing registry entry, then from the `<role>-<agent>` name pattern.
- Exit codes: `0` ok, `1` generic, `2` usage, `3` peer, `4` Herdr not responsive, `5` engine binary missing.

[Opener](scripts/slp-open.sh).

## Closing a peer agent

Use `slp-close.sh` to take a peer offline without losing its durable state:

```bash
bash .agents/skills/slp-collab/scripts/slp-close.sh engineer-codex
bash .agents/skills/slp-collab/scripts/slp-close.sh engineer-codex --hard --force   # full wipe (irreversible)
```

- Default mode is `--soft`: closes the Herdr tab hosting the peer's pane, marks the registry entry `closed_session` (pane_id cleared, `closed_at` recorded), and keeps `herdr-context/<peer>/` plus `saved_sessions.json` so `slp-open.sh --restored` (or `bootstrap.sh`) can reattach the peer later.
- `--hard` additionally removes the peer's directory and drops its entry from `peers.json` / `saved_sessions.json`. Not reversible without backup.
- `--force` overrides idempotency when the peer is already marked closed (useful after a stale Herdr restart).
- Exit codes: `0` ok, `1` generic, `2` usage, `3` peer not found, `4` already closed, `5` Herdr failure, `6` preconditions missing (must run inside a Herdr pane with `jq` available).

[Closer](scripts/slp-close.sh).