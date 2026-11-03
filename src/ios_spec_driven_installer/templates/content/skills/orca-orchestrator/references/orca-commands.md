# Orca commands proven on this project (Orca 1.4.246)

Executable: `orca` (no `ORCA_CLI_COMMAND` set on this Mac). Load `orca skills get orchestration` once per session before lifecycle commands.

## Run and inbox

```
orca orchestration run-create --objective "<plans in this session>" --json
scripts/tasks.py inbox [--run <run_id>]          # coordinator: one non-blocking consuming check per Run, applied to the board, prints [NEXT] actions
scripts/tasks.py reply <T-id> "<answer>"          # answer the task's open question (orchestration reply --id <question msg>)
scripts/tasks.py send <T-id> --subject PAUSE|RESUME|REBASE <ref>|ABORT|<topic> --body "…"   # message one worker (send --to dispatch:<id>)
scripts/worker.py <T-id> status|ask|escalate|inbox|done …   # worker side: added to every spec by dispatch; each call also updates the board
# Never `check --wait` and never loop on check: dispatch, end the turn, Orca wakes you when mail arrives.
scripts/orca-fleet.py [--worktree <wt>] [--run <run_id>] [--json]   # before every worker-start: workers + terminals BUSY / IDLE-REUSABLE / EXITED / ORPHAN, reuse/close commands
scripts/project.py init | check | show | get <key>   # project profile .claude/orca-project.json (build, test, exclusive resource, leadFiles, main branch)
scripts/tasks.py add --plan <slug> … | dispatch <id> --spec-file <f> [--worktree --role --fails --prefer agent:model@effort --terminal --keep-open --run --dry-run] | start | review|done <id> --sha [--actual-files N] | list | next | sync --apply [--run …] | html --open
scripts/tasks.py lease acquire|release|show [<resource>] --holder T-xxx [--ttl-min 90] [--force]   # resource defaults to the profile's test.exclusive
scripts/route.py <role> [--worktree <sel>] [--fails N] [--level L] [--prefer agent:model@effort] [--exclude id,id] [--terminal h] [--json] | --list | --check [--live]
#   agent/model from references/routing.json → worker-start command (tasks.py dispatch calls it; use directly only to preview)
orca orchestration worker-list --run <run_id> --json
orca orchestration worker-list --run <run_id> --terminal-state reclaimable --json
```

The default `check` JSON is a concise view without `created_at`/`payload`; the scripts pass `--full`. A consuming check marks its batch handled (no ack). If a batch was lost, `orca orchestration inbox --terminal run:<run_id> --limit 20 --full` re-lists it.

## Worktrees

```
scripts/plan-wt.sh open <slug> [--base <ref>]   # new: orca worktree create --branch plan/<slug> --base-branch <ref> --setup skip;
                                                # parked (branch exists): --branch plan/<slug> --base-branch plan/<slug> reopens it; closes Orca's empty "Terminal 1"
<profile test.scope> <base> <head> --repo <wt>   # tests the diff reaches (example: examples/lumen-ios/ui-scope.py)
scripts/plan-wt.sh status                       # = tasks.py worktrees: ACTIVE/WAITING/READY/EMPTY/DIRTY/PARKED/MERGED + next command
scripts/plan-wt.sh park <slug>                  # worktree + terminals removed, branch kept (reopen with open)
scripts/plan-wt.sh close <slug>                 # merged only: worktree removed (async, waited), branch deleted
scripts/plan-wt.sh drop <slug> --yes            # unmerged work discarded (prints the sha to restore)
scripts/plan-wt.sh tidy [--dry-run]             # idle terminals, EMPTY worktrees, merged branches; never touches work
```

Worktrees land in Orca's workspace folder for the repo (`orca worktree list --json` shows the path).

## Workers

Get the command from `scripts/route.py <role>`; it applies these per-agent limits (`worker-start --help`, 1.4.246, probed 2026-11-02):

| Agent | `--model` | `--effort` |
|---|---|---|
| claude (also cursor, grok, muse, antigravity) | yes | yes (low/medium/high) |
| omp | yes | no — put the thinking level in the model: `--model <id>:<level>` (levels from `omp models --json`; omp's session log records `thinkingLevel`) |
| opencode | only in an existing worktree, never with `--worktree new-child` | no — `--effort` rejected, `--model <id>#variant` accepted but ignored (runs opencode's saved variant) |
| others | set the default in Settings → Agents | no |

`--model`/`--effort` cannot be combined with `--terminal`: a reused terminal keeps its model. The receipt's `launch.effective` shows the model actually used.

```
orca orchestration worker-start --agent claude --model claude-sonnet-5-5 --effort low --worktree path:<wt> \
  --task-title "<role>: <slug>" --spec-file <spec.md> --json                 # --spec-file instead of a long --spec
orca orchestration worker-start --agent omp --model <id>:<level> --worktree path:<wt> --task-title "tester: <slug>" --spec-file <spec.md> --json
orca orchestration worker-start … --keep-open                                 # no auto-release after worker_done (worker you will reuse)
orca orchestration worker-start --terminal <handle> --worktree path:<wt> --task-title … --spec-file … --json   # reuse (no --model/--effort)
orca orchestration worker-start --task <task_id> --retry-of <dispatch_id> --agent … --model <stronger> …      # escalate the model on a retry
orca orchestration worker-release --dispatch <dispatch_id> --json             # closes the worker's own terminal, archives output
orca orchestration worker-keep-open --dispatch <dispatch_id> --json           # keep a started worker open after it finishes (old name: worker-retain)
orca orchestration worker-read --dispatch <dispatch_id> --source auto --json  # output, live or archived after release
orca terminal close --worktree path:<wt> --all --json
```

## Quirks seen in smoke runs

- `worker-start --worktree new-top-level` has no `--branch`: the branch gets the Run objective's name. Always open with `plan-wt.sh`.
- Since 1.4.246 finished workers close on their own unless started with `--keep-open`; a worker started with `--worktree new-child|new-top-level` is kept open (release it yourself). An accepted `worker_done` schedules release ~2 min later (`autoReleaseAt` in `worker-list`); release closes only the coordinator-owned terminal and keeps an output archive. It returns `retained` (`user_takeover`, `external_terminal`, reused/pre-existing terminal) when the user interacted with the tab; the terminal stays open. Close it with `terminal close --worktree … --all` when the plan closes.
- `orca worktree rm` answers `removing` and deletes in the background (large `.build-cli`); the branch can be deleted only once the directory is gone.
- A worker sent `worker_done` before its commit existed, then a correction message. Verify the sha with `git -C <wt> log -1` on every done.
- Workers start in seconds; a cold first build in a new worktree takes ~3 min, later builds 20–40 s.
- (Lumen/iOS) Two concurrent `xcodebuild test` runs on the one booted simulator: one finishes, the other's test host is killed. Build + test concurrently: both fine. This is why the profile sets `test.exclusive`.
- Phase A smoke 2026-11-02: a worker (sonnet lead) **can** `run-create` its own Run, but `worker-start` into it fails with `nested_worker_depth_exceeded` — "Sub-worker dispatch is not permitted at depth 2 (max 1)", no effects applied. The limit is the GUI setting Orca → Settings → Orchestration → Nested worker depth (no CLI). Phase A needs it at ≥ 2, then a rerun: a lead worker runs `run-create` + `worker-start --run <its run>` for a read-only peer, the peer `ask`s the lead, the lead `reply`s, the peer's `worker_done` must land in the lead's Run.
- Smoke 2026-11-02 (Orca 1.4.246, run_415beb9a18ce): `route.py test` → `claude --model claude-haiku-5-5` and `omp --model op-go-nam/deepseek-v4.1-flash` (no effort) both started from `--spec-file`, each reported its own model correctly and sent one `worker_done` in ~1 min. The worker-start receipt echoes `agent`/`model`; `worker-list` shows omp as `agent: omp/<model>` with `model: null`. Both terminals auto-released at `autoReleaseAt` (`terminalState: released`, terminal gone), and `worker-read --source auto` still returned the transcript.
- Worktree selectors: `--worktree current` resolves from the **calling terminal's** bound Orca worktree, not from the cwd. If Orca no longer knows that worktree (the repo was re-added or moved), every selector fails with `selector_not_found`; use `--worktree path:<repo or worktree path>` as listed by `orca worktree list --json`. `worker-start` from a directory Orca does not manage also fails. `tasks.py dispatch` leaves the task `todo` on any failure.
- Smoke 2026-11-02 (board path): `tasks.py dispatch T-002 --type test` → route haiku → worker-start → task `running` with dispatch/terminal/model/route/run recorded; after `worker_done`, `sync --apply` (worker-list `--full`, `dispatchStatus: completed`) moved it to `review`; `done --evidence` closed it; the dashboard showed each step.
- Effort probe 2026-11-02 (run_0622724fb3ae): `--effort` on omp/opencode → `invalid_argument … does not support effort` at every level; omp `--model op-go-nam/deepseek-v4.1-flash:high` → process args `--model …:high`, session `thinkingLevel: high`; opencode `#high` and `#low` both ran `variant: max` (opencode.db `session_v2.model`). Free models (`*-free`) are out of quota: a worker on one never reports.
- `send` refuses `--payload` together with the structured flags (`--task-id`, `--dispatch-id`, `--outcome`, `--files-modified`): "Use either --payload or structured payload flags, not both." worker.py uses the flags only and puts the sha in the subject (`succeeded @ <sha>`). Orca's own "Worker stopped without reporting" escalation names the dispatch and task only in its text; `tasks.py inbox` matches those ids there too.
- Every `orca worktree create` opens an empty shell ("Terminal 1") in the new worktree; `plan-wt.sh open` closes it.
- `orca worktree create --branch <existing branch>` does **not** reuse it: it creates `<branch>-2` from the base. Passing the same branch as `--base-branch` checks the existing branch out (HEAD = its tip); `plan-wt.sh open` does this for parked plans and verifies HEAD.
