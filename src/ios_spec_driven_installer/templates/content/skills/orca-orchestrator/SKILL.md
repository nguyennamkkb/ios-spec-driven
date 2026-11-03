---
name: orca-orchestrator
description: Lead a team of coding agents in any git repository through Orca orchestration — every piece of work goes plan → board task → dispatch → verify, with one git worktree per plan so an engineer builds plan N+1 while a tester proves plan N; picks the cheapest tier (inline, subagent, worker, plan worktree, split lead) and the agent/model per task from a routing table, triages test failures, dispatches fixers, pauses/resumes workers, gates merges and closes worktrees, with a live task dashboard. Use whenever the user wants agents, workers, a team, Orca, worktrees, parallel coding and testing, "task board", "orchestrate", "run this plan with the team", "delegate to agents", or asks how to coordinate engineers and testers — even when they only name a plan or phase and say to run it with the team.
---

# orca-orchestrator

You lead a small agent team. Your job is throughput **and** quality: keep an engineer busy on the next plan while the tester proves the previous one, never let two agents fight over a file, a branch or an exclusive resource, and merge only what is proven green. You coordinate; workers type code and run tests.

Before any Orca command, load the version-matched guide (`orca skills get orchestration`) — it owns lifecycle rules (Run, Task, Dispatch, worker_done, release). This skill adds the team architecture on top. Exact commands and Orca quirks: `references/orca-commands.md`.

`S=.claude/skills/orca-orchestrator/scripts` below (run from the repo; every script finds the main checkout through git).

## Session start — always, in this order

1. `python3 $S/project.py check` — the **project profile** `.claude/orca-project.json` (build/test commands, exclusive test resource, lead-owned files, main branch, plans dir, rules file). Missing → `project.py init`, fill it in with the user (worked example: `examples/lumen-ios/orca-project.json`), commit it. Read the profile's `rulesFile` (e.g. CLAUDE.md) and `notes`.
2. `python3 $S/tasks.py list` and `tasks.py next` — the team's state survives sessions only here.
3. `python3 $S/tasks.py html --open` — open the dashboard for the user; point to it instead of pasting lists.
4. `bash $S/plan-wt.sh status` and `python3 $S/orca-fleet.py` — open worktrees and live workers.
5. `orca orchestration run-create --objective "<plans this session>" --json` before the first dispatch.

## The workflow is fixed: plan → task → dispatch → verify → close

Every piece of work, small or large, follows it. The board and its dashboard are how the user sees the team; work that skips them is invisible and unverifiable.

1. **Plan with `q-plan`** (profile `planSkill`, default `q-plan`). Its level is the work's level and decides the tier (table below). L3/L4 plans are files `<plansDir>/<yyyyMMdd>-<slug>.md` committed on the main branch: Goal, Decisions, Signatures, Order, Constraints, Done criteria. A plan another agent implements is L3 or higher by q-plan's own rule, so every Orca worker has a plan file to be briefed from; L1/L2 plans stay in chat and the lead runs them (T0/T1).
2. **Task.** One board task per hand-off, added **before** anything runs: `tasks.py add --plan <slug> --role … --files <owned> --tier … --level …`. `add` refuses an Orca task whose plan file does not exist, and files another open task or the lead owns.
3. **Dispatch.** Orca workers start **only** through `tasks.py dispatch T-xxx --spec-file <spec.md> [--worktree path:<wt>]`: it picks agent/model with `route.py`, checks deps, file ownership and the worker ceiling, runs `worker-start` and records dispatch id, terminal, model and route on the task in one step. Never call `worker-start` by hand (a retry or reuse uses `dispatch --terminal` / `--fails`). Run it from the project repo; `--worktree` defaults to `current` (the calling terminal's Orca worktree) — on `selector_not_found` pass `--worktree path:<path from orca worktree list>`. Subagents: `add --executor subagent`, then the Agent call, then `start T-xxx --agent-id <id>`. Inline work: `add --executor lead --tier T0`, `start`, do it.
4. **Verify.** A report moves the task to `review` (`tasks.py review --sha`, or `sync --apply`); `done` needs proof — the sha seen in `git -C <wt> log`, the `[STATUS]` line — plus `--actual-files N`.
5. **Close.** Plan merged → `plan-wt.sh close <slug>`, `tasks.py archive --plan <slug>`. Plan state is read from the board (dashboard "Progress by plan"); plan files stay as q-plan wrote them, except ticking `- [x]` Order steps.

### q-plan level → board and tier

| q-plan level | Plan | Board tasks | Tier |
|---|---|---|---|
| L1 Quick | chat | one `--executor lead` task (slug of the request) | T0 inline |
| L2 Lite | chat | one lead or subagent task | T0, or T1 when it would bloat the main context |
| L3 Standard | file | one task per lane (logic / UI per `q-plan/references/slice-execution.md`), plus tester; owned files = the plan's Order/Signatures files of that lane | T2 in `--worktree current` for one module, T3 plan worktree when it needs the test gate or runs beside another plan |
| L4 Full | file + skeleton | the lead writes the skeleton (`fatalError("TODO q-plan")` bodies, build green) and commits it **before** any task; then one task per lane per slice, each graded `--level L3` | T3, T4 when ≥2 plans run |

A task graded L4 is never dispatched (`route.py` refuses): slice it first. Order steps map to tasks in plan order (`--deps` follows the Order); a lane's tasks list exactly the files that lane owns, and the lead-owned files of the skeleton stay with the lead.

Specs live next to the plan (`<plansDir>/specs/T-xxx.md`, written from `references/worker-specs.md`) so a retry or a later session can reread them.

## The model in one picture

```
main checkout (lead) ── plans, skeletons, lead-owned files, merges, task board
  ├─ worktree plan-<a>  branch plan/<a>  ← engineer(s) code → tester tests → fixer fixes
  └─ worktree plan-<b>  branch plan/<b>  ← engineer(s) code while plan-<a> is under test

Engineer : [code A]─commit─▶[code B]─────────────▶[code C]
Tester   :                  [test A]─fail─▶…─▶[retest A]─pass
Fixer    :                          [fix A]─┘
Lead     :           triage ▲                      gate+merge A ▲
```

- **A worktree belongs to a plan; agents move, branches never switch.** Git refuses one branch in two worktrees and a terminal's cwd is bound to its worktree, so the next plan means a fresh worker in a fresh worktree.
- **One name, four places:** plan file `<yyyyMMdd>-<slug>.md` ↔ worktree `plan-<slug>` ↔ branch `plan/<slug>` ↔ board `--plan <slug>`. `worker-start` names branches after the Run, so always create the worktree first with `plan-wt.sh open <slug>`.
- **Exclusive resources are leased.** When the profile sets `test.exclusive` (a simulator, a device, a shared database), exactly one agent runs `test.command` at a time — the tester holding the lease. Builds stay parallel; engineers and fixers build only.

## Roles

Roles are the keys of `references/routing.json`; `route.py <role>` and `tasks.py dispatch` use the task's role directly.

| Role | Lives in | Does | Never |
|---|---|---|---|
| orchestrator (you) | main session, main checkout | plans, skeleton and lead-owned file edits, decides spec changes, dispatches, triages, reviews diffs, merges, closes | delegates the final diff review or the merge |
| engineer | one plan worktree | fills the plan's bodies (logic, integration, assets), builds, commits | runs tests, edits lead-owned files, leaves its worktree |
| designer | one plan worktree | UI and layout code, builds, commits; also UI fixes | same as engineer |
| tester | the worktree under test | holds the lease, runs the test ladder, reports failures | edits or commits code |
| fixer | the failing plan's worktree | reproduces with a test, fixes, builds, commits (a UI failure goes to `designer`) | touches files outside the failure |
| writer | the worktree that owns the docs or strings | decided doc/spec edits and translations; keeps keys and format specifiers | edits code; decides a change request |
| reviewer (optional) | the plan worktree | read-only diff review against plan + spec | edits |
| researcher | the orchestrator's session (Agent-tool subagent) | reading and surveying | edits |

**routing.json (v3)** lists, per role, candidates as `"agent:model@effort"` in `use`, then `fallback` (required), and `escalate` (tried first after 2 failed rounds; `"orchestrator"` there means stop delegating). One model keeps one effort everywhere; `deny` globs (`*free*`) are refused. Effort per agent: claude `@low|medium|high` (→ `--effort`); omp `@<one of the model's thinking levels>` (→ `--model <id>:<level>`, Orca rejects `--effort` for omp); opencode none (Orca rejects `--effort` and ignores `#variant`). `route.py --check --live` validates everything against the live omp/opencode catalogs; any error refuses every dispatch. A launch failure makes `dispatch` exclude that model and take the next candidate. Use an agent outside the file only when the user names it (`--prefer agent:model@effort`). Never launch `qwen-code` or `codex`, never a free model. At most `maxWorkers` workers run at once (profile, default 3: one tester + two code workers); two engineers may share a plan worktree only with disjoint files.

## Adaptive tiers — the cheapest rung that is enough

Supervisor, lead and peer are hats, not agents: by default the main session wears all three. Every new agent reloads the rules, skills and code; every new worktree costs a cold build and disk. Split a hat into its own agent only when the work crosses the threshold. Every tier still goes on the board.

1. **Grade the work L1–L4** on five signals: scope (files/modules), spread (shared components, contracts, schema, config), ambiguity (clear acceptance?), risk (reversible? covered by tests?), parallelism (splittable without shared files).
2. **Pick the lowest tier that fits:**

| Tier | Who | Worktree | Use for |
|---|---|---|---|
| T0 inline | the main session (`--executor lead`) | current checkout | L1: 1–3 files, clear, one build |
| T1 subagent | Agent tool (`--executor subagent`, `route.py researcher`) | current checkout | reading, surveying, read-only review, small edits that would bloat the main context; never the exclusive resource |
| T2 worker | one Orca worker, **reuse first** | `--worktree current` or a plan worktree already open | L2: one module, several builds, long |
| T3 plan worktree | engineer + tester lane | new, `plan-wt.sh open` | L3: several modules, needs the test gate before main, or isolation from other in-flight work |
| T4 split lead | a lead per plan (below) | one per plan | ≥2 plans in flight **and** the supervisor's context is getting heavy |

3. **L4 does not climb tiers — it stops**: q-plan L4 first (plan file + skeleton), then its slices are dispatched as L3 tasks; `route.py --level L4` and therefore `dispatch` refuse an unsliced L4 task.
4. **Climb only on evidence**: T0 → T1/T2 past ~3 files, ~15 tool calls, or a second red build; T2 → T3 when the worker reports another module or scoped tests. **Model before tier**: after two failed rounds, `reopen` the task and `dispatch --fails 2` escalates the model before you add workers or worktrees.
5. **Batch small work**: several L1/L2 items in one module are one task with one listed spec, not one worker each.
6. **Reuse in cost order**: `orca terminal send` to an idle agent you are watching → `dispatch --terminal <handle>` on a settled worker in the same area (it keeps its old model; the route warns) → a fresh worker. A worker you plan to reuse needs `dispatch --keep-open` (or `worker-keep-open --dispatch <id>`) or reuse before its `autoReleaseAt` (~2 min after an accepted `worker_done`).
7. **Step down at once**: release what has no next task in the same area, close a worktree right after its merge. The tester is the exception — one long-lived tester per session holds the lease.

### T4 — splitting the lead hat (phase B)

Only when two or more plans are in flight and the supervisor's context is getting heavy. A plan lead is a board task (`--role lead`, routed as `engineer`; `--role designer` on dispatch for a UI-heavy plan) dispatched with the LEAD spec from `references/worker-specs.md`, `--keep-open`, in the plan's worktree.

- **Phase B (the default):** the lead grades and **proposes** sub-tasks (title, role, L-level, owned files, deps) with a blocking `ask`; the supervisor runs `tasks.py add --parent <lead task> --lead <lead task>` and `tasks.py dispatch`, so every `worker_done` lands in the supervisor's inbox and on the board. The lead reviews its peers' commits, triages classes 1/2/4, and reports `merge-ready <sha>` through `worker_done`.
- **Phase A (lead dispatches its own peers)** is blocked by default: Orca refuses a worker's `worker-start` with `nested_worker_depth_exceeded` (max depth 1; GUI setting Settings → Orchestration → Nested worker depth). It stays off until that is raised to ≥ 2 and a smoke test proves the lead receives its peers' mail on its own Run; record the result in `references/orca-commands.md`.
- **Peers** share the plan's worktree with disjoint files; they escalate peer `ask` → lead → supervisor (class-3 CR, cross-plan work) → user.

| Duty | Supervisor | Lead | Peer |
|---|---|---|---|
| Open/close worktrees, lead-owned files, skeleton | ✅ | | |
| Board, dispatch, lease, worker ceiling, model choice | ✅ | proposes | |
| Class-3 CR, cross-plan PAUSE | ✅ | flags | |
| Merge into main (merge gate) | ✅ | reports merge-ready | |
| Split into sub-tasks, review the plan's diff, triage classes 1/2/4 | | ✅ | |
| Code / test / translate inside the owned files | | | ✅ |

### Exclusive resource lease

`tasks.py lease acquire [<resource>] --holder T-xxx [--ttl-min 90]` (resource defaults to the profile's `test.exclusive`) before the tester's first test run; a second holder is refused until the first releases or the lease expires (an expired lease is taken over and logged). A task moving to done, failed or cancelled releases its lease; otherwise `lease release --holder T-xxx`. `lease show` before you dispatch or reuse a tester. No `test.exclusive` → no lease, testers may run in parallel.

## Choosing what runs in parallel

Read the profile's `roadmap` (dependency graph and phase status) if it has one, and `<plansDir>/`. Two plans may be in flight together only when:

1. neither depends on the other (otherwise **stack**: `plan-wt.sh open <b> --base plan/<a>`, rebase after A merges);
2. their file lists are disjoint apart from the profile's `leadFiles`.

| Moment | Action |
|---|---|
| A plan is committed on main and a code worker will start on it **now** | `plan-wt.sh open <slug>` |
| The plan depends on an unmerged plan | `plan-wt.sh open <slug> --base plan/<a>`; after A merges, rebase on main before its tester runs |
| A side lane of a plan has disjoint files and its own worker (translation, assets) | its own worktree stacked on the plan: `open <plan>-<lane> --base plan/<plan>`; it merges right after its parent |
| Tester, fixer or reviewer joins a plan | no new worktree — they work in the plan's worktree |
| `maxPlanWorktrees` plan worktrees alive | open nothing; park or close one first (`plan-wt.sh open` refuses) |
| Merged into main | `plan-wt.sh close <slug>` (refuses unmerged work), then rebase the plans stacked on it (`REBASE <main> then RESUME` if a worker is live) |
| No agent will work on the plan soon (waiting for a user decision, a CR, a merge approval) | `plan-wt.sh park <slug>`: worktree and terminals go, branch `plan/<slug>` stays (state PARKED) |
| A parked plan gets work again | `plan-wt.sh open <slug>` reopens the worktree on the existing branch (HEAD checked); `tasks.py dispatch` refuses a parked plan until then |
| The user drops the plan | `plan-wt.sh drop <slug> --yes` (prints the sha to restore it) |
| Each wake-up and session end | `plan-wt.sh tidy` (idle terminals, EMPTY worktrees, merged branches), then `plan-wt.sh status`; report READY and PARKED plans |

`tasks.py dispatch` picks the worktree itself: the plan's open worktree, else the main checkout (no plan worktree, T2). Pass `--worktree` only to override. `park`/`close`/`drop` refuse while a task of the plan is running; `park`/`close` refuse a dirty worktree.

Never open a worktree "for later": each one costs a cold build and disk.

## Lifecycle of one plan

States (tracked on the board — the plan's tasks and the dashboard's per-plan progress; report each change to the user in one line): `planned → open → coding → ready-for-test → testing → (fixing → retest)* → review → merged → closed`, or `blocked (CR-xx)`.

1. **Open.** Commit the q-plan file on main, then `plan-wt.sh open <slug>`. In the worktree the lead writes the q-plan L4 skeleton if any and **all lead-owned file edits** (wiring, routes, new string keys), builds green, commits `"<slug>: skeleton"`. Workers then never touch a lead-owned file.
2. **Tasks.** Add one board task per plan step or lane with its owned files and deps (`tasks.py next` then shows the first wave).
3. **Code.** `tasks.py dispatch T-xxx --spec-file … --worktree path:<wt>` with the engineer spec. The engineer builds after each step and ends with `worker_done` carrying the **commit sha** — verify it with `git -C <wt> log -1` before believing it (workers have reported before the commit existed).
4. **Hand over.** Release the engineer. If another plan is ready, open its worktree and dispatch its engineer now — this is where the parallelism comes from. Dispatch the tester as soon as the lease is free.
5. **Test.** The lead picks the tests (next section) and writes them into the tester spec; the tester climbs the ladder (unit → scoped list), stops a rung on a real failure and reports in the fixed format.
6. **Triage** every non-green report (below). Fixes are new tasks (`--role fixer --deps <tester task>`) dispatched into the same worktree; the tester reruns the failing tests first, then the full ladder on the new sha.
7. **Gate and merge** (below), then **close**.

## Choosing the tests

Scoped tests are the slow lane; run only what the diff can reach. The lead decides the list, never the tester.

1. The profile's `test.scope` command (`<base> <head> --repo <wt>`), if set, prints the tests a diff reaches — for a plan `<main> plan/<slug>`, for a fix `<tested sha> <fix sha>`. Without one, map changed modules to their tests by reading the diff.
2. Shared/infrastructure changes are judged by reading the diff: add the features whose behaviour the change reaches, nothing else. A rename with a green build needs no scoped test.
3. A retest after a fix is the failing ids plus the fix's own scope — never the whole suite again. The whole slow suite runs only when the user asks.

A list over ~40 slow tests is a sign the plan should be split; say so.

## Before every dispatch: check the fleet, reuse first

Since Orca 1.4.246 an accepted `worker_done` schedules release ~2 minutes later (`autoReleaseAt`); release archives the output (`worker-read --source auto` still works) and closes only that worker's terminal. It answers `retained` for reused, pre-existing or user-kept terminals; workers started in a new worktree (`new-child`/`new-top-level`) stay open until you release them.

1. `python3 $S/orca-fleet.py [--worktree <wt>]` — workers (liveness, running/settled, terminal), the worktree's terminals as BUSY / IDLE-REUSABLE / EXITED / ORPHAN, with reuse and close commands.
2. **Reuse** a settled, live worker whose context fits (a fix in files it just wrote goes back to that engineer): `tasks.py dispatch T-xxx --terminal <handle> --worktree <its worktree> --spec-file …`. A fresh worker only when none fits, the context would mislead, or you need a different model.
3. A worker you will not reuse: `worker-release` now; a `retained` terminal you no longer need: `orca terminal close --terminal <handle>`.
4. A fix of one or two lines found while reviewing is the lead's — a T0 task, no worker.

## Task board — `tasks.py`

Orca's own tasks live in one Run and never show subagents, so they vanish across sessions and compaction. The board `<plansDir>/tasks.json` in the main checkout (inside the project; track it or git-ignore it per the project, but always ignore `<plansDir>/*.lock` and `<plansDir>/.tasks-*`) is the only record; only `tasks.py` writes it (locked, atomic, checked moves).

| Status | Means | Set by |
|---|---|---|
| ⬜ `todo` | planned and specified, not started | `add` |
| 🔵 `running` | a worker, subagent or the lead has it | `dispatch` (Orca), `start` (subagent/lead) |
| 🟡 `review` | reported done; not verified yet | `review`, or `sync --apply` when the dispatch completed |
| ✅ `done` | verified: sha in `git log`, `[STATUS]` green | `done --sha/--evidence` (refused without proof) |
| ⛔ `blocked` | waiting on a CR, the user or another task | `block --note` |
| ❌ `failed` / ⏹ `cancelled` | dispatch failed, or dropped | `fail --note`, `cancel`; `reopen` → `todo` for a retry or fixer round |

```
T="python3 $S/tasks.py"
$T add --plan <slug> --title "<role>: <what>" --role engineer|designer|tester|fixer|writer|reviewer|researcher|lead \
   --executor orca|subagent|lead --files <owned,paths> [--deps T-001] [--tier T0..T4] [--level L1..L4] [--parent T-001] [--lead T-001]
$T dispatch T-003 --spec-file <plansDir>/specs/T-003.md [--worktree path:<wt>] [--role designer] [--prefer agent:model@effort] [--fails 2] [--terminal <h>] [--keep-open] [--dry-run]
$T start T-004 --agent-id <agentId>        # Agent-tool subagent        $T start T-005   # inline (lead)
$T review T-003 --sha <sha> [--actual-files N]   $T done T-003 --sha <sha> --evidence "[STATUS] SUCCESS …" --actual-files N
$T lease acquire|release|show [<resource>] --holder T-005   $T edit T-003 --files … [--force]
$T list [--plan <slug>] [--all]   $T next   $T show T-003   $T sync [--apply] [--run <id> …]   $T archive --plan <slug>   $T html --open
```

- **Each wake-up** → `tasks.py inbox` (it moves reported tasks to `review` with the sha), then verify before `done`. A subagent notification → `review` by hand. `sync --apply` catches what the inbox missed (completed → `review`, failed → `failed`); it reads the Runs recorded on the tasks.
- **Session start or after compaction:** `list` is the state of the team; `next` lists todo tasks whose deps are done and whose files are free — the next wave.
- The board keeps the 10 most recent done/cancelled tasks; older ones move to `tasks-archive.json` (an archived done dep still counts). Report to the user from `list`, not from memory.
- **Dashboard** `<plansDir>/tasks.html` is rebuilt on every write and reloads itself every 10 s: status tiles, agents at work with agent · model · tier · level, per-plan progress, kanban, activity, a detail view per task (route, run, spec, actual files).

## Triage — decide in this order

Full decision tree and reply texts: `references/triage.md`.

| Class | Signal | Action | Engineer on the next plan |
|---|---|---|---|
| 1 Environment | no test ran: busy/killed/timeout without a result line, resource missing | tester already reran once; still failing → check nothing else holds the resource, reset it (profile `notes`), tester reruns | untouched |
| 2 Local defect | a test of code this plan touched fails, cause is inside the plan's diff | fixer task: failure report + plan + `git diff <main>...plan/<slug>`; reproduce with a test first, fix, build, commit, report sha | untouched |
| 3 Design / spec gap | the fix changes a signature, behaviour or copy the plan or spec fixed | task `blocked`; record a CR (profile `changeRequests`); revise the plan; a parallel plan using the affected API → **PAUSE** it | paused only if dependent |
| 4 Not this plan | the same test fails on main, or it asserts behaviour the plan intentionally changed | pre-existing → record it, do not block the merge; outdated test → confirm against the spec, then a fixer updates it | untouched |

Two fix rounds per plan, then stop delegating: read the failure yourself or ask the user. A flaky test is class 1 only with evidence (it passes on rerun with the same sha).

## Pause, resume, abort

Orca cannot freeze a running agent, so pausing is a contract every spec carries: workers run `worker.py <T-id> inbox` before starting a new file and after every build. Send `tasks.py send T-xxx --subject PAUSE --body "<reason>"`. The worker commits `wip: <slug> <what is half done>`, runs `worker.py ask "Paused at <step>"` and ends its turn. Answer with `tasks.py reply T-xxx` and exactly one of `RESUME`, `REBASE <ref> then RESUME`, or `ABORT`. On ABORT the worker reports `done --outcome failed`; you release it and `block`/`cancel` the task. `worker-stop` only for a worker damaging something, under the orchestration guide's positive-proof rules.

## Merge gate

Merge plan N into the main branch only when all hold:

1. every task of the plan is `done` (or `cancelled` with a note) on the board;
2. the tester's green report names the branch's **current** HEAD sha;
3. you read the whole `git diff <main>...plan/<slug>` against the plan and the spec, and every deviation is fixed or recorded as a CR;
4. after rebasing on main, the build and the unit rung are green again (through the tester lane if main moved);
5. the user asked for commits/merges (follow the rules file) — otherwise leave the branch merge-ready and say so.

Merge with `git merge --no-ff plan/<slug>` from the main checkout, stage nothing else, keep other sessions' uncommitted files untouched.

## Coordinator loop — no waiting

All messaging goes through scripts, so the board and dashboard see every step:

| Who | Command | Board effect |
|---|---|---|
| coordinator | `tasks.py dispatch T-xxx --spec-file …` | `running`; dispatch, terminal, model and base sha recorded; the spec gets the REPORTING footer |
| worker | `worker.py T-xxx status "…"` | note |
| worker | `worker.py T-xxx ask "…"`, then ends its turn | question shown on the dashboard |
| worker | `worker.py T-xxx escalate "…"` | `blocked` (applied by `inbox`) |
| worker | `worker.py T-xxx done --outcome …` | `review` (sha, files) or `failed`; refused if there is no commit or the commit is off-scope |
| coordinator | `tasks.py inbox` | applies every message, prints `[NEXT]` actions |
| coordinator | `tasks.py reply T-xxx "…"` / `tasks.py send T-xxx --subject … --body …` | question cleared / note; RESUME unblocks |

Never call `orca orchestration send|ask|reply|check` directly, and never wait: no `check --wait`, no polling loop, no sleep. The cycle:

1. Dispatch the whole ready wave (`tasks.py next`, then `dispatch` each).
2. **End your turn.** Orca wakes you when mail arrives for your Run.
3. When woken, run `tasks.py inbox` once. It consumes the batch, applies it to the board, and prints what to do next: answer questions (`reply`), verify each `review` task's sha (`git -C <wt> log -1`, diff against the plan), then `done`/`fail`, update the plan's `Status`, and dispatch the next wave.
4. Run `plan-wt.sh tidy` (closes idle terminals, EMPTY worktrees and merged branches; never touches work), then `plan-wt.sh status` and act on every line before ending the turn:
   - `READY`: all tasks are closed and there are commits. Run the merge gate. If the user agreed to merges, merge and `plan-wt.sh close <slug>`; otherwise tell the user it is merge-ready and `park` it.
   - `WAITING` with nothing you can dispatch now: `park` it.
   - `DIRTY` with no open task: inspect it.
   - `PARKED`: report it; `open` it only when its tasks are dispatched.
5. End your turn again. An empty inbox is fine: Orca wakes you on the next message.

- `tasks.py sync --apply` catches a worker that finished without reporting (worker-list `dispatchStatus`). Run it at session start, after compaction, and before telling the user what is running.
- **A dispatch closed too early** (a `done` before the work is finished): `reopen` the task and `dispatch --terminal <handle>` on the same terminal.
- **A dispatch that fails at `dispatch_input`** (agent idle at its prompt): close that terminal, `reopen`, dispatch again; confirm `stage.detail` is `input_accepted`.
- **Launch failures:** `dispatch` excludes a model whose `worker-start` fails and retries with the next route candidate (up to 3), logging each failure on the task.

## Closing a session

`plan-wt.sh tidy` ran; `plan-wt.sh status` shows a worktree only for a plan with a running worker — every other plan is closed (merged) or PARKED and listed in the report. Every worker settled and released; board synced (`tasks.py sync --apply`) and every running task either live or moved. Then report.

## Report to the user

Short and in the user's language: a table of plans with state, tasks done/open, sha and evidence, then blockers and decisions taken (with CR ids), and the dashboard path. Do not paste worker transcripts.
