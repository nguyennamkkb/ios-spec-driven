# Triage of a tester report

Goal: every red report ends in exactly one action within one coordinator turn, and the engineer on the next plan is interrupted only when its work truly depends on the failure.

## Decision tree

1. **Did any test actually run?** `[TESTS] 0`, `signal kill`, `Busy … preflight checks`, `NO_SIMULATOR`, `TIMEOUT` without a result line → **class 1**.
   - The tester reran once already (its spec says so).
   - Check that no other `xcodebuild test` runs: `pgrep -fl "xcodebuild test"`. Another one → the lane rule was broken; wait for it, then rerun.
   - None → `xcrun simctl shutdown <udid> && xcrun simctl boot <udid>`, then send the tester `retest <same ids>`.
   - A killed run can leave the simulator wedged for the next one; one class-1 failure right after a killed run is expected.
2. **Is the failure inside this plan?** Does the failing test exercise a file in `git diff --name-only main...plan/<slug>` or a screen the plan touched?
   - No → run that one test on `main` through the tester lane (or check the last green `main` report).
     - Red on `main` too → **class 4, pre-existing**: note it in the plan's report, do not block the merge, mention it to the user.
   - Yes → continue.
3. **Does the test assert behaviour the plan intentionally changed?** (the plan's Decisions, an accepted CR, the screen's `## Copy`)
   - Yes → **class 4, outdated test**. Confirm against the spec, then send a fixer with "update test <id> to <new behaviour, spec ref>".
4. **Can it be fixed without changing a signature, a decision, a copy string or a spec behaviour?**
   - Yes → **class 2**: fixer.
   - No → **class 3**: block.

## Class 2 — dispatch a fixer

- Start a fresh fixer in the plan worktree with the fixer template and the tester's failure block verbatim.
- On its `worker_done`, verify the sha, release it, then send the tester (reuse its terminal if still live, otherwise start one): `retest <ids> at <sha>`.
- Count the round. After round 2 fails, read the failure and the diff yourself before a third attempt, or ask the user.

## Class 3 — block and decide

1. Set the plan's state to `blocked (CR-xx)` and report that line to the user.
2. Write the CR in `spec/00-change-requests.md`: what the code needs, why, and the options. Decide it yourself when the spec and Figma allow (memory: decide open questions and record them as CRs). Stop only for decisions only the user can make.
3. Check the other in-flight plans. If one uses the API or behaviour you are changing → send it `PAUSE`. Answer its ask with `REBASE plan/<slug> then RESUME` once the fix lands, or `RESUME` if it turns out unaffected.
4. Update the plan file (Decisions/Signatures), then dispatch a fixer or an engineer with the new step.

## Reply texts

- Pause: `PAUSE — <slug> changes <API/behaviour> (CR-xx). Commit WIP and ask.`
- Resume: `RESUME — not affected.` / `REBASE plan/<slug> then RESUME — <what changed, one line>.`
- Abort: `ABORT — <reason>. Send worker_done --outcome failed.`
- Retest: `retest <test ids> at <sha>; green → full ladder.`

## What not to do

- Do not let the tester or the engineer fix a failure "while they are there": the lanes stay pure so the next test is evidence.
- Do not merge with a red rung "because it is flaky" without a green rerun on the same sha.
- Do not stop, abandon or retry a worker on silence; follow the orchestration guide's positive-proof rule.
