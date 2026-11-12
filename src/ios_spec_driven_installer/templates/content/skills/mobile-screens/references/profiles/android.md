# Profile — Android

What the neutral terms of `glossary.md` become on Android, and the values that differ from other platforms. A spec selects this profile with `platforms: [android]` in `01-prd.md`. Edit in `tools/ios-spec-shared/profiles/`, then run `bash tools/ios-spec-shared/sync.sh`.

Status: the iOS profile is taken from the existing spec; the Android values below come from Android and Material documentation and are not yet exercised by a shipped spec. A value marked (verify) has not been confirmed against the current documentation; confirm it before a spec relies on it.

## 1. Identity

| Item | Value |
|---|---|
| Platform id | `android` |
| Language and UI toolkit | Kotlin, Jetpack Compose |
| Architect skill | `android-compose-architect`  |
| Build and test runner | Gradle; no runner skill yet |
| Minimum OS | fixed by an `NFR` in `01-prd.md` (API level) |

## 2. Targets

| Target | Supported | Realised as |
|---|---|---|
| `phone` | yes (always built) | Android phone app |
| `wearable` | optional | Wear OS app |
| `widget` | optional | App Widget built with Jetpack Glance |
| `extension:<kind>` | optional | depends on kind, section 5 |

An `ongoing-activity` is declared under `widget` in the spec, as on iOS; on Android it is built as an ongoing notification, not as an App Widget.

## 3. Parameters

| Parameter | Value | Unit | Note |
|---|---|---|---|
| `min-touch-target` | 48 | px | width and height of every tappable area (48 dp, Android accessibility guidance) |
| `screen-margin` | 16 | px | compact-width window margin of the Material layout guidance |
| `text-scaling` | font scale | — | text follows the user's font-size setting |
| `largest-text` | largest font size the system offers | — | up to 200 % on current versions |
| `reduced-motion` | animation scale off | — | every motion kind has a reduced-motion variant |
| `screen-reader` | TalkBack | — | every control has a label pattern and traits |

## 4. Text roles

| Role | Platform style | Note |
|---|---|---|
| `display` | `displaySmall` | |
| `title-l` | `headlineMedium` | |
| `title-m` | `titleLarge` | |
| `title-s` | `titleMedium` | |
| `headline` | `titleSmall` | |
| `body` | `bodyLarge` | |
| `body-s` | `bodyMedium` | |
| `label` | `labelLarge` | |
| `caption-l` | `bodySmall` | |
| `caption` | `labelMedium` | |
| `caption-s` | `labelSmall` | |

The mapping is nearest by purpose; the size and weight shown to the user come from the Figma text style bound to the token.

## 5. Extension kinds

| Kind | Supported | Realised as |
|---|---|---|
| `share` | yes | share target (intent filter, sharing shortcut) |
| `action` | approximate | intent filter for text or content processing |
| `notification` | approximate | custom notification style |
| `quick-action` | yes | App Actions, shortcuts |
| `keyboard` | yes | input method (IME) |
| `web-extension` | no | n/a |

## 6. System chrome

- Status bar on top and the system navigation bar (gestures or buttons) at the bottom; content is edge to edge and stays inside `safe-insets` (window insets).
- The `top-bar` is the top app bar; the `primary-nav` is the bottom navigation bar; do not confuse it with the system navigation bar.
- Back is a system gesture on Android; the spec's `pop` and `dismiss` edges are what it performs (verify against the flow rules when `spec-conventions.md` is rewritten in slice 3).

## 7. Permissions and distribution

- Permissions are declared in the app manifest and requested at run time (`permission-manifest`); a permission the user denied needs a shown reason and a fallback.
- Store: Google Play, managed in Play Console; approval is the Play review; pre-release distribution is internal or closed testing; the data-use form is Data safety.

## 8. Toolchain facts the project fills in

Application id, module names, build variants and test tasks are project facts kept in the project's `CLAUDE.md` or `AGENTS.md`, never in the spec.

## 9. Navigation and entry points

| Nav | Realised as |
|---|---|
| `push` | navigate to a destination on the back stack (verify) |
| `modal` | modal bottom sheet or dialog (verify) |
| `modal-full` | full-screen dialog; needs a `dismiss` or `replace` edge out (verify) |
| `tab` | bottom navigation destination, each with its own back stack (verify) |
| `replace` | navigate with the previous destination popped (verify) |
| `pop` | the system Back action |
| `dismiss` | dismiss the dialog or sheet |
| `open-app` | intent into the app with extras; widget click action (verify) |

| Entry | Realised as |
|---|---|
| `ongoing-activity` | ongoing notification |
| `wearable-launch` | Wear OS app launch; tiles and complications are their own entries (verify) |
| `shortcut` | App Shortcuts and App Actions (verify) |
