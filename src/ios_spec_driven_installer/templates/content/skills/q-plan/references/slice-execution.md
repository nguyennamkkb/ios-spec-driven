# Executing a plan slice with subagents

How an L3/L4 plan is implemented one slice at a time by a lead and two implementing agents. Proven on a shipped app over 15 slices.

## Roles

| Role | Owns | Never |
|---|---|---|
| **Lead** (the main session) | reading the slice, the skeleton, shared files (`AppContainer`, `AppRouter`, root view, launch gate), the spec and its change requests, integration, gates, commit | delegates the final diff review |
| **Logic agent** | models, services, repositories, ViewModels, unit tests (Swift Testing), each ViewModel's DEBUG `preview(...)` factory | touches views or assets |
| **UI agent** | views, feature `Components/`, shared design-system components, assets exported from Figma, `#Preview`s built only from the Logic agent's `preview(...)` factories | invents a value, a string or a state |

At most three agents run at once; when one is idle, follow up by message instead of spawning another. A third, read-only reviewer may compare the slice against the spec and the Figma nodes.

## Order inside a slice

1. **Lead reads** the slice, then the spec files it cites (FR/AC, data model, screen file with `## States` and `## Copy`) and the Figma nodes it names. The plan's Signatures and Decisions win over improvisation; anything left open is a decision to report, not to invent.
2. **Skeleton** with the real signatures (`fatalError("TODO q-plan")` bodies) → build green **before** anyone is spawned.
3. **Briefs**: each agent gets the exact list of files it owns, the agreed signatures, and the rules — no build, no test run, no formatter, no `project.pbxproj`, no comments, no invented values. No two agents edit the same file; a shared file belongs to the lead, the others call its agreed interface.
4. **Fill bodies** → build → tests.
5. **Lead integrates**: reads the whole diff, fixes the seams, compares every screen with its Figma frames and every string with `## Copy`, and reports deviations from the plan.
6. **Review findings are a gate, not a verdict**: reproduce each claim in the code before accepting it; fix real defects, record real spec conflicts as a change request, drop claims the spec contradicts.
7. **Done criteria** of the slice hold → the next slice starts.

## Spec upkeep is part of the slice

When the code needs behaviour the spec does not state, or Figma and the spec disagree, the lead records a change request in `spec/00-change-requests.md` with what the code does and why; the user accepts or rejects it (spec conventions 10.2, 13.2). Then run `trace.py scan` until it has no errors.

## Gates

- Build and test only through the `xcodebuild-runner` skill; one build at a time (`[STATUS] BUSY` → wait and retry, never kill the other job).
- Routine verification is build + unit tests. UI tests run only for the screens the slice touched, one `--only-testing <Target>/<Class>/<test>` each; the whole UI bundle only after a large plan or when the user asks.
- A failing suite is reproduced test by test with `--only-testing` before the code is blamed.
- Editor (SourceKit) diagnostics are indexing noise; only the runner's result counts.
