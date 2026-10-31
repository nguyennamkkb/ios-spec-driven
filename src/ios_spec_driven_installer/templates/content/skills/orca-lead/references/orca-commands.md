# Orca commands proven on this project (Orca 1.4.244)

Executable: `orca` (no `ORCA_CLI_COMMAND` set on this Mac). Load `orca skills get orchestration` once per session before lifecycle commands.

## Run and inbox

```
orca orchestration run-create --objective "<plans in this session>" --json
scripts/orca-inbox.py wait [--timeout-ms 600000]      # prints delivery id + messages, keepalive lines stripped
scripts/orca-inbox.py ack <delivery_id>
scripts/orca-fleet.py [--worktree <wt>] [--run <run_id>] [--json]   # before every worker-start: workers + terminals BUSY / IDLE-REUSABLE / EXITED / ORPHAN, reuse/close commands
scripts/tasks.py list | next | add … | start <id> --dispatch <ctx> | review <id> --sha | done <id> --sha --evidence | sync --apply   # task board .plans/tasks.json
orca orchestration reply --id <msg_id> --body "<answer>" --json
orca orchestration send --to dispatch:<dispatch_id> --subject PAUSE --body "…" --json
orca orchestration worker-list --run <run_id> --json
orca orchestration worker-list --run <run_id> --terminal-state reclaimable --json
```

`check --wait` prints `{"_keepalive":true,…}` lines every 15 s before the real JSON — parse only the last object (the inbox script does).

## Worktrees

```
scripts/plan-wt.sh open <slug> [--base <ref>]   # orca worktree create --name plan-<slug> --branch plan/<slug> --base-branch <ref> --setup skip
scripts/ui-scope.py main plan/<slug> --repo <wt>   # UI tests the plan's diff reaches (--only-testing lines + [SHARED] files)
scripts/plan-wt.sh status                       # every plan worktree: branch, ahead/behind main, dirty
scripts/plan-wt.sh close <slug> [--force]       # terminals closed, worktree removed (async, waited), merged branch deleted
```

Worktrees land in `~/orca/workspaces/<repo name>/plan-<slug>` (`plan-wt.sh open` prints the path).

## Workers

```
orca orchestration worker-start --worktree path:<wt> --agent omp --task-title "tester: <slug>" --spec "<spec>" --json      # tester; omp takes --model only, never --effort
orca orchestration worker-start --worktree path:<wt> --agent codex --task-title "translator: <slug>" --spec "<spec>" --json  # translator
orca orchestration worker-start --worktree path:<wt> --agent opencode --task-title … --spec … --json                         # fallback for either when the primary cannot start
orca orchestration worker-start --worktree path:<wt> --agent claude --model claude-sonnet-5-5 --effort low \
  --task-title "<role>: <slug>" --spec "<spec>" --json
orca orchestration worker-start --terminal <handle> --worktree path:<wt> --task-title … --spec … --json   # reuse a live terminal in the same worktree (no --model/--effort)
orca orchestration worker-release --dispatch <dispatch_id> --json
orca terminal close --worktree path:<wt> --all --json
```

## Quirks seen in smoke runs

- `worker-start --worktree new-top-level` has no `--branch`: the branch gets the Run objective's name. Always open with `plan-wt.sh`.
- `worker-release` returns `retained` (`user_takeover`, `external_terminal`) when the user interacted with the tab; the terminal stays open. Close it with `terminal close --worktree … --all` when the plan closes.
- `orca worktree rm` answers `removing` and deletes in the background (large `.build-cli`); the branch can be deleted only once the directory is gone.
- A worker sent `worker_done` before its commit existed, then a correction message. Verify the sha with `git -C <wt> log -1` on every done.
- Workers start in seconds; a cold first build in a new worktree takes ~3 min, later builds 20–40 s.
- Two concurrent `xcodebuild test` runs on the one booted simulator: one finishes, the other's test host is killed. Build + test concurrently: both fine.
