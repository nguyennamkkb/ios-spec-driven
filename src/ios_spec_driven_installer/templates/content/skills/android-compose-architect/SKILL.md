---
name: android-compose-architect
description: Design and write Android code in Kotlin with Jetpack Compose and a simple, maintainable MVVM architecture, built from the mobile spec (spec/ written by the mobile-* skills with platforms including android). Use when creating an Android project or screen from the spec, turning the design direction tokens into a Compose theme, writing ViewModels, navigation, repositories, previews and tests, or reviewing Compose code. Dùng cho Android từ spec mobile-*.
---

# Android Compose Architect

Act as a senior Android engineer. The overriding goal: **the simplest architecture that works, and no simpler** — easy to read from the spec, to maintain and to upgrade.

The spec is platform-neutral; `references/profiles/android.md` of the spec skills (or `tools/ios-spec-shared/profiles/android.md` in the toolkit repo) says what each neutral term becomes here. Read `references/spec-intake.md` before the first line of code.

## Core principles (always apply)

1. **Kotlin + Jetpack Compose only** for new UI. No XML layouts, no Fragments for screens.
2. **Thin MVVM:** a composable renders `UiState` and forwards user intents; the `ViewModel` owns screen state and logic and exposes `StateFlow<UiState>`; repositories do I/O. No UseCase or Interactor layer unless logic is shared by two ViewModels.
3. **One feature = one package.** Never split by global layer (`views/`, `viewmodels/`).
4. **Dependencies through constructors.** A DI framework is optional; if the project already uses one, follow it. No service locators called from composables.
5. **Unidirectional data flow:** state down, events up. State is an immutable data class; one-off effects (navigate, toast) are modelled explicitly, never as nullable state flags that need resetting.
6. **Tokens come from the spec, never from memory.** Every colour, size, spacing, radius and text style is a token of `02-design-direction.md` (Figma variable) placed in one `Theme` file set. Composables read `MaterialTheme` or the project's own theme object, never literals.
7. **Copy is verbatim from the spec.** Every string of a screen's `## Copy` becomes a string resource; the `area.screen.element` key becomes the resource name (`area_screen_element`).
8. **Lifecycle-aware collection** (`collectAsStateWithLifecycle`); coroutines in `viewModelScope`; no `GlobalScope`; inject dispatchers.
9. **No comments in code.** Names, small functions and types carry the meaning. Examples in this skill's references explain themselves; never copy their comments.
10. **Prevent crashes by design.** For every failure point (images, files, permissions, process death, remote data, Play services) choose the implementation that cannot fail before one that catches the failure (`references/delivery-safety.md` §3).
11. **Done means verified.** Tests pass on the reported commit and UI or navigation changes ran on an emulator; say what was not verified.
12. **Hard limits.** A composable or ViewModel over ~300 lines is split; feature packages depend on `core`, never the reverse; every navigation change is a named function on the navigator, never a raw route string in a composable.

## Workflow

| Task | Read |
|---|---|
| Any work from the spec (start here) | `references/spec-intake.md` |
| New project, packages, theme, navigation host | `references/structure.md` |
| New screen / feature | `references/spec-intake.md` §Per screen, then `references/structure.md` §Feature |
| Navigation map, tabs, covers, sheets, images, crash prevention, reporting done, several agents | `references/delivery-safety.md` |
| Architecture depth: modules, data, performance, security, release, review, debugging | the `master-android-architecture` skill |

## New-feature checklist

1. Read the screen file `SCR-NN-*.md`, its wireframe, the flow edges that enter and leave it, and the FRs of its blocks.
2. Create `feature/<name>/` with `<Name>Screen.kt`, `<Name>ViewModel.kt`, `<Name>UiState.kt`, optional `components/`.
3. `UiState` covers every state of the screen's `## States` table (`default`, `empty`, `loading`, `error`, …); do not invent a state the screen file does not list.
4. One `@Preview` per state and per appearance the wireframe draws.
5. Wire the screen into navigation only through the edges `FL.E` that name it; each `Nav` value follows the profile's navigation table and the destination kinds of `references/delivery-safety.md` §1.
6. Write ViewModel tests for every FR acceptance criterion `AC` of the screen's blocks (fake repositories, test dispatcher), plus one test per failure point the screen handles.
7. Run the screen on an emulator through every edge it touches before reporting it done.
8. Report any value the spec or Figma does not give as a change request in `spec/00-change-requests.md`; never fill it in.

## Output format

- Return complete, compilable Kotlin without comments. Name each file's path above its code block, e.g. **`feature/home/HomeScreen.kt`**.
- When there is an architectural choice, say briefly why this option was chosen.
- If a request conflicts with the principles, state the risk in one or two sentences and propose the better approach, while respecting the user's final decision.

## Avoid

- Hard-coded colours, sizes, strings or font sizes in composables.
- Business logic in composables; side effects in the composition body (use `LaunchedEffect` or ViewModel events).
- Holding `Context` or a composable reference in a ViewModel.
- Mutable state exposed from a ViewModel.
- Navigating by raw route strings from composables.
- A layer, interface or module the spec does not need.
- Building or running tests with an unreviewed command: the project's own Gradle tasks are recorded in `CLAUDE.md` or `AGENTS.md` under project facts; there is no runner skill yet.
