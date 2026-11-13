# 15 — Navigation Structure, Sheets, Images & Bitmaps

Drawn from real bugs when porting an iOS photo-editing app to Android. Use when building the tab/push/cover/sheet structure, writing a custom bottom sheet, or building the image pipeline (stickers, cut-outs, re-rendering across multiple surfaces).

## Table of Contents
1. Classify navigation destinations before coding
2. Tab bar: derive from back stack, do not let features report it
3. Custom sheet: mandatory checklist
4. Shared render contract for all surfaces
5. Changing the meaning of saved data = migration
6. Transparent edge trimming & cut-out images
7. Image paths: classify the scheme before transforming
8. Image permissions & on-device ML
9. Device verification

## 1. Classify navigation destinations before coding
List every screen in the spec into **one table** before writing the NavHost, then split them into 4 types:

| Type | Use when | Android | Back | Tab bar |
|---|---|---|---|---|
| Tab root | peer entry points | nested graph per tab, `saveState/restoreState` | exit app / back to first tab | shown |
| Push | drilling deeper within the same context | `composable` inside the tab's graph, horizontal slide | pop | hidden (default) |
| Cover | task flow with a start/end point (create, edit, export) | separate graph, slides up, X button at root | X/back closes the whole flow (`popUpTo` the cover root) | hidden |
| Sheet | short choice, returns to the previous context | `dialog` destination or `ModalBottomSheet` | closes the sheet | kept as the screen below |

- iOS `push`/`present`/`sheet` **do not map 1-to-1** to Android. Record the mapping table in the spec/CLAUDE.md so everyone (and agents) share it.
- A screen's sub-modes (multi-select, detail page) are also a row in the table: is it internal state or a separate route? If undecided, hacks for showing/hiding will emerge.

## 2. Tab bar: derive from back stack, do not let features report it
- 🟠 Feature calls `onTabBarVisibleChange(Boolean)` → attaches the feature to the `:app` chrome; easy to forget to reset on process death or on pop.
- ✅ Show the tab bar when `currentBackStackEntry.destination` is a tab root (compare `route` or `hierarchy`). To hide it in multi-select mode → make that mode a child route, or have the feature draw its action bar **over** the tab bar (`zIndex`, `navigationBarsPadding`).
- Bottom action buttons are positioned using `WindowInsets.navigationBars` **plus the tab bar height** if the tab bar is still visible. Test on devices with gesture nav and 3-button nav.

## 3. Custom sheet: mandatory checklist
Prefer Material3 `ModalBottomSheet`. Write your own only when the design requires it, and then it must satisfy all of the following:
- [ ] Animation based on **measured height** (`onSizeChanged`), not constants like `Animatable(2000f)`.
- [ ] Drag-to-dismiss connected to the content's nested scroll (`NestedScrollConnection`): list at the top + drag down → the sheet follows. Dragging only from the grabber is not enough.
- [ ] Predictive back: `PredictiveBackHandler` shrinks/lowers the sheet according to progress; regular back closes with animation.
- [ ] IME: `imePadding()` and correct `WindowCompat` when `decorFitsSystemWindows = false`; test the sheet with an input field.
- [ ] Accessibility: scrim has `semantics { onClick(label = "Close") }`, sheet has `paneTitle`; TalkBack can reach the content and close the sheet.
- [ ] Background color: a single source (the frame draws the background, the content **does not** draw its own background).
- [ ] Survives screen rotation and process death (sheet state in ViewModel/`SavedStateHandle`).
- [ ] Screenshot tests for open state, long content, dark mode, font scale 1.5.

## 4. Shared render contract for all surfaces
When the same object is drawn in multiple places (editor canvas, preview, exported image, live wallpaper, widget):
- Write **one** pure function in `:core:model` (e.g. `StickerGeometry.frameIn(canvas, item, aspect)`) that returns a normalized rect; every surface calls it. Do not recompute "width = canvas × 0.3" in each module.
- Hit-testing and the selection frame use **the same** rect.
- Have unit tests that lock the contract: same input → same rect at every canvas aspect ratio.
- Write the contract **before** splitting work among multiple people/agents; otherwise each lane will invent its own formula.

## 5. Changing the meaning of saved data = migration
- 🔴 Changing how a saved field is interpreted (scale relative to the original image → relative to the trimmed image, units, coordinate origin) without migrating → users' existing projects silently look different.
- ✅ Add `schemaVersion`/`geometryVersion` to the saved model; Room migration or lazy migration when a project is opened; test with fixtures from the older version.
- Mandatory review question: "Do user projects saved before this change still display exactly as before?"

## 6. Transparent edge trimming & cut-out images
- Trim by the bounding box of the **largest connected component** (or drop fragments with area < ~0.5% of the subject region), not by every pixel whose alpha exceeds a small threshold — noise fragments from segmentation will inflate the frame.
- Choose the alpha threshold deliberately (≥ 24–32 for ML masks), and test with noisy images.
- Trim **once at asset creation** (save the trimmed PNG + its size), do not scan the bitmap on every display. Server-side assets: trim offline or cache the result by key.
- Coil `Transformation` must have a stable `cacheKey`; do heavy work on a background dispatcher; use `inSampleSize`/`size()` for thumbnails, do not decode full-res into a grid.

## 7. Image paths: classify the scheme before transforming
- 🟠 Rewriting URLs (changing the extension, adding size) for every string → breaks `file://`, `content://`, and internal assets.
- ✅ The image source model is a sealed type (`Remote(url)`, `LocalFile(path)`, `ContentUri(uri)`, `Bundled(name)`); transformations apply only to the matching branch; unit test each branch.

## 8. Image permissions & on-device ML
- Prefer Photo Picker (no permission needed). If you must read the library: Android 13+ `READ_MEDIA_IMAGES`; Android 14+ handle **partial access** (`READ_MEDIA_VISUAL_USER_SELECTED`) — the UI must have "select more photos", and this must not be treated as a denial.
- Saving images: MediaStore `RELATIVE_PATH` + `IS_PENDING`; no write permission needed from API 29.
- Unbundled/beta ML Kit depends on Google Play Services: check module availability (`ModuleInstallClient`), show the download status, and have an exit path when the device has no GMS (hide the feature + explain).
- Copying user images into app storage: limit decode size, delete files when the project is deleted, do not log paths.

## 9. Device verification
"Build green" does not mean "done". A navigation/UI change is only done when:
- Every destination in the §1 table has been visited on the emulator (tab, push, cover, sheet), including system back and gesture back.
- Tested: rotation, dark mode, large font, 3-button nav, "Don't keep activities" (process death).
- The list of screens **not yet** verified is recorded in the report; do not silently skip them.
