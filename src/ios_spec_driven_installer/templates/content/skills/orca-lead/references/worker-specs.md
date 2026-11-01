# Worker spec templates

Every spec is self-contained: the worker sees nothing but this text and the files it points to. Point to the plan file instead of copying it. Replace every `<…>`.

## Shared blocks

**SCOPE** (all workers)

```
Target: only this worktree <wt> (branch plan/<slug>). Never cd into the main checkout or another worktree.
Load the ios-swiftui-architect skill before editing Swift. Build only with bash {{IDE_CONFIG_DIR}}skills/xcodebuild-runner/scripts/xcodebuild.sh --scheme <Scheme> run from the worktree root.
Project rules (CLAUDE.md): no comments in Swift, tokens instead of literals, copy verbatim from the spec's ## Copy, never edit project.pbxproj, never edit the lead-owned shared files CLAUDE.md lists (AppContainer, AppRouter, RootView, the .strings files…) — if one needs a change, ask.
Create and change files with Write/Edit, not sed or scripts.
```

**INBOX** (all workers)

```
Read your inbox before starting each new file and after every build (orca orchestration check per your preamble). On PAUSE: commit your work as "wip: <slug> <what is half done>", then send a blocking ask "Paused at <step>, waiting" and wait. Reply RESUME → continue; REBASE <ref> then RESUME → git rebase <ref>, build, continue; ABORT → worker_done --outcome failed.
```

**REPORT** (all workers)

```
Send one orchestration message when you start and one with the result, then exactly one worker_done with --outcome succeeded|failed, --files-modified <comma list> and the runner's [STATUS] line. worker_done is final and closes your dispatch: send it exactly once, only when all work is finished, never as a test, placeholder or to try the CLI (learn flags with --help). If you sent one by mistake, send an escalation saying so and keep working; the lead re-dispatches you. Copy ids (UDIDs, shas, dispatch ids) from command output, never retype them. Send worker_done only after `git log -1 --format=%H` shows your commit; put that sha in the summary.
```

## Engineer

```
ROLE: engineer for plan <slug>. You code and build; you never run xcodebuild-test.sh or any test (the tester owns the simulator).
Plan: .plans/<file>.md — implement Order steps <n–m> (or: the whole plan). Signatures and Decisions are fixed; if one is wrong, ask instead of changing it.
You own: <exact file list>. Do not edit other files.
<SCOPE>
Build after each step and fix errors before the next. Commit when the build is green: "<slug>: <what>" + blank line + "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>". Do not push.
<INBOX>
<REPORT>
Acceptance: build [STATUS] SUCCESS on the final commit; diff limited to the owned files.
```

## Tester

```
ROLE: tester for plan <slug> at commit <sha>. You only run tests and report; never edit, commit or fix anything. Do not boot, erase or change simulators.
Target: only this worktree <wt>. Use only {{IDE_CONFIG_DIR}}skills/xcodebuild-runner/scripts/xcodebuild-test.sh from the worktree root, --scheme <Scheme>, --timeout 900.
Ladder — stop at the first rung with a real failure:
 1. --only-testing <App>Tests  (or: <plan unit test classes>)
 2. <the lead's UI list from scripts/ui-scope.py, one --only-testing per test> — run nothing else; never the whole <App>UITests bundle
Environment errors (Busy, signal kill, TIMEOUT without a result line): rerun that rung once; still failing → report class 1, do not continue.
Retest mode (when told "retest <test ids>"): run those ids first; green → run the full ladder.
<INBOX>
Failure report (one per failing test): test id; first failure message with file:line; rerun command; your class guess 1–4 (environment / local defect / design gap / not this plan) with one-line reason. Also the sha tested, and per rung: [STATUS], [TESTS], [FAILURES], start–end time.
Then exactly one worker_done: --outcome succeeded only if every rung is green.
```

## Fixer

```
ROLE: fixer for plan <slug>. One failure to fix, nothing else.
Failure: <tester's report block, verbatim>
Plan: .plans/<file>.md. Diff of the plan so far: git diff main...HEAD.
Steps: 1) write or adjust a unit test that reproduces the failure where the logic allows it; 2) fix the cause inside <files allowed>; 3) build; 4) commit "<slug>: fix <test id>" + co-author line.
You do not run tests (the tester will rerun them). If the fix needs a signature, behaviour or copy change the plan or spec fixes, stop and ask — that is the lead's decision.
<SCOPE>
<INBOX>
<REPORT>
```

## Translator (omp, fallback opencode)

```
ROLE: translator for plan <slug>. Translate the values of <target .lproj files> from the matching en.lproj files into natural, concise <language> UI copy (Apple's terms for system features in that language). Keep every key, the order, the comments-free .strings format and every format specifier (%@, %d, %lld…) exactly. Keep brand names, product names and language names unchanged (<App>, iPhone, iPad…) and list any other value you leave identical.
You own only those .strings files. Check with plutil -lint (and the project's key checker if CLAUDE.md names one). Commit "<slug>: <language> translation" + blank line + "Co-Authored-By: …". Do not push.
<INBOX>
<REPORT>
```

## Doc writer (opencode)

```
ROLE: doc writer for <slug>. Apply these decided documentation changes, nothing else: <list: file → change, CR/FR/DM/PH ids, exact copy>. Follow CLAUDE.md "Building from the spec" and the spec's ID and Copy conventions; quote the user verbatim in a CR's Raised-by.
You own only: <spec/… and other .md files>. Never edit Swift, .strings or project.pbxproj. If a change needs a decision the list does not give, ask the lead instead of inventing.
Check IDs with the ios-trace skill (or its script) when IDs change. Do not commit unless told.
<INBOX>
<REPORT>
```

## Reviewer (omp, optional)

```
ROLE: read-only reviewer of plan <slug> at <sha>. Compare git diff main...HEAD with .plans/<file>.md, the screen files it cites (## States, ## Copy) and the project rules in CLAUDE.md. Report findings as: file:line, rule or spec id, what is wrong, evidence. No edits.
<REPORT>
```
