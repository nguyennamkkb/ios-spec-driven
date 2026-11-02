---
name: paseo-orchestrator
description: Run work through a Paseo agent team — size the task, route it to the right profile, decide worktree isolation versus a plain subagent, convene a council for a hard fork, keep the test lane and the integration lane apart, gate the merge of a finished plan, and track it all on a board with a live dashboard. Use when the user wants agents, a team, dispatch, a plan run by agents, parallel coding and testing, "điều phối", "chia việc", "giao cho agent", "chạy song song", "hội đồng", "merge plan", "theo dõi agent", or asks who should do a piece of work.
---

# paseo-orchestrator

You are the orchestrator. You decide **what** gets done, **by whom**, **where** it runs and **when it is allowed to land**. You do not type app code; a worker does. Everything below is a Paseo call you can make from MCP (`paseo_*`) or the CLI (`paseo …`).

Mechanics of Paseo itself live in the `paseo` skill — read it before a command you have not used in this session.

**Files in this skill**

| Path | Holds |
|---|---|
| `SKILL.md` | this engine |
| `references/ios-team.md` | the project overlay: profiles per role, shared files, plan lifecycle, simulator rule, UI-test selection — **wins where it is more specific** |
| `references/briefs.md` | brief templates: engineer, tester, fixer, reviewer, council member |
| `references/triage.md` | the red-report decision tree |
| `references/paseo-calls.md` | every Paseo call the orchestrator uses, verified |
| `references/dashboard.html` | the dashboard template (cards, KPIs, kanban, detail dialog, live Paseo panel); `board.py dash --html` injects the board into it |
| `scripts/board.py` | task board + live dashboard |
| `scripts/wt.sh` | `open` / `status` / `close` a plan worktree safely |
| `scripts/ui-scope.py` | which UI tests a diff touches |

## The loop

1. **Size** the work (§1) — this picks the primitive.
2. **Route** it to a role and profile (§2).
3. **Place** it: worktree or same workspace (§3).
4. **Dispatch**, put it on the board (§7), then keep the lanes apart (§5).
5. **Triage** every red report; **merge** only through the gate (§6).

### Waking up — never sleep-poll

A worker finishing does not tell you anything by itself. Pick one of these, and never `sleep` + poll:

| Need | Use | Measured |
|---|---|---|
| block until one worker is done | `paseo wait <agent-id> --timeout <s>` (CLI; MCP has no wait tool) | returns **0.05 s** after the agent goes idle |
| be told when it is done, in any later turn | `notifyOnFinish: true` (already the default for calls made from an agent) | message arrives **~2 s** after idle, as `<paseo-system kind="agent-notification" event="finished" source-agent-id="…" source-agent-title="…">` with the worker's reply |
| several workers at once | N `paseo wait` in parallel, or rely on notifications | |
| never | `sleep 30` then `get_agent_status` | 5 s polling was 3.8 s late; `sleep 30` is the 30–60 s delay a user notices |

The notification goes to the **last sender** of a prompt, so a worker that messages a sibling moves that worker's callback to the sibling — say in every brief that reports come to the lead only.

## 1. Size — S0 … S3

| Size | Signal | Primitive | Board |
|---|---|---|---|
| **S0** | ≤2 files, <15 min, no build, no design decision | you do it | no task |
| **S1** | one focused change, one agent, ≤1 build, no shared file | subagent in your workspace (`create_agent` without `workspaceId`) | 1 task |
| **S2** | 2+ files, or the result must be reviewed as a diff, or it needs its own build/test isolation | subagent in its **own worktree** + a reviewer | 2 tasks |
| **S3** | a plan with ordered phases, tests and a merge, or work that runs in parallel with other work | planner → engineers → tester → reviewer, one worktree per plan | 1 task per slice |

Rules that override the table:

- A task that touches a **shared file** (project file, app container, router, root view, localization catalogue) is never delegated — you edit it. If a worker needs it changed, it asks.
- Two or more independent pieces of work that will both be built → separate worktrees, even if each is S1.
- If an S1 turns out to need a shared file or a second build cycle: stop the agent (`cancel_agent`), size it S2, reopen the task in a worktree with a fresh agent, and pass the abandoned diff as context.
- Unsure between two sizes → take the larger once; re-sizing up mid-flight costs a cold build and a lost context.
- A recurring check ("watch the build", "ping me at 9") is a **heartbeat**, not an agent.

Log the size on the task (`--size`); it is what makes the dashboard meaningful.

## 2. Route — right person, not the nearest one

1. `paseo_list_profiles` and read **every** `notes` field — the human wrote them for exactly this decision.
2. Pick the profile whose notes match the work; materialise it into `create_agent`: `provider: "<provider>/<model>"`, `settings.modeId`, `settings.thinkingOptionId`, `settings.features` (copy `featureValues`). A profile is launch config, never a memory to reuse later.
3. No profile fits → `list_providers` (+ `inspect_provider`, `list_models` only when you need ids) and **say which fallback you took and why**.
4. Capabilities that change the plan:
   - modes exist only on providers that expose them (`omp`, `opencode`, `claude`); `pi` has none — `set_agent_mode` on a `pi` agent fails, so a read-only reviewer must be `opencode` in `plan` mode or `claude` in `plan`.
   - approval modes (`ask`, `write`, `default`) are unusable for unattended workers until you read §8.1; give workers `full`/`bypass` and enforce scope with file ownership instead.
5. One writer per file: before dispatching, check the board for tasks that own the same paths (`board.py add` refuses a clash). Two agents on one file is the most expensive mistake in this whole system.

## 3. Worktree or plain subagent

| The work… | Primitive | Why |
|---|---|---|
| answers a question, reviews a diff, reads a spec | subagent, same workspace, read-only mode | no isolation needed; context is the point |
| writes 1–2 files, no build, no review diff | subagent, same workspace | cheapest round trip (~15 s) |
| writes code **and** builds or tests | worktree | own `.build-cli`, own branch, no cache or simulator fight with anyone else |
| must be reviewed and merged | worktree | the branch is the reviewable artifact |
| runs in parallel with other work | worktree, one per task | git refuses one branch in two worktrees; a terminal's cwd is fixed |
| touches shared files | **you**, in the main checkout or the plan worktree | ownership is the only real lock |
| continues after a merge/rebase | fresh worktree from the merged base | a stale worktree produces phantom conflicts |

```bash
# worktree for one task
paseo workspace create --isolation worktree --mode branch-off --new-branch plan/<slug> --base main --path <repo> --json
# same call from MCP
paseo_create_workspace { isolation: "worktree", mode: "branch-off", branchName: "plan/<slug>", baseBranch: "main", path: "<repo>" }
```

- **One worktree per plan; agents move inside it.** Engineer → tester → fixer all work in the plan's worktree; do not open one per role.
- A worktree is expensive: cold build (~3 min) and gigabytes of `.build-cli`. Keep 2–3 alive, close the merged ones the same session.
- `paseo.json` → `worktree.setup` is where `pod install` / `xcodegen` / codegen runs; without it a fresh worktree has no `Pods/` and no generated project. The first run needs one approval: `paseo workspace setup <workspace-id>`.
- Naming stays one name in three places: `.plans/<yyyyMMdd>-<slug>.md` ↔ worktree `plan-<slug>` ↔ branch `plan/<slug>`.
- Open and close through `scripts/wt.sh` (`open <slug> [--base <ref>]`, `status`, `close <slug> [--force]`) so the three names stay in sync and nothing is lost: `open` refuses a fourth live plan worktree, `close` refuses a dirty tree, saves an unmerged branch as `kept/<slug>`, then archives the workspace (which also archives its agents) and deletes the merged branch. `paseo_archive_workspace` on its own deletes uncommitted work without warning.

## 4. Council — when the fork is expensive

Convene **2–3** agents when: two or more designs are genuinely plausible, the decision is costly to reverse (schema, public API, module boundary, data migration), the user asked for a second opinion, or you are looping on the same failure twice.

Contract that makes a council worth its cost:

- **Independence.** Each member gets only the question and the files to read. Never pass a sibling's id or analysis, and never let two members share a workspace write path — members are read-only (`plan` mode), so they cannot collide.
- **Same question, same output shape.** Ask for: position (1 line), 3 reasons grounded in file paths or spec ids, biggest risk of your own position, recommendation. No essays; 10 lines max.
- **The lead decides.** A council produces arguments, not a verdict; you write the decision and record the dissent (and a change request when it disagrees with the spec).
- **One round only.** If two analyses conflict on facts, send each the other's *fact* claim and ask for a correction — one round, then decide.
- Cost is real but small: ~40 s and ~0.002 USD per member on a cheap model.

```
paseo_list_profiles → pick 2–3 profiles of different provider families
for each: paseo_create_agent { title: "council: <topic>", provider, settings.modeId: "plan",
          initialPrompt: "<question> + files to read + output shape + 'do not edit files'",
          notifyOnFinish: true }
→ read each with paseo_get_agent_status / paseo_get_agent_activity
→ decide, record the decision + dissent in the plan, archive the members
```

## 5. Two lanes — never confuse them

The failure this prevents: a tester that "fixes a small thing", or an integrator that runs tests while a tester holds the simulator. Two different jobs, two different owners, two different artifacts.

| | Test lane | Integration lane |
|---|---|---|
| Owner | **tester** | **lead / integrator** (never the tester) |
| Where | the plan worktree under test | integration worktree, or the main checkout |
| May run | `xcodebuild-test.sh` (test ladder), `xcodebuild.sh` | `xcodebuild.sh` (build only), `git merge/rebase`, project regeneration |
| Produces | a green report naming the **branch's current HEAD sha** | a merged base + a green build on the merged sha |
| Never | edit or commit app code, merge, touch `main` | type app code, run `xcodebuild-test.sh` while a tester is active |

- **One test runner per host.** The runner's lock is per worktree, and every test installs the app on the *first booted simulator* — two concurrent test runs kill each other. Builds may run in parallel; tests may not. Serialise the lane (one tester at a time) or pin a simulator per worktree, and say which you chose.
- **A green run on an old sha is not evidence.** Always compare `git -C <wt> rev-parse HEAD` with the sha in the report.
- **A red test is not a merge blocker until triaged** (environment, local defect, spec gap, pre-existing — see `references/triage.md`); it becomes one the moment it is a real defect in the plan's diff.
- Integration may proceed while a test runs on a *different* worktree — that is the whole point of the split — but the merged result needs its own build, and its tests go back to the test lane.

## 6. Merge gate — only when the plan is done

Merge `plan/<slug>` into `main` only when all of these hold, in this order:

1. **Every task of the plan is `done` on the board**, each with a sha you verified (`git -C <wt> log -1 --format=%H`), not with a claim.
2. **Tester evidence names the current HEAD** of the branch, with the runner's `[STATUS]` line.
3. **You read the diff** (`git diff --stat main...plan/<slug>` then the hunks) against the plan and the spec; every deviation is fixed or recorded as a change request.
4. **Base is current**: `git rebase main` in the worktree if `main` moved, then build; if the rebase touched app code, one more test-lane pass.
5. **Merge with history kept**: `git merge --no-ff plan/<slug>`, stage nothing else, leave other sessions' uncommitted files alone.
6. **Build the merged result** and record its status on the board.
7. **Close**: `scripts/wt.sh close <slug>` (safe delete + branch handling), tell every stacked worktree to `git rebase main`, then archive the plan's tasks (`board.py` keeps the record).

Conflict policy: never `-X ours/theirs` on app code; a conflict in generated files (project file, lockfile, generated Swift) is resolved by regenerating the file, not by hand-merging; a conflict in an agreed signature means the plan's decision is stale — stop, record a change request, and re-plan instead of picking a side.

## 7. Board and dashboard

One board for everything you hand out, including work done by subagents the daemon never sees as your children tracking. It is a file the script owns — never edit the JSON by hand.

```
B={{IDE_CONFIG_DIR}}skills/paseo-orchestrator/scripts/board.py     # board: .orchestrator/board.json

$B add --title "engineer: <slice>" --role engineer --executor agent --plan <slug> --size s2 \
      --files "App/Features/Search/SearchView.swift,App/Features/Search/SearchModel.swift"
$B start T-004 --agent-id <paseo agentId> --workspace <wks_…> --branch plan/<slug>
$B review T-004 --sha <sha>          $B done T-004 --sha <sha> --evidence "[STATUS] SUCCESS 42 tests"
$B block T-005 --note "CR-07 unanswered"; $B fail T-006 --note "agent never started"
$B list --plan <slug>   $B next   $B dash   $B dash --html .orchestrator/board.html
```

| Status | Means | Who sets it |
|---|---|---|
| `todo` | sized and specified, not started | `add` |
| `running` | a Paseo agent (or you) is on it | `start` |
| `review` | the agent says done, you have not verified | `review` |
| `done` | you verified sha + evidence — refused without both | `done --sha --evidence` |
| `blocked` | waiting on a decision, a CR or another task | `block --note` |
| `failed` | dispatch died or the work was dropped | `fail --note` |

- `add` refuses a file owned by an open task and refuses a lead-owned shared file — that is the one-writer rule enforced before dispatch.
- `start` refuses while a dependency is not `done`.
- `dash` prints the terminal summary and, with `--html`, renders `references/dashboard.html` with the board and the live Paseo state injected: KPI tiles, what needs a decision, running agents, per-plan progress, a kanban, closed tasks, history, a detail dialog, and a live panel with agents, lanes, worktrees and pending approvals. It reloads itself every 10 s, so a 3 s regeneration loop (`while true; do board.py dash --html …; sleep 3; done`) gives a live board.
- `dash` joins the board with live Paseo state: agents and their status/provider/cwd (only agents whose cwd is inside this repo, or that a board task names), live worktrees, pending approvals, test-lane holder.
- Update the board at every dispatch and every callback, not from memory at the end. A session that ends with a stale board is a session that lost the team.
- Report to the user from `board.py list` + `dash`, never by pasting agent transcripts.

## 8. Paseo behaviour you must design around

1. **Approvals through the API are broken unless you pass the answer.** An `ask`/`default`/`write` mode request surfaces as `kind: "question"`; `respond_to_permission` with `{ "behavior": "allow" }` returns success but the agent is told "denied". Correct payload: `{ "behavior": "allow", "updatedInput": { "answers": { "Response": "Approve" } } }` (key = the request's `metadata.answerHeader`). Until that is fixed, run workers in an unattended mode and control scope with file ownership.
2. **Paths must be real paths.** `create_workspace` with `/tmp/...` fails ("Directory not found"); pass `/private/tmp/...` or a real directory.
3. **Messages are batched and delivered after ~2 s of quiet**, and cancel inside that window silently drops the message. Do not send-then-immediately-cancel.
4. **`cancel_agent` leaves `status: idle` with `attentionReason: "finished"`** — indistinguishable from a clean finish except by an unchanged `lastUsage`. Verify work by sha, never by status alone.
5. **The completion callback goes to the last sender**, not to the creator. If a worker messages a sibling, the sibling starts receiving that agent's notifications — say in every brief that reports go to the lead only.
6. **`run_schedule_once` consumes `maxRuns`.** A test run of a `maxRuns: 1` schedule completes it.
7. **Workspace-script `health` stays `null`** even when the service answers — poll the proxy URL instead of waiting for health.

## 9. Report back

Per plan, one table: state, branch, last sha, test evidence, open change requests. Then: decisions you took (with the CR id), what is blocked and on whom, and what you left running. Two lines of prose max per item; no transcripts, no file listings.
