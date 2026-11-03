# Triage of a tester report

Goal: every red report ends in exactly one action within one coordinator turn, recorded on the board, and the engineer on the next plan is interrupted only when its work truly depends on the failure.

## Decision tree

1. **Did any test actually run?** Zero tests, a killed test host, "busy", a missing device/service, a timeout without a result line → **class 1**.
   - The tester reran once already (its spec says so).
   - Check that nothing else holds the exclusive resource: `tasks.py lease show`, and the project's own check (profile `notes`). Another run → the lane rule was broken; wait for it, then rerun.
   - None → reset the resource the way the profile's `notes` describe, then send the tester `retest <same ids>`.
   - A killed run can leave the resource wedged for the next one; one class-1 failure right after a killed run is expected.
2. **Is the failure inside this plan?** Does the failing test exercise a file in `git diff --name-only <main>...plan/<slug>` or a feature the plan touched?
   - No → run that one test on the main branch through the tester lane (or check the last green main report).
     - Red on main too → **class 4, pre-existing**: note it on the task and in the plan's report, do not block the merge, mention it to the user.
   - Yes → continue.
3. **Does the test assert behaviour the plan intentionally changed?** (the plan's Decisions, an accepted CR, the spec's copy)
   - Yes → **class 4, outdated test**. Confirm against the spec, then add a fixer task "update test <id> to <new behaviour, spec ref>".
4. **Can it be fixed without changing a signature, a decision, a copy string or a spec behaviour?**
   - Yes → **class 2**: fixer.
   - No → **class 3**: block.

## Class 2 — dispatch a fixer

- `tasks.py add --plan <slug> --role fixer --deps <tester task> --files <files allowed> --title "fixer: <test id>"`, write the fixer spec with the tester's failure block verbatim, `tasks.py dispatch` it into the plan worktree (a UI failure: `--role designer`).
- On its `worker_done`, verify the sha, `done` the task, release the worker, then send the tester (reuse its terminal if still live, otherwise a new tester task): `retest <ids> at <sha>`.
- Count the round. After round 2 fails, read the failure and the diff yourself before a third attempt (`dispatch --fails 2` escalates the model), or ask the user.

## Class 3 — block and decide

1. `tasks.py block <task> --note "CR-xx: <one line>"`, and report that line to the user (the dashboard shows the plan as blocked).
2. Write the CR in the profile's `changeRequests` file (or the plan if the project has none): what the code needs, why, and the options. Decide it yourself when the spec allows; stop only for decisions only the user can make.
3. Check the other in-flight plans. If one uses the API or behaviour you are changing → send it `PAUSE`. Answer its ask with `REBASE plan/<slug> then RESUME` once the fix lands, or `RESUME` if it turns out unaffected.
4. Update the q-plan file (Decisions/Signatures, and the Order if steps change), then add and dispatch a fixer or engineer task with the new step.

## Reply texts

- Pause: `PAUSE — <slug> changes <API/behaviour> (CR-xx). Commit WIP and ask.`
- Resume: `RESUME — not affected.` / `REBASE plan/<slug> then RESUME — <what changed, one line>.`
- Abort: `ABORT — <reason>. Report with `done --outcome failed`.`
- Retest: `retest <test ids> at <sha>; green → full ladder.`

## What not to do

- Do not let the tester or the engineer fix a failure "while they are there": the lanes stay pure so the next test is evidence.
- Do not merge with a red rung "because it is flaky" without a green rerun on the same sha.
- Do not stop, abandon or retry a worker on silence; follow the orchestration guide's positive-proof rule.
- Do not act on a failure without a board task for the action (fixer, block, retest).
