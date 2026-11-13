# Delivery safety: navigation, sheets, crashes, data, verification

Lessons from porting an iOS photo-editing app to Android. Read before wiring navigation, writing a bottom sheet, handling images, or reporting a change as done. Deeper material lives in the `master-android-architecture` skill (`references/14`, `15`, `16`).

## 1. Classify every destination before writing the NavHost

| Kind | Use for | Android | Back | Bottom bar |
|---|---|---|---|---|
| Tab root | peer entry points | one nested graph per tab, `saveState`/`restoreState` | leaves the app or returns to the first tab | shown |
| Push | going deeper in the same context | `composable` inside the tab's graph, horizontal slide | pop | hidden by default |
| Cover | a task flow with a start and an end (create, edit, export) | its own graph, slides up, close button at its root | close or back pops the whole flow | hidden |
| Sheet | a short choice that returns to the same context | `dialog` destination or `ModalBottomSheet` | dismiss | as the screen below |

- The spec's `modal-full` and iOS `fullScreenCover` map to **cover**, not to a push.
- A screen's sub-mode (multi-select, detail page) is a row of this table too: decide whether it is internal state or its own route.
- Show the bottom bar when the current back-stack destination is a tab root. Do not let a feature report bar visibility through a callback.
- Bottom actions sit above `WindowInsets.navigationBars` plus the bar height while the bar is visible. Check gesture and three-button navigation.

## 2. Custom bottom sheet checklist

Prefer Material 3 `ModalBottomSheet`. A custom sheet must have:
- [ ] enter and exit animation from the measured height (`onSizeChanged`), never a constant offset;
- [ ] drag-to-dismiss connected to the content's nested scroll;
- [ ] predictive back (`PredictiveBackHandler`) and an animated dismiss on back;
- [ ] `imePadding()` for any text field inside;
- [ ] TalkBack: the scrim has a labelled dismiss action, the sheet has a `paneTitle`;
- [ ] one background owner: the frame paints it, the content does not;
- [ ] state that survives rotation and process death;
- [ ] screenshot tests: open, long content, dark, font scale 1.5.

## 3. Choose the implementation that cannot crash

Order of preference for each failure point:
1. Impossible by type: sealed types, non-null models, typed routes, error states in `UiState`.
2. Impossible by structure: Photo Picker instead of a storage permission, WorkManager instead of a background-started foreground service, `SavedStateHandle` holding ids only.
3. Check before use: module or permission availability, size limits, free space.
4. Catch typed errors at I/O boundaries only (`IOException`, `SecurityException`, ML Kit errors), map them to a domain error, show the error state. Never catch `Exception` broadly; always rethrow `CancellationException`.

| Failure point | Safe choice |
|---|---|
| Decoding user images | Coil or `ImageDecoder` with a target size, on an injected background dispatcher, capped long edge |
| Many bitmaps on a canvas | keep canvas-sized copies; render exports one at a time at full size |
| A user file or `content://` URI disappears | copy into app storage at import; render a placeholder when opening fails |
| Double navigation | typed routes, `launchSingleTop`, navigate only while `RESUMED` |
| Saved state and arguments | ids only; load data from the repository |
| Remote JSON | defaults for fields, skip bad items instead of failing the list, bundled fallback |
| On-device ML that needs Play services | check availability, show download state, hide the feature without it |
| Saving to MediaStore | `IS_PENDING` write and clean up on failure |
| Release build | build a minified release early; test the DI graph in a unit test |

A global `try/catch` or a default uncaught-exception handler hides crashes; it does not prevent them.

## 4. One render contract for every surface

When one object is drawn in several places (editor, preview, export, wallpaper, widget), one pure function in `core` gives its frame, and hit-testing and the selection outline use the same frame. Write and test that contract before the work is split between people or agents. Fixing the same bug in a second place means the contract is missing.

## 5. Changing what saved data means is a migration

Changing how a persisted field is read (scale base, unit, origin) without a version and a migration changes the user's existing work. Add a version to the stored model, migrate, and test with a fixture from the old version. A review asks: does data saved before this change still look the same?

## 6. Images and cut-outs

- Model image sources as a sealed type (`Remote`, `LocalFile`, `ContentUri`, `Bundled`); rewrite URLs only for `Remote`.
- Trim transparent margins once at creation, by the largest connected component or ignoring tiny islands; never scan pixels on every display.
- A Coil `Transformation` has a stable `cacheKey`.

## 7. Done means verified

A green build is not done. A change is done when:
- the unit tests of every touched module pass on the reported commit;
- UI or navigation changes were exercised on an emulator through every destination they touch, with system back, rotation, dark mode, large font and "Don't keep activities";
- the report lists what was not verified.

## 8. Several agents on one repository

- Never run Gradle from two agents in one checkout: caches corrupt and produce false errors. Give each agent its own worktree or a build lock.
- Shared contracts (navigation map, geometry, persisted models, design system) are written by the lead first; workers fill feature bodies.
- A worker spec states what must not happen: no removed behaviour, no new branches, no edits outside owned files.
