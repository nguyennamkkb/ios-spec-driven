# 02 — UI with Jetpack Compose

## Table of contents
1. Screen structure
2. State in Compose
3. Side effects
4. Stability & recomposition
5. Lists
6. Forms & input
7. Adaptive UI (large screens, foldables)
8. Design system
9. Theme, dark mode, dynamic color
10. Animation
11. Interop with View
12. Preview
13. Common Compose errors

---

## 1. Screen structure

```kotlin
@Composable
fun BookingRoute(
    onBack: () -> Unit,
    onOpenPayment: (String) -> Unit,
    viewModel: BookingViewModel = hiltViewModel(),
) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()
    BookingScreen(state = state, onAction = viewModel::onAction, onBack = onBack)
}

@Composable
internal fun BookingScreen(
    state: BookingUiState,
    onAction: (BookingAction) -> Unit,
    onBack: () -> Unit,
    modifier: Modifier = Modifier,
) { }
```

Rules:
- `Route` is public; `Screen` is `internal` and has a `@Preview`.
- Every composable takes `modifier: Modifier = Modifier` as the first optional parameter and applies it to the root element.
- Parameter order: state first, then lambdas, then modifier, then the `content` slot.
- Name lambdas after the event: `onSelectDate`, not `onClick2`.

## 2. State in Compose

| Type | Use for |
|---|---|
| `remember { mutableStateOf() }` | Temporary UI state, lost when leaving the composition |
| `rememberSaveable` | Survives rotation/process death (small values) |
| State holder class (`rememberXxxState()`) | Complex UI logic that isn't business logic (e.g. bottom sheet state + scroll) |
| ViewModel | Screen state, business logic, survives configuration changes |

Hoisting: lift state to the lowest common ancestor that needs to read or write it. Don't lift everything into the ViewModel; open/closed state of a menu usually belongs to the UI.

Use `derivedStateOf` when the derived state changes less often than its source:
```kotlin
val showScrollToTop by remember { derivedStateOf { listState.firstVisibleItemIndex > 5 } }
```

## 3. Side effects

| API | When to use |
|---|---|
| `LaunchedEffect(key)` | Run a suspend block when the key changes (navigate on state, animate) |
| `rememberCoroutineScope()` | Launch a coroutine from a callback (onClick → scroll) |
| `DisposableEffect(key)` | Register/unregister a listener (lifecycle observer, sensor) |
| `rememberUpdatedState` | A long-running effect that needs the latest lambda |
| `SideEffect` | Sync Compose state to a non-Compose object after each successful recomposition |
| `produceState` | Convert a non-Flow source into State |
| `LifecycleResumeEffect`/`LifecycleStartEffect` | Do something when the screen resumes/starts |

Mistake: calling APIs, logging analytics, or `viewModel.load()` directly in a composable body → it reruns on every recomposition. Initial data loading belongs in the ViewModel (`init` or `stateIn`).

## 4. Stability & recomposition

- Kotlin 2.x enables **strong skipping** by default: composables can skip even with unstable parameters (compared by `===`). Still prefer immutable types so `equals` comparison works correctly.
- Use `kotlinx.collections.immutable` (`ImmutableList`) for lists in UiState, or a stability config file (`compose_compiler_config.conf`) to mark classes from modules without the Compose compiler (e.g. `core:model`).
- Read state as late as possible:
  ```kotlin
  Modifier.offset { IntOffset(0, scrollState.value / 2) }
  Modifier.offset(y = (scrollState.value / 2).dp)
  ```
  The first form only re-runs layout/draw when scroll changes; the second recomposes on every scroll.
- Stable method references (`viewModel::onAction`) work well when the ViewModel is stable.
- Investigate with Layout Inspector (recomposition counts) and Compose compiler reports.

## 5. Lists

```kotlin
LazyColumn(state = listState, contentPadding = PaddingValues(16.dp)) {
    items(items = state.items, key = { it.id }, contentType = { it.type }) { item ->
        ItemRow(item, onClick = { onAction(Open(item.id)) }, modifier = Modifier.animateItem())
    }
}
```
- Always provide a stable `key` (ID), and `contentType` when there are multiple item types.
- Don't nest a `LazyColumn` inside a `Column(verticalScroll)`.
- Large server-side lists: Paging 3 (`collectAsLazyPagingItems`); see 03.
- Empty, error, and load-more states are separate list items, not replacements for the whole screen.

## 6. Forms & input

- `TextField` state: use `TextFieldState` (new API, `rememberTextFieldState`) or keep the string in the ViewModel; don't keep both.
- Validate when the user leaves a field or on submit; don't validate harshly on every first character.
- `KeyboardOptions(imeAction = ImeAction.Next)` + `keyboardActions` to move between fields; use `autofill` semantics for email/password (Credential Manager for sign-in).
- Disable the submit button while `isSubmitting`; prevent double submission in the ViewModel (ignore the call if one is already running).
- Long forms: save drafts via `SavedStateHandle`.
- Use `imePadding()`/`WindowInsets` so the keyboard doesn't cover buttons. Edge-to-edge is the default from target API 35: handle `WindowInsets` for system bars.

## 7. Adaptive UI

From target API 37 (Android 17), apps **cannot opt out** of resizability/orientation on large screens. Design adaptively from the start.

- Get `currentWindowAdaptiveInfo().windowSizeClass`; split into Compact / Medium / Expanded.
- Material 3 adaptive: `NavigationSuiteScaffold` (bottom bar ↔ rail ↔ drawer automatically), `ListDetailPaneScaffold`, `SupportingPaneScaffold`.
- Don't rely on orientation; rely on window size.
- Limit the readable content width (~600-840dp) on large screens.
- Test with the "Resizable" emulator and in multi-window mode.

## 8. Design system

`core:designsystem` contains:
- `AppTheme` (colors, typography, shape, spacing through `CompositionLocal` if custom tokens are needed).
- Material-wrapping components: `AppButton`, `AppTextField`, `AppTopBar`, `LoadingState`, `ErrorState`, `EmptyState`.
- Centralized icons (`AppIcons`).
- Screenshot tests for every component.

Feature modules don't use hardcoded colors and don't call `MaterialTheme.colorScheme.primary` directly for business meaning. Use semantically named tokens if the design provides them.

## 9. Theme, dark mode, dynamic color

- Support dark mode from the start; it is expensive to add later.
- Dynamic color (Android 12+) is optional. If the brand is strong, turn it off or use it for only part of the UI.
- Call `enableEdgeToEdge()` in the Activity.

## 10. Animation

- `AnimatedVisibility`, `AnimatedContent`, `animate*AsState`, `Modifier.animateItem()`.
- Shared element transitions (`SharedTransitionLayout`) for list → detail transitions; integrate with Nav3.
- Respect reduced-motion settings for large animations.

## 11. Interop with View
- Compose in View: `ComposeView` + `setViewCompositionStrategy(DisposeOnViewTreeLifecycleDestroyed)` in a Fragment.
- View in Compose: `AndroidView(factory = { ... }, update = { ... })` for MapView, WebView, ad SDKs.

## 12. Preview
- Preview each state: Loading, Success, Empty, Error, dark mode, large font scale.
- Use `@PreviewParameter` to generate multiple states; share fake data in `core:testing` or `ui-preview`.
- Previews are the source for screenshot tests (Roborazzi can scan previews).

## 13. Common errors

| Symptom | Cause | Fix |
|---|---|---|
| Screen reloads on rotation | Loading called from a composable / ViewModel recreated | Load in the ViewModel, use `hiltViewModel()` |
| List items jump to wrong places | Missing `key` | Add an ID key |
| Janky scrolling | Reading scroll state during composition; large images not resized | Lambda modifiers; Coil with size |
| Snackbar shows twice | Event kept as state and never consumed | Call `onMessageShown()` after showing |
| Keyboard covers a button | Missing inset | `imePadding()` |
| Text breaks with large font | Fixed height | `heightIn(min=)` instead of fixed height |
