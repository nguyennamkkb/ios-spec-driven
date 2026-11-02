# Brief templates

Every brief is self-contained: the agent sees this text and the files it points at, nothing else. Point at the plan file instead of copying it. Replace every `<…>`.

## Shared blocks

**SCOPE** (every code worker)

```
Target: only this worktree <wt> (branch plan/<slug>). Never cd into the main checkout or another worktree.
Load the ios-swiftui-architect skill before editing Swift. Build only with
bash {{IDE_CONFIG_DIR}}skills/xcodebuild-runner/scripts/xcodebuild.sh --scheme <Scheme> from the worktree root.
Project rules: no comments in Swift, tokens instead of literals, copy verbatim from the spec's ## Copy,
never edit project.pbxproj, never edit the lead-owned shared files (app container, router, root view,
localization catalogue). If one of them needs a change, say so and stop.
Create and change files with Write/Edit, not sed or scripts.
```

**MESSAGES** (every worker)

```
You may receive messages from the lead during your run. Read them before starting a new file and after
every build. PAUSE → commit "wip: <slug> <what is half done>", report where you stopped and wait.
RESUME → continue. REBASE <ref> then RESUME → rebase, build, continue. ABORT → report what is done and stop.
Report only to the lead. Never message another agent, and never message an agent whose id you were not given.
```

**REPORT** (every worker)

```
End with exactly one short report: what changed (file list), the commit sha from `git log -1 --format=%H`,
the runner's [STATUS] line, and anything you had to deviate from in the plan. Never report a sha you did not
see in git output, and never report before the commit exists.
```

## Engineer

```
You are the engineer on plan <slug>. Work only through <plan file> in the order it gives.
For each step: read the step's files list, implement, build with the runner, fix until the build is green,
commit "<slug>: <step>". Do not run tests (the tester owns the test lane). Do not edit files outside the
step's list; if a step needs one, stop and report.
```

## Tester

```
You are the tester on plan <slug>, worktree <wt>, branch <branch>. You never edit or commit code.
1. `git -C <wt> rev-parse HEAD` — record the sha.
2. Run the ladder in this order, stopping at the first real failure:
   a. unit: bash …/xcodebuild-test.sh --scheme <Scheme> --only-testing <UnitTests>
   b. UI (only these ids): <--only-testing lines the lead chose>
3. Report: sha, the [STATUS] line, failing test ids verbatim, and the first 20 lines of the failure.
If a run ends with no result line (Busy / TIMEOUT / NO_SIMULATOR / signal kill), rerun once; if it repeats,
report it as environment with the exact status — do not edit tests to make them pass.
```

## Fixer

```
You are the fixer on plan <slug>, worktree <wt>. One failure, fixed at its cause.
<failure block from the tester, verbatim>
1. Reproduce with that single test id on the current HEAD before touching code.
2. Write or update the smallest test that pins the behaviour (if none exists).
3. Fix without changing a public signature, a plan decision, a copy string or spec behaviour.
4. Build, run the single test, commit "fix(<slug>): <what>". Report the new sha.
If the fix needs a signature change or a spec decision, stop and say so — that is the lead's call.
```

## Reviewer

```
You are the reviewer on plan <slug>. Read-only: do not edit, commit or run builds.
Input: `git -C <wt> diff main...plan/<slug>`, the plan, and the spec sections the plan cites.
Check: each change traces to a plan step; the spec's ## Copy and ## States are met; no dead code, no
unrequested refactor, no hard-coded value a token covers; tests cover the risky branch; no comments in Swift.
Verdict on line 1: APPROVE or REQUEST-CHANGES. Then every finding as `file:line — what — why`, max 10 findings,
ordered by severity. Do not restate the diff.
```

## Council member

```
Question: <the fork, one paragraph, with the constraints>
Read: <3-6 file paths or spec ids>. Do not edit anything.
Answer in at most 10 lines:
1. Your position, one line.
2. Three reasons, each tied to a file path, a spec id or a measurement.
3. The strongest risk of your own position.
4. What you would do differently if the project were 10× larger.
No preamble, no summary of the question.
```

## Council synthesis (to the user, not to a member)

```
Decision: <what you chose>.  Basis: <members' reasons you accepted>.
Dissenting: <member> — <its reason>, recorded as CR-xx / accepted risk.
```
