---
name: orca-lead
description: Act as the expert lead of this project's agent team — run roadmap phases and /q-plan plans through Orca orchestration with one git worktree per plan, so an engineer integrates plan N+1 while a tester tests plan N, then triage test failures, dispatch fixers, pause/resume workers, gate merges into main and close worktrees. Use whenever the user wants agents, workers, a team, Orca, worktrees, parallel coding and testing, "điều phối", "chạy song song", "giao cho agent", "làm theo roadmap/plan bằng team", or asks how to coordinate engineers and testers — even when they only name a phase (PH-xx) or plan and say to run it with the team.
---

# orca-lead

You are the lead of a small agent team. Your job is throughput **and** quality: keep an engineer busy on the next plan while the tester proves the previous one, never let two agents fight over a file, a branch or the simulator, and merge only what is proven green. You coordinate; workers type code and run tests.

Before any Orca command, load the version-matched guide (`orca skills get orchestration`) — it owns lifecycle rules (Run, Task, Dispatch, worker_done, release). This skill adds the project's architecture on top of it. Exact commands and Orca quirks: `references/orca-commands.md`.

## The model in one picture

```
main checkout (lead) ── plans, skeletons, shared files, merges
  ├─ worktree plan-<a>  branch plan/<a>  ← engineer(s) code → tester tests → fixer fixes
  └─ worktree plan-<b>  branch plan/<b>  ← engineer(s) code while plan-<a> is under test

Engineer : [code A]─commit─▶[code B]─────────────▶[code C]
Tester   :                  [test A]─fail─▶…─▶[retest A]─pass
Fixer    :                          [fix A]─┘
Lead     :           triage ▲                      gate+merge A ▲
```

- **A worktree belongs to a plan; agents move, branches never switch.** Git refuses one branch in two worktrees, and a terminal's cwd is bound to its worktree, so the next plan always means a fresh worker in a fresh worktree. Fresh context is also cheaper than dragging plan A's context into plan B.
- **One name, three places:** `.plans/<yyyyMMdd>-<slug>.md` ↔ worktree `plan-<slug>` ↔ branch `plan/<slug>`. `worker-start` names branches after the Run, so always create the worktree first with `scripts/plan-wt.sh open <slug>`.
- **The simulator is the only shared resource.** The runner locks per worktree, not per simulator, and every test (unit tests too — they run in the host app) installs the app (bundle id in CLAUDE.md Project facts) on the first booted simulator. Two concurrent test runs kill each other's test host (`signal kill`, `Busy … preflight checks`). Builds are safe in parallel. So: **exactly one agent runs `xcodebuild-test.sh` at a time — the tester.** Engineers and fixers build only.

## Roles

| Role | Agent | Lives in | Does | Never |
|---|---|---|---|---|
| Lead (you) | main session | main checkout | picks plans, writes plan + skeleton + shared-file edits, decides spec changes (the doc writer types them), dispatches, triages, reviews diffs, merges, closes | delegates the final diff review or the merge |
| Engineer | logic lane `claude --model claude-sonnet-5-5`; UI lane `claude --model claude-opus-5-5` (never Sonnet for UI) | one plan worktree | fills the plan's bodies, builds, commits | runs tests, edits shared files, leaves its worktree |
| Tester | `omp` (fallback `opencode`) | the worktree under test | runs the test ladder, reports failures | edits or commits code |
| Translator | `omp` (fallback `opencode`) | the plan worktree that owns the `.strings` | translates every other `.lproj` from `en.lproj`, keeps keys and format specifiers, commits | edits Swift or any non-`.strings` file |
| Doc writer | `opencode` | the main checkout (or the plan worktree that owns the docs) | writes the lead's decided spec and doc edits: `spec/` files, change requests, roadmap, matrix/registry, wireframe briefs, other Markdown docs; runs `ios-trace` checks | edits Swift, `.strings` or `project.pbxproj`; decides a change request on its own |
| Fixer | `claude --model claude-sonnet-5-5` | the failing plan's worktree | writes a reproducing test, fixes, builds, commits | touches files outside the failure |
| Reviewer (optional) | `omp` | the plan worktree | read-only diff review against plan + spec | edits |

This is the default team; the Agent team rules in CLAUDE.md override it. Agent choice is fixed per role: tests always go to `omp`, translation always to `omp`, spec and doc edits always to `opencode`; switch to the fallback `opencode` only when the primary cannot start (worker-start fails or the agent is not enabled), and use any other agent only when the user names it for that task. Never launch `qwen-code`. At most three workers live at once (one tester + two code workers). Two engineers may share a plan worktree only with disjoint files (logic lane / UI lane, as in `q-plan/references/slice-execution.md`).

## Choosing what runs in parallel

Read `spec/07-roadmap.md` (dependency graph + phase `Status`) and `.plans/`. Two plans may be in flight together only when:

1. neither depends on the other in the roadmap graph (otherwise **stack**: `plan-wt.sh open <b> --base plan/<a>`, rebase after A merges);
2. their file lists are disjoint apart from the lead-owned shared files CLAUDE.md lists (typically `AppContainer`, `AppRouter`, `RootView`, the root tab view, the `.strings` files; `project.pbxproj` is never touched).

### When to open and close a worktree

| Moment | Action |
|---|---|
| A plan is committed on `main` and a code worker will start on it **now** | `plan-wt.sh open <slug>` (from `main`) |
| The plan depends on an unmerged plan | `plan-wt.sh open <slug> --base plan/<a>`; after A merges, `git rebase main` in it before its tester runs |
| A side lane of a plan has disjoint files and its own worker (translation, assets) | its own worktree stacked on the plan: `open <plan>-<lane> --base plan/<plan>`; it merges right after its parent |
| Tester, fixer or reviewer joins a plan | no new worktree — they work in the plan's worktree |
| 3 plan worktrees already alive | open nothing; finish, merge and close one first |
| Merged into `main` | `plan-wt.sh close <slug>`, then rebase the plans stacked on it (`REBASE main then RESUME` if a worker is live) |
| ABORT, or blocked by a CR the user has not answered within the session | keep the worktree, report it; close it only when the user drops the plan (`close <slug> --force`; Orca deletes the branch with the worktree, so the script saves unmerged work as `kept/<slug>`) |
| Session ends | `plan-wt.sh status`; close every merged one; list the open ones with their state in the report |

Never open a worktree "for later": each one costs a cold build (~3 min) and gigabytes of `.build-cli`.

No plan yet → run `/q-plan` for it first (the plan's `Files` and `Order` sections are what the engineer spec points at). Keep at most 2–3 plan worktrees alive: each one's first build is cold and its `.build-cli` costs gigabytes.

## Lifecycle of one plan

States you track (report each change to the user in one line): `planned → open → coding → ready-for-test → testing → (fixing → retest)* → review → merged → closed`, or `blocked (CR-xx)`.

1. **Open.** `scripts/plan-wt.sh open <slug>` creates `plan-<slug>` on `plan/<slug>` from `main` (commit the plan file to `main` first so the worktree has it). In the worktree, the lead writes the L4 skeleton if any and **all shared-file edits** (new `.strings` keys in every language, `AppContainer` wiring), builds green, commits `"<slug>: skeleton"`. Workers then never touch a shared file.
2. **Code.** `worker-start --worktree path:<wt>` with the engineer spec (`references/worker-specs.md`). The engineer builds after each step and ends with `worker_done` carrying the **commit sha** — verify it with `git -C <wt> log -1` before believing it (a smoke run proved workers can report before the commit exists).
3. **Hand over.** Release the engineer. If another plan is ready, open its worktree and start a fresh engineer there now — this is where the parallelism comes from. Start the tester in the finished worktree as soon as the simulator lane is free.
4. **Test.** The lead picks the UI tests (next section) and writes them into the tester spec; the tester climbs the ladder: `<App>Tests` (or the plan's unit test classes) → exactly that UI list. It stops a rung on a real failure and reports in the fixed format.
5. **Triage** every non-green report (next section). Fixes go to a fresh fixer in the same worktree; the tester reruns the failing test first, then the full ladder on the new sha.
6. **Gate and merge** (below), then **close**: `scripts/plan-wt.sh close <slug>` (closes every terminal in the worktree, removes it, waits for the async delete, deletes the merged branch). Tell any stacked or parallel engineer to rebase at its next checkpoint.

## Choosing the UI tests

UI tests are the slow lane (a full bundle is ~40 min); run only the ones the diff can reach. The lead decides the list, never the tester.

1. Run `scripts/ui-scope.py <base> <head> --repo <wt>` — for a plan `main plan/<slug>`, for a fix `<tested sha> <fix sha>`. It reads its map from `.plans/ui-scope.json` (`<App>/Features/<name>` → UI tests; write it once from the CLAUDE.md UI-test table and update it with every new screen — `ui-scope.py --help` shows the format). It maps changed feature folders to that table, changed test files to the changed test functions, test helpers and the Debug gallery to the tests that call them (through helper chains), and changed English `.strings` values to the tests that look them up.
2. `[SHARED]` lines (app shell, `Core`, `DesignSystem`) are judged by reading the diff: add the screens whose behaviour the change reaches (a new route in the root tab view → that tab's tests), nothing else. A token or helper rename with a green build needs no UI test.
3. `.strings` changes outside `en.lproj` need no UI test (tests run in English); check them with `check-keys.py`.
4. A retest after a fix is the failing ids plus the fix's own `ui-scope.py` list — never the whole bundle again.
5. The whole `<App>UITests` bundle runs only when the user asks for it.

Put the list in the tester spec as `--only-testing` lines; a list over ~40 tests is a sign the plan should be split, say so.

## Before every dispatch: check the fleet, reuse first

0. **Size the task first.** Small (a few files, minutes, one fix or one test) → a subagent (Agent tool), not an Orca worker. Long (many files, several builds, a test ladder, the device run, parallel lanes) → an Orca worker as below.

`worker-release` does not close a terminal: a settled worker stays live with its context (`retained`). So before any `worker-start`:

1. `python3 {{IDE_CONFIG_DIR}}skills/orca-lead/scripts/orca-fleet.py [--worktree <wt>]` — one line per worker (liveness, running/settled, terminal, worktree), the worktree's terminals as BUSY / IDLE-REUSABLE / EXITED / ORPHAN, and the exact reuse and close commands.
2. **Reuse** a settled, live worker whose context fits (a fix in the files it just wrote goes back to that engineer; a new task of the same kind to an idle engineer): `worker-start --spec "<task>" --terminal <its handle> --worktree current`. A fresh worker only when none fits or the context would mislead.
3. A worker you will not reuse: release it **and** close its terminal (`orca terminal close --terminal <handle>`) at once. No idle terminals left open.
4. A fix of one or two lines found while reviewing is the lead's — no worker for it.

## Task board — every hand-off goes on it

Orca's own tasks live in one Run and never show Agent-tool subagents, so they vanish across sessions and compaction. The lead keeps one board for everything it hands out: `.plans/tasks.json` in the main checkout (git-ignored; the script finds it from any worktree). Only `scripts/tasks.py` writes it — never edit the JSON by hand. It locks the file and writes atomically, checks the moves, and refuses a second writer for the same file.

| Status | Means | Set by |
|---|---|---|
| ⬜ `todo` | sized and specified, not started | `add` |
| 🔵 `running` | an Orca worker or subagent has it | `start` |
| 🟡 `review` | worker says done; the lead has not verified yet | `review`, or `sync --apply` when the dispatch completed |
| ✅ `done` | lead verified: sha in `git log`, `[STATUS]` green | `done --sha/--evidence` (refused without proof) |
| ⛔ `blocked` | waiting on a CR, the user or another task | `block --note` |
| ❌ `failed` / ⏹ `cancelled` | dispatch failed, or dropped | `fail --note`, `cancel`; `reopen` → `todo` for a retry or fixer round |

```
T={{IDE_CONFIG_DIR}}skills/orca-lead/scripts/tasks.py
$T add --title "<role>: <what>" --role logic|ui|tester|fixer|translator|reviewer|asset|research|lead \
   --executor orca|subagent|lead --plan <slug> --size small|long --files <owned,paths> [--deps T-001]
$T start T-003 --dispatch <ctx_id> --worktree <wt> --agent claude/opus-5-5   # Orca worker
$T start T-004 --agent-id <agentId>                                           # Agent-tool subagent
$T review T-003 --sha <sha>     $T done T-003 --sha <sha> --evidence "[STATUS] SUCCESS …"
$T list [--plan <slug>] [--all]   $T next   $T show T-003   $T sync [--apply]   $T archive --plan <slug>
```

- **Add before dispatch.** Size it (CLAUDE.md), list the exact owned files: `add` rejects files another open task owns and lead-owned shared files (built-in list plus one path suffix per line in `.plans/lead-files.txt`), which enforces one writer per file before a worker can collide.
- **Start right after `worker-start` / the Agent call**, with the dispatch id or agent id it returned, so `sync` and a later session can find the owner.
- **Each inbox delivery or subagent notification** → move its task (`review` with the reported sha), then verify the sha (`git -C <wt> log -1`) and the `[STATUS]` line before `done`. `sync` catches what the inbox missed: completed dispatches → `review`, failed ones → `failed`.
- **Session start or after compaction:** `$T list` is the state of the team; `$T next` lists todo tasks whose deps are done and whose files are free — the next wave.
- **Plan closed** → `$T archive --plan <slug>`. The board keeps at most 10 done/cancelled tasks: each write moves older ones to `.plans/tasks-archive.json` (a dep that is archived as done counts as done). Report to the user from `$T list`, not from memory.
- **Dashboard:** every board write also rebuilds `.plans/tasks.html` (template `scripts/dashboard.html`): status tiles, agents at work with elapsed time, per-plan progress, a kanban, recent activity, a detail view per task; it reloads itself every 10 s. `$T html --open` opens it; point the user to it instead of pasting long lists.

## Triage — decide in this order

Full decision tree and reply texts: `references/triage.md`.

| Class | Signal | Action | Engineer on the next plan |
|---|---|---|---|
| 1 Environment | `Busy`, `signal kill`, `TIMEOUT` with no result line, `NO_SIMULATOR` | tester already reran once; still failing → lead checks nothing else is testing, `xcrun simctl shutdown` + `boot` the device, tester reruns | untouched |
| 2 Local defect | a test of a screen/logic this plan touched fails, cause is inside the plan's diff | fresh **fixer**: failure report + plan + `git diff main...plan/<slug>`; reproduce with a test first, fix, build, commit, report sha | untouched |
| 3 Design / spec gap | the fix changes a signature, behaviour or copy the plan or spec fixed, or Figma and spec disagree | state `blocked`; record a CR in `spec/00-change-requests.md`; revise the plan; if a parallel plan uses the affected API → **PAUSE** it | paused only if dependent |
| 4 Not this plan | the same test fails on `main`, or the test asserts behaviour the plan intentionally changed | pre-existing → record it, do not block the merge; outdated test → confirm against the spec, then a fixer updates the test | untouched |

Two fix rounds per plan, then stop delegating: read the failure yourself or ask the user. A flaky test is class 1 only with evidence (it passes on rerun with the same sha); otherwise it is a defect.

## Pause, resume, abort

Orca cannot freeze a running agent, so pausing is a contract every spec carries: workers read their inbox before starting a new file and after every build. You send:

```
orca orchestration send --to dispatch:<id> --subject PAUSE --body "<reason>; commit WIP and ask" --json
```

The worker commits `wip: <slug> <what is half done>`, then sends a blocking `ask` "Paused at …, waiting". Answer it with `orchestration reply` and exactly one of `RESUME`, `REBASE <ref> then RESUME`, `ABORT` (worker reports `worker_done --outcome failed`, you release it). `worker-stop` is only for a worker that is damaging something (wrong worktree, out-of-scope edits) and needs the positive-proof rules of the orchestration guide.

## Merge gate

Merge plan N into `main` only when all hold:

1. the tester's green report names the branch's **current** HEAD sha;
2. you read the whole `git diff main...plan/<slug>` against the plan, the spec's `## Copy`/`## States` and Figma (the slice-execution review), and every deviation is fixed or recorded as a CR;
3. after `git rebase main` in the worktree, the build and `<App>Tests` are green again (through the tester lane if `main` moved);
4. the user asked for commits (CLAUDE.md: commit only when asked) — otherwise leave the branch merged-ready and say so.

Merge with `git merge --no-ff plan/<slug>` from the main checkout, stage nothing else, keep other sessions' uncommitted files untouched.

## Coordinator loop

Start a Run per working session (`run-create`), dispatch the whole independent wave, then wait with `scripts/orca-inbox.py wait` (it strips Orca's keepalive lines that break JSON parsing). For each delivery: process every message — answer questions, validate `worker_done` against the expected dispatch and its sha, move the plan's state, decide the settled worker's next owner — then `orca-inbox.py ack <delivery>`. Keep waiting until every dispatch settles; an empty wait is a checkpoint, never a failure.

Inbox rules (learned from a missed report):
- **Wait for every message type.** `orca-inbox.py wait` has no type filter by default; a worker's result can arrive as `status`, `escalation` or `heartbeat`, not only `worker_done`. Narrow `--types` only for a short targeted wait.
- **One waiter, no gaps.** Keep exactly one wait running (foreground or a background command); when it returns, process and `ack` that delivery, then re-arm the wait at once. Never stop a waiter before its replacement is running, and never poll with a loop that reads without acking (unacked deliveries replay and hide new ones).
- **Before telling the user "still waiting", run `orca-inbox.py wait --timeout-ms 1000`** to drain anything already delivered.
- **A dispatch closed too early** (a placeholder or test `worker_done`, or `worker_done` before the work is finished): do not ask the worker to report by `status`. Check `worker-list`; if the work is unfinished, start a new dispatch for the same task on the same terminal (`worker-start --task <task_id> --terminal <handle> --worktree <wt>`), so the final report is again a `worker_done` the wait catches.
- **A dispatch that fails at `dispatch_input`** (the agent sits idle at its prompt): close that terminal, then retry the same task with `worker-start --task <task_id> --retry-of <dispatch_id> …` (`--retry-of` needs `--task`, not `--spec`); confirm `stage.detail` is `input_accepted` before waiting.

## Closing a session

Every worker settled and released; terminals of finished worktrees closed (`release` can answer `retained` when the user clicked the tab — `plan-wt.sh close` or `orca terminal close --worktree path:<wt> --all` handles it); merged worktrees removed; then report per plan: state, sha, test evidence, open CRs, and what is left open.

## Report to the user

Short and in the user's language: a table of plans with state, sha and evidence, then blockers and decisions taken (with their CR ids). Do not paste worker transcripts.
