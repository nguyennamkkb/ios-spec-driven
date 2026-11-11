# Worker spec templates

Every spec is self-contained: the worker sees nothing but this text and the files it points to. Point to the plan file instead of copying it. Save each spec as `<plansDir>/specs/T-xxx.md` and dispatch it with `tasks.py dispatch T-xxx --spec-file <that file>`. Replace every `<…>`; values in `{…}` come from the project profile (`project.py show`).

Do not write messaging commands into a spec. `tasks.py dispatch` appends a REPORTING footer to every spec it sends (`T-xxx.sent.md`). The footer gives the worker its only messaging commands, `scripts/worker.py T-xxx status|ask|escalate|inbox|done`. Each command also updates the board, so the dashboard shows the whole lifecycle. Workers never call `orca orchestration` themselves and never wait or poll.

## Shared blocks

**SCOPE** (all workers)

```
Task: <T-xxx> of plan <slug> (<plansDir>/<file>.md). Target: only this worktree <wt> (branch plan/<slug>). Never cd into the main checkout or another worktree.
Follow the project rules in {rulesFile}. Load these skills before editing: <project skills, if any>.
Build only with: {build} — run from the worktree root.
Never edit lead-owned files ({leadFiles}); if one needs a change, ask.
Create and change files with Write/Edit, not sed or scripts.
```

**INBOX** (all workers)

```
Run the footer's `inbox` command before starting each new file and after every build. On PAUSE: commit your work as "wip: <slug> <what is half done>", run `ask "Paused at <step>"`, then end your turn. Orca wakes you with the reply: RESUME → continue; REBASE <ref> then RESUME → git rebase <ref>, build, continue; ABORT → `done --outcome failed`.
```

**REPORT** (all workers)

```
Use only the footer's commands. Run `status` when you start and at each milestone before the last step; never run it right before `done`, which already reports the outcome. Questions go through `ask`, then end your turn; never wait for the answer in a loop. Finish with exactly one `done --outcome succeeded|failed --summary "…"`, and include the build/test runner's status line in the summary. `done` is final and closes your dispatch, so run it only when all work is finished, never as a test. It checks that you committed since dispatch and that the commit touches only your files, and it refuses otherwise: fix the problem and run it again. Copy ids (device ids, shas) from command output, never retype them.
In the summary also give: the number of files you actually changed, and any snag outside the spec (another module touched, a lead-owned file needed, a build or test that behaved unexpectedly) — the lead uses this to grade the next task.
```

**PEER** (workers under a split plan lead, T4)

```
Your plan lead is dispatch <lead dispatch id> (task <T-xxx>). Questions about the plan, your files or another peer go to the lead first, through the footer's `ask` (the lead's Run receives it). Only a PAUSE/RESUME/ABORT from the supervisor overrides the lead. Other peers work in this same worktree on other files: never edit, stage, stash, reset or rebase their files; commit only your own paths (git add <your files>; git commit).
```

## Plan lead (T4, phase B)

```
ROLE: lead of plan <slug> in worktree <wt> (branch plan/<slug>). You split, review and triage; the supervisor keeps the task board, dispatches, holds exclusive resources and merges.
Plan: <plansDir>/<file>.md. Skeleton and lead-owned file edits are already committed by the supervisor.
1) Grade each piece of work with q-plan's levels L1–L4. An L1 of 1–3 files you may do yourself, build, commit. L4 (contract, signature or spec change): stop and ask.
2) Propose the rest as one `ask` to the supervisor (then end your turn), one line per sub-task: title | role (engineer/designer/tester/fixer/writer/reviewer) | L-level | owned files (disjoint across sub-tasks) | deps. Batch small items of one module into one sub-task. The supervisor answers with the board task ids and dispatch ids it started.
3) When a peer reports, read its commit (git show <sha>) against the plan; send fixes back through the supervisor as a new sub-task proposal. Triage tester failures: class 1 environment, 2 local defect (propose a fixer), 4 not this plan; class 3 (design/spec gap) goes to the supervisor as an escalation.
4) When every sub-task is done and the tester reports green on HEAD, run the footer's `done --outcome succeeded` exactly once, with "merge-ready <HEAD sha>", the sub-task list with task ids and shas, test evidence and open issues.
Never: run worker-start, task-create, run-create or tasks.py yourself; run the test command; edit lead-owned files or files a peer owns; merge, rebase onto {mainBranch} or push; change the plan's Signatures or Decisions; pick models.
<SCOPE>
<INBOX>
<REPORT>
```

## Engineer

```
ROLE: engineer for plan <slug>. You code and build; you never run the test command (the tester owns testing<, and the {test.exclusive}>).
Plan: <plansDir>/<file>.md (a q-plan) — implement Order steps <n–m> (or: the whole plan) and follow its Constraints section. Signatures and Decisions are fixed; if one is wrong, ask instead of changing it. Only fill bodies the plan names; delete each body's step comments together with its TODO placeholder (q-plan skeleton). Tick each finished Order step "- [x]" in the plan file only if the lead asks.
You own: <exact file list, the same as the board task>. Do not edit other files.
<SCOPE>
Build after each step and fix errors before the next. Commit when the build is green: "<slug>: <what>" + blank line + "Co-Authored-By: <model attribution>". Do not push.
<INBOX>
<REPORT>
Acceptance: build succeeds on the final commit; diff limited to the owned files; the plan's Done criteria for your steps hold; report any deviation from the plan.
```

## Tester

```
ROLE: tester for plan <slug> at commit <sha>. You only run tests and report; never edit, commit or fix anything, and never reset or reconfigure the test environment.
Target: only this worktree <wt>. Use only: {test.command} from the worktree root, with the selectors below.
Lease (only when {test.exclusive} is set): before the first test run, python3 .claude/skills/orca-orchestrator/scripts/tasks.py lease acquire --holder <T-xxx> --ttl-min 90. Refused → do not test; ask the lead, naming the holder it reports. Hold it for the whole ladder; release it (lease release --holder <T-xxx>) right before worker_done.
Ladder — stop at the first rung with a real failure:
 1. <unit tests: targets or classes>
 2. <the lead's scoped list (test.scope or by hand), one selector per test> — run nothing else; never the whole slow suite
Environment errors (busy, killed, timeout without a result line, resource missing): rerun that rung once; still failing → report class 1, do not continue.
Retest mode (when told "retest <test ids>"): run those ids first; green → run the full ladder.
<INBOX>
Failure report (one per failing test): test id; first failure message with file:line; rerun command; your class guess 1–4 (environment / local defect / design gap / not this plan) with one-line reason. Also the sha tested, and per rung: status, test count, failure count, start–end time.
Then exactly one `done --no-commit`, with --outcome succeeded only if every rung is green.
```

## Fixer

```
ROLE: fixer for plan <slug>. One failure to fix, nothing else.
Failure: <tester's report block, verbatim>
Plan: <plansDir>/<file>.md. Diff of the plan so far: git diff {mainBranch}...HEAD.
Steps: 1) write or adjust a unit test that reproduces the failure where the logic allows it; 2) fix the cause inside <files allowed>; 3) build; 4) commit "<slug>: fix <test id>" + co-author line.
You do not run the test command (the tester reruns it). If the fix needs a signature, behaviour or copy change the plan or spec fixes, stop and ask — that is the lead's decision.
<SCOPE>
<INBOX>
<REPORT>
```

## Writer — translation

```
ROLE: writer (translation) for plan <slug>. Translate the values of <target-language string files> from the matching <source-language files> into natural, concise <language> UI copy (the platform's official terms for system features). Keep every key, the order, the file format and every format specifier (%@, %d, {name}…) exactly. Keep brand names and agreed loanwords unchanged (<list>) and list any other value you leave identical.
You own only those string files. Validate with <the project's lint / key-check commands>. Commit "<slug>: <language> translation" + blank line + "Co-Authored-By: …". Do not push.
<INBOX>
<REPORT>
```

## Writer — docs

```
ROLE: writer (docs) for <slug>. Apply these decided documentation changes, nothing else: <list: file → change, ids, exact copy>. Follow the documentation and ID conventions in {rulesFile}; quote the user verbatim where a change request records who raised it.
You own only: <doc files>. Never edit code, string files or build configuration. If a change needs a decision the list does not give, ask the lead instead of inventing.
Run the project's doc/ID checks when ids change. Commit "<slug>: docs" unless told not to (then report with `done --no-commit`).
<INBOX>
<REPORT>
```

## Reviewer (optional)

```
ROLE: read-only reviewer of plan <slug> at <sha>. Compare git diff {mainBranch}...HEAD with <plansDir>/<file>.md, the spec sections it cites and the project rules in {rulesFile}. Report findings as: file:line, rule or spec id, what is wrong, evidence. No edits; report with `done --no-commit`.
<REPORT>
```
