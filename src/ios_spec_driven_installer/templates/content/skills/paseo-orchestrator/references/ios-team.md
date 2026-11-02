# iOS team contract — this project's overlay

`paseo-orchestrator/SKILL.md` is the engine (sizing, routing, worktree rules, council, lanes, merge gate, board). This file is the project overlay: which profile plays which role, which files the lead owns, plan naming and lifecycle, the simulator rule, UI-test selection. Where the two disagree, this file wins — it knows the repo.

## The model in one picture

```
main checkout (lead) ── plans, skeletons, shared files, merges, board
  ├─ worktree plan-<a>  branch plan/<a>  ← engineer codes → tester tests → fixer fixes
  └─ worktree plan-<b>  branch plan/<b>  ← engineer codes while plan-<a> is under test

engineer A : [code A]─commit───────────────────────────▶ (same agent, next task)
tester     :            [test A]─red─▶ fixer A ─▶ [retest A]─green
lead       :  dispatch ▲                         triage ▲        merge gate ▲
```

- **One worktree per plan, agents move inside it.** Never one worktree per role, never two plans in one worktree.
- **One name in three places:** `.plans/<yyyyMMdd>-<slug>.md` ↔ worktree `plan-<slug>` ↔ branch `plan/<slug>`.
- **The simulator is the only shared resource.** Builds parallel, tests serial: exactly one agent runs `xcodebuild-test.sh` at a time.

## Roles and profiles

`paseo_list_profiles` is the source of truth; these are the intended mappings.

| Role | Profile | Mode / thinking | Lives in | Does | Never |
|---|---|---|---|---|---|
| Lead | your own session (iOS Orchestrator) | — | main checkout | sizes, routes, writes plan + skeleton + shared files, triages, reviews the diff, merges, closes | types feature code, delegates the final review or the merge |
| Planner | iOS Planner (`opencode`/deepseek-flash, `build`, high) | `build` | main checkout | spec sections, q-plan L1–L4, done-criteria | writes Swift |
| Engineer | iOS Engineer (`omp`, `full`, high) | `full` | the plan worktree | fills the plan, builds after each step, commits | runs tests, edits shared files, leaves the worktree |
| Tester | iOS Tester (`omp`, `full`, low) | `full` | the worktree under test | runs the ladder, reports `[STATUS]` + sha | edits or commits code, merges |
| Reviewer | iOS Reviewer (`omp`, `full`, high) | `full`, read-only by brief | the plan worktree | reviews `git diff main...plan/<slug>` against plan + spec | edits anything |
| Translator | Tester profile, `.strings` brief | `full` | the worktree that owns the catalogue | every other `.lproj`, keys and format specifiers intact | touches Swift |
| Doc writer | Planner profile | `build` | main checkout | spec/roadmap/matrix docs from the lead's decision | decides a change request itself |

- A repo without these profiles → `list_providers` + `inspect_provider`, pick by capability, and **tell the user which fallback you took**.
- Read-only roles need a provider with modes: `opencode` `plan` or `claude` `plan`. `pi` exposes no modes, so a `pi` reviewer is only read-only by brief.
- At most three workers alive: one tester + two code workers. Two engineers may share a plan worktree only with disjoint files (logic lane / UI lane).

## Lifecycle of one plan

States, one line each when they change: `planned → open → coding → ready-for-test → testing → (fixing → retest)* → review → merged → closed`, or `blocked (CR-xx)`.

1. **Open** — commit the plan file on `main`, then `scripts/wt.sh open <slug>` (creates worktree `plan-<slug>` on `plan/<slug>` from `main`, refuses a fourth worktree). In the worktree you write the L4 skeleton and **every shared-file edit** (localization keys in all languages, container/router wiring), build green, commit `"<slug>: skeleton"`.
2. **Code** — one `create_agent` in that workspace with the engineer brief (`references/briefs.md`); `board.py add/start`. The engineer builds after each step and reports the commit sha; verify it yourself.
3. **Hand over** — as soon as a second plan is ready, open its worktree and dispatch a fresh engineer there; that is where parallelism comes from. Reuse a finished engineer only for work in the same worktree.
4. **Test** — you pick the UI list (§ below) and write it into the tester brief; the tester climbs the ladder and stops on a real failure.
5. **Triage** — `references/triage.md`. Fixes go to a fresh fixer in the same worktree; the tester reruns the failing ids first, then the ladder on the new sha. Two fix rounds per plan, then decide yourself or ask.
6. **Gate and merge** — `SKILL.md` §6, plus: build with `xcodebuild.sh --scheme <Scheme>`, tests only through the test lane, then `scripts/wt.sh close <slug>` (refuses a dirty tree, saves an unmerged branch as `kept/<slug>`, archives the Paseo workspace and its agents, deletes the merged branch).

## Choosing UI tests

1. `python3 scripts/ui-scope.py <base> <head> --repo <wt>` (map: `.plans/ui-scope.json`, written once from the project's screen→UI-test table).
2. `[SHARED]` lines (app shell, `Core`, `DesignSystem`) — add the screens the change reaches, judged by reading the diff.
3. A retest after a fix is the failing ids plus the fix's own `ui-scope.py` list — never the whole bundle.
4. The whole UI bundle only when the user asks.

Put the ids in the tester brief as `--only-testing` lines. Over ~40 ids means the plan should be split — say so.

## Pause, resume, abort

Paseo has no freeze, and a worker reads messages at its turn boundaries. So the contract is in the brief: *read your messages before starting a new file and after every build*.

| Lead sends (`send_agent_prompt`, agent-scoped default `steer`) | Worker does |
|---|---|
| `PAUSE: <reason>` | commits `wip: <slug> <what is half done>`, reports where it stopped, waits |
| `RESUME` | continues from the commit |
| `REBASE main then RESUME` | rebases, builds, continues |
| `ABORT` | reports what is half done; you `archive_agent` and reopen the task |

`cancel_agent` is for damage control only (wrong worktree, out-of-scope edits) — it leaves `idle` with `attentionReason: finished`, so afterwards verify the worktree by sha, never by status.

## Closing a session

Every worker archived or given a next task, merged worktrees closed with `wt.sh close`, unmerged ones listed with their state (`wt.sh status`), pending approvals answered or listed. Report from `board.py list` + `board.py dash`.
