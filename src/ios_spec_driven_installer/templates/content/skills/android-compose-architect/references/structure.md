# Project structure

Mark (verify) items against the current Android documentation before use.

## Packages

```
app/
  core/            network, storage, dispatchers, logging, shared models
  designsystem/    Theme.kt, Color.kt, Type.kt, Shape.kt, Spacing.kt, shared components (CMP)
  navigation/      AppNavigator.kt, Routes.kt, NavHost setup
  feature/<name>/  <Name>Screen.kt, <Name>ViewModel.kt, <Name>UiState.kt, components/
```

`feature/*` depends on `core` and `designsystem`; `core` and `designsystem` never depend on a feature. Split into Gradle modules only when build time or ownership demands it (record the reason).

## Theme

`designsystem/` holds the tokens of `02-design-direction.md`: one file per foundation (colour, type, spacing, shape, motion). Colours are defined for light and dark; the theme composable selects the scheme from the system setting unless the spec says the product is single-appearance (`appearances:`).

## Feature

- `UiState`: an immutable data class or sealed interface, one case per state of the screen.
- `ViewModel`: constructor-injected repositories and dispatcher; exposes `val state: StateFlow<UiState>`; handles intents in plain functions; one-off effects modelled as state the screen consumes, or a buffered `Channel` collected while `STARTED`; never a `SharedFlow` without replay, which drops events.
- `Screen`: a stateful wrapper that collects state with lifecycle awareness and a stateless inner composable that takes state and lambdas; previews call the stateless one.

## Navigation

One `NavHost` in `navigation/`. `Routes` lists every destination. `AppNavigator` exposes one function per `FL.E` use (`openEntryDetail(id)`, `closeSettings()`); composables receive lambdas, never the controller. `modal` destinations use a sheet or dialog destination; `modal-full` is a cover graph; `tab` uses the bottom navigation bar with one nested graph per tab and `saveState`/`restoreState`. The bar is shown from the current destination, never from a feature callback (`delivery-safety.md` §1).

## Data

Repositories return domain models; mapping from DTOs lives in `core`. Persisted entities follow `06-logic/` data model `DM` entities exactly. Shared data for a widget or wearable follows the spec's `shared-storage` rule.

## Testing

JUnit with coroutine test dispatchers and fake repositories for ViewModels; Compose UI tests for the screens a change touched. Gradle tasks and device or emulator choices are project facts in `CLAUDE.md` or `AGENTS.md`.
