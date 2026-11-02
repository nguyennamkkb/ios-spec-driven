# Triage of a tester report

One red report → exactly one action, in one orchestrator turn. The engineer on the next plan is only interrupted when its work truly depends on the failure.

## Decision tree

1. **Did a test actually run?** `[TESTS] 0`, `signal kill`, `Busy … preflight checks`, `NO_SIMULATOR`, `TIMEOUT` with no result line → **class 1**.
   - The tester already reran once (its brief says so).
   - Check the lane: `pgrep -fl "xcodebuild test"`. Anything running → the lane rule was broken; wait, then rerun.
   - Nothing running → `xcrun simctl shutdown <udid> && xcrun simctl boot <udid>`, then `send_agent_prompt` the tester: `retest <ids>`.
2. **Is the failure inside this plan?** Does the failing test exercise a file in `git -C <wt> diff --name-only main...plan/<slug>`, or a screen the plan touched?
   - No → run that one id on `main` through the test lane (or reuse the last green `main` report).
     - Red on `main` too → **class 4, pre-existing**: note it on the board task, do not block the merge, mention it in the report.
   - Yes → continue.
3. **Does the test assert behaviour the plan intentionally changed?** (plan decisions, an accepted CR, the screen's `## Copy`)
   - Yes → **class 4, outdated test**. Confirm against the spec, then a fixer: "update test <id> to <new behaviour, spec ref>".
4. **Can it be fixed without changing a signature, a decision, copy or a spec behaviour?**
   - Yes → **class 2** (fixer). No → **class 3** (block).

Also check the report itself before anything else: the sha in the report must equal `git -C <wt> rev-parse HEAD`, and the runner's `[STATUS]` line must be present. A green run on an older sha is a class-1 report, not evidence.

## Class 2 — dispatch a fixer

- Fresh fixer agent in the plan worktree, brief = fixer template + the tester's failure block verbatim + `git diff main...plan/<slug>`.
- On its callback: verify the sha (`git -C <wt> log -1 --format=%H`), then `send_agent_prompt` the tester `retest <ids> at <sha>` (reuse the tester agent if it is idle; it keeps context).
- Board: `review T-xxx --sha …` on the fixer task, then `done` or `fail`; the tester task goes back to `running`.
- Count the round. After round 2 red, read the failure and the diff yourself or ask the user — do not dispatch a third blind fix.

## Class 3 — block and decide

1. `board.py block T-xxx --note "CR-xx unanswered"`, tell the user in one line.
2. Record the change request in `spec/00-change-requests.md` (the doc-writer role types it, the decision is yours).
3. Revise the plan; if a parallel plan shares the affected API, send it `PAUSE: waiting on CR-xx` and resume it after the decision.

## Class 4 — note, do not block

Pre-existing failures and outdated tests are recorded on the board and in the report; they never hold the merge gate. An outdated test is only "outdated" when the spec says so — otherwise it is a defect.

## Environment habits

- One test runner per host; builds may run in parallel.
- A killed run can wedge the simulator for the next one: one class-1 failure right after a kill is expected, a second is not.
- `xcrun simctl list devices booted` before blaming the tester — the runner takes the first booted device, so a stray second simulator changes what gets tested.
