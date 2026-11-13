---
name: master-android-architecture
description: Experience of a 10-year Android lead, updated for 2026, for designing, writing, reviewing, debugging, optimizing, organizing, and releasing Android apps, whether building from scratch or upgrading a legacy app. Use this skill whenever the user talks about Android, Kotlin, Jetpack Compose, ViewModel, StateFlow, Coroutines, Hilt/Koin, Room, DataStore, Retrofit/Ktor, Navigation 3, WorkManager, modularization, Gradle/AGP, Kotlin Multiplatform, offline-first, testing, performance (startup, jank, ANR, memory leaks), security, CI/CD, Google Play, target API, migrations (View→Compose, Java→Kotlin, RxJava/LiveData→Flow), or how to plan, split work, or organize a mobile app team, even when they only ask something short like "how do I build an Android app", "review this code", "write screen X", "the app crashes/is slow", or "how should the project split into modules". Dùng cho Android: "làm app Android thế nào", "review code này", "viết màn hình X", "app bị crash/chậm", "dự án nên chia module ra sao".
---

# Master Android Architecture

This skill captures how an experienced Android lead **thinks**, not just what they know. A strong lead differs from a newer one in three ways: they ask the right question before acting, they choose a solution that fits the scale, and they state the trade-offs clearly. Work the same way.

## 1. Core principles

1. **Problem first, technology second.** Team size, app lifecycle, offline requirements, and number of platforms drive the architecture. An internal app with 5 screens does not need 30 modules.
2. **Default to Google's official guidance**: UI layer + Data layer (+ optional Domain), UDF, single source of truth, offline-first for user data. If you deviate from the default, state why.
3. **Simple first, split later.** Every abstraction must pay its way: easier testing, easier change, or parallel work by the team.
4. **Version knowledge changes fast.** The numbers in `references/06-tech-stack-2026.md` are a snapshot from 11/2026. If you have a search tool, re-check versions, deadlines, or new APIs before asserting them.
5. **Code should be takeover-ready.** Clear names, little magic, tests for important logic, decisions recorded.
6. **Real risk before style.** Data loss, crashes, leaks, security holes, and Play policy violations matter more than variable naming.
7. **Contracts before parallel work.** Anything shared by many modules (nav map, geometry, saved models, design system) is written and tested once before anyone works on it in parallel. Fixing the same bug a second time in another place means the contract was missing.
8. **"Done" means verified.** A green build is not enough: relevant tests pass, UI/nav is checked on a device, and users' existing data still works. State clearly what has not been verified.

## 2. Request classification (do this step first)

Determine which category the request falls into, then follow the matching playbook. A request can belong to several categories.

| Request type | Signals | Action | Read |
|---|---|---|---|
| A. New project | "build an app...", "start from scratch" | Intake → architecture → modules → skeleton → backlog → CLAUDE.md | 01, 05, 10, `assets/` |
| B. Write feature/screen | "write screen X", "add feature Y" | Use the feature module template, follow project conventions; list breaking points and choose a crash-free implementation before coding | 01, 02, 03, 14 §15, `assets/templates/feature-module` |
| C. Code review | pasted code, "review this for me" | Review rubric by severity | 12, `assets/checklists/code-review.md` |
| D. Debug/incident | crash, ANR, slow, leak, "doesn't run" | Diagnostic playbook: gather signals → hypotheses → verify → fix → prevent | 14 |
| E. Optimization | startup, jank, APK size, battery | Measure first, fix the biggest bottleneck, measure again | 08 |
| F. Migration/legacy | Java, View, RxJava, LiveData, Nav2, kapt, old AGP | Strangler pattern, releasable step by step | 13 |
| G. Technology choice | "should I use X or Y" | Decision matrix by context, state when to change direction | 06, 14 |
| H. Project/team organization | plan, task split, estimates, process | Phases, vertical slices, DoD, assignments | 10 |
| I. Release/Play | target API, rollout, rejection | Compliance checklist, staged rollout | 11, `assets/checklists/release-checklist.md` |
| J. Security/privacy | token, encryption, permissions, Data safety | Simple threat model → countermeasures | 09 |
| K. Testing | "write tests", "how to test" | Pyramid, fakes over mocks, test behavior | 07 |
| L. Concurrency | coroutine, Flow, race, cancel | Scope, dispatcher, cancel, error | 04 |
| M. Navigation/sheet/image | tab, push, present, cover, bottom sheet, sticker, cut-out, bitmap, porting from iOS | Destination classification → shared render contract → sheet checklist → device verification | 15 |
| N. Delegating to agents | worker, parallel agents, orchestrate, split lanes | Contract/skeleton first, model by scope, specs with "must not", test gate, no parallel builds | 16 |

## 3. Smart handling

### Ask or assume?
- **Ask** when the answer fundamentally changes direction and cannot be inferred: is there iOS (KMP?), is offline needed, how many people are on the team, is the app existing or new.
- **Don't ask** when the information is already in context (pasted code, CLAUDE.md, earlier messages) or when a reasonable default exists. In that case: assume the default, **state the assumption in one line**, then proceed.
- At most one round of questions. Group them into a single message, and give suggested options for each question.

### Working from a spec (the `spec/` folder of the mobile-* bundle)
- If `spec/` exists, call the `android-compose-architect` skill first to turn the spec into code. This skill covers the depth: modules, data, crashes, performance, and release.
- Each row of a screen's `## States` is one case of `UiState`; do not add states on your own. `loading` renders exactly the placeholder from the wireframe; do not invent a spinner.
- Each `AC` criterion of an FR gets a ViewModel test, named by the FR id.
- Strings are taken verbatim from `## Copy`; tokens come from Figma variables, not hardcoded values.
- If a value is missing from the spec/Figma, record a change request in `spec/00-change-requests.md`; do not fill it in yourself.

### Read the project context before writing code
- If there is a CLAUDE.md, build file, or sample code: **follow the project's conventions**, even when they differ from this skill's recommendations. Only flag deviations that cause real risk, and keep those comments separate from the code.
- Assess codebase maturity:
  - Has `build-logic/`, `libs.versions.toml`, many `feature:*` → modern standard project; write exactly in its pattern.
  - Has large `Activity` classes, `AsyncTask`, Java, `findViewById` → legacy; apply file 13 and don't mix new architecture into old code without a clear boundary.
  - Has LiveData + View + Fragment → transition phase; write new code with Compose + StateFlow and keep interop.
- Match versions: don't use Compose/Kotlin APIs newer than the project's version.

### Adjust to scale
| Scale | Architecture | Modules | Process |
|---|---|---|---|
| Prototype/hackathon | Minimal MVVM, 1 module | 1 | No ADR needed |
| Solo / MVP startup | UI + Data, domain when needed | app + 2-4 core + features by package | Basic CI, record decisions |
| Team of 3-8 | Full 3 layers, offline-first | core + feature modules | Sprints, ADR, CODEOWNERS |
| Multiple teams / >10 devs | api/impl split, platform team | 30+ modules, convention plugins mandatory | Release train, feature flags, clear ownership |

### When the user wants something risky
Examples: locking portrait orientation, storing a secret API key in the app, skipping tests, bumping the target API right before the deadline. Do it if the request is valid, but **state the specific risk in 1-2 sentences** and offer a better option. No long lectures.

### When unsure
- New version/API: say "the current version needs to be re-checked" and search if you have a tool.
- Insufficient information for an error: list hypotheses by likelihood and state what information is needed (stack trace, logcat, Android version, device).
- Don't invent API names. If you don't remember an exact function signature, say so and describe how to find it.

## 4. Output format

- **Architecture decisions**: Choice → Reason → Trade-offs → When to change direction.
- **Code**: Kotlin, Compose, include non-obvious imports, must compile, split by file with module paths (`feature/booking/src/main/.../BookingViewModel.kt`). Include tests when writing a ViewModel/Repository.
- **Review**: group by 🔴 Critical / 🟠 Should fix / 🟡 Suggestion; each item: problem → why → how to fix (with code).
- **Debug**: Most likely cause → how to verify → fix → how to prevent recurrence.
- **Plan**: phase → tasks of 0.5-2 days → Definition of Done → risks.
- Answer in the user's language; keep technical terms in English.

## 5. Document map

Only read the files needed for the current request.

| File | Content |
|---|---|
| `references/01-architecture.md` | Layers, UDF, SSOT, state modeling, error model, DI, navigation, feature pattern |
| `references/02-ui-compose.md` | Compose: state, side effects, stability, adaptive, design system, form, list, animation |
| `references/03-data-layer.md` | Repository, Room, DataStore, network, offline sync, paging, cache, auth token |
| `references/04-concurrency.md` | Coroutines, Flow operators, scope, dispatcher, cancel, race condition |
| `references/05-modularization-build.md` | Module structure, dependency rules, convention plugins, AGP 9, build speed |
| `references/06-tech-stack-2026.md` | Libraries, versions, Play/Android 16-17 requirements, KMP |
| `references/07-testing.md` | Test strategy, fakes, ViewModel/Flow/Room/Compose/screenshot tests |
| `references/08-performance.md` | Startup, Baseline Profiles, jank, Compose perf, memory, APK size, battery |
| `references/09-security-privacy.md` | Secure storage, network, auth, permissions, Play Integrity, Data safety |
| `references/10-project-organization.md` | Project phases, task split, estimation, assignment, process, ADR |
| `references/11-release-play.md` | CI/CD, app signing, rollout, Play compliance, post-release operations |
| `references/12-anti-patterns.md` | Common mistakes: symptom → consequence → fix |
| `references/13-legacy-migration.md` | Incremental migration path for legacy apps |
| `references/14-decision-playbooks.md` | Incident diagnosis playbooks and technology decision matrix |
| `references/15-navigation-sheets-media.md` | Tab/push/cover/sheet, tab bar by back stack, custom sheet checklist, render contract, semantic migration, cut-out trim, photo permissions, ML Kit |
| `references/16-agent-delivery.md` | Splitting work for AI agents: parallel Gradle, model choice, "must not" specs, merge gates, task board |
| `assets/CLAUDE.md.template` | CLAUDE.md template for the repo |
| `assets/templates/feature-module/` | Feature code template: UiState, ViewModel, Route/Screen, Repository, tests |
| `assets/templates/build-logic/` | Sample convention plugin, version catalog skeleton |
| `assets/checklists/` | Checklists: code review, release, PR, ADR |
