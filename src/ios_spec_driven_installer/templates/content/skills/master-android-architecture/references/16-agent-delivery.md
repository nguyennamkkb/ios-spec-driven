# 16 — Delivering Android Work to AI Agents / Multiple Workers

Use when a lead (human or agent) splits work among multiple coding agents running in parallel on one Android repo. Drawn from restructuring navigation across 10 modules with multiple workers.

## 1. Gradle cannot handle parallel builds on the same checkout
- 🔴 Multiple agents running `./gradlew` at the same time in **one** directory → caches corrupted (`Storage ... already registered`, spurious `Unresolved reference`, KSP/Room generating half-written code) → agents report false failures or "fix" correct code.
- ✅ Each agent builds in its own worktree; **or** only one agent may build at a time (lease/lock), other agents only edit code.
- When strange errors appear after parallel builds: stop everything, run `./gradlew --stop`, delete `build/` for the affected modules, and build once more before trusting any report.

## 2. Choose the model by scope of impact, not by length of task
| Task | Model |
|---|---|
| Rename, move files, add strings, edit 1 file following a clear pattern | small/cheap |
| Screen within one feature, with spec + pattern | medium |
| Touches shared contracts (nav graph, design system, saved model, geometry), multiple modules | strong, or the lead does it |
The lead writes shared contracts **first** (a skeleton that builds green); workers only fill in the body within their own feature.

## 3. Worker specs must include a "must not" section
Beyond the goal and the files they may edit, state explicitly:
- Do not delete/reduce existing features (e.g. removing live preview to "simplify"). To remove → ask the lead.
- Do not create/switch branches, do not edit files outside the owned list, do not edit build files/version catalog.
- Do not add comments if the project forbids them; follow the repo's CLAUDE.md.
- Done criteria: a specific build command, specific tests that must be green, commit sha in the report.

## 4. Gate checks before merge
- Lead checks personally: `git log` shows the sha, read the diff, check against the "must not" list in §3.
- Run the unit tests of the touched modules and related smoke tests. Red tests = no merge, even if "probably due to the environment".
- UI/nav changes: run on the emulator per 15 §9 before telling the user it is done.
- A dedicated tester agent (holding the emulator exclusively) is better than having each worker run the emulator itself.

## 5. Keep the task board honest
- Task status reflects reality: if a worker fails due to cache, re-verify and then correct the status; do not leave `failed`/`blocked` hanging.
- Close the plan (archive, close the worktree) right after merge so the next session reading the board is not misled.

## 6. New rules apply to existing code too
When the user sets a new rule (e.g. banning comments): record it in CLAUDE.md + worker specs, **and** create a cleanup task for existing code or add a lint/detekt rule to catch it automatically. A rule that lives only in documentation will be violated.

## 7. Symptom-patch bugs
Sign: the same bug (e.g. sticker size) gets fixed in 3 places across 3 rounds. When fixing the same kind of bug a second time, stop: find the missing contract (15 §4), write it, then fix once for all.
