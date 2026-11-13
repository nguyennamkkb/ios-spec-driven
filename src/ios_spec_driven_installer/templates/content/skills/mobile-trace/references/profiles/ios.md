# Profile — iOS

What the neutral terms of `glossary.md` become on iOS, and the values that differ from other platforms. A spec selects this profile with `platforms: [ios]` in `01-prd.md`. Edit in `tools/ios-spec-shared/profiles/`, then run `bash tools/ios-spec-shared/sync.sh`.

## 1. Identity

| Item | Value |
|---|---|
| Platform id | `ios` |
| Language and UI toolkit | Swift, SwiftUI |
| Architect skill | `master-swiftui-architecture` |
| Build and test runner | `xcodebuild-runner` |
| Minimum OS | fixed by an `NFR` in `01-prd.md` |

## 2. Targets

| Target | Supported | Realised as |
|---|---|---|
| `phone` | yes (always built) | iPhone app |
| `wearable` | optional | watchOS app |
| `widget` | optional | WidgetKit widget; `ongoing-activity` is a Live Activity and belongs to `widget` |
| `extension:<kind>` | optional | app extension, kinds in section 5 |

## 3. Parameters

| Parameter | Value | Unit | Note |
|---|---|---|---|
| `min-touch-target` | 44 | px | width and height of every tappable area |
| `screen-margin` | 16 | px | 20 on wide phones |
| `text-scaling` | Dynamic Type | — | text follows the user's size setting through text styles |
| `largest-text` | largest accessibility Dynamic Type size | — | the size used by the largest-text check |
| `reduced-motion` | Reduce Motion | — | every motion kind has a Reduce Motion variant |
| `screen-reader` | VoiceOver | — | every control has a label pattern and traits |

## 4. Text roles

| Role | Platform style | Note |
|---|---|---|
| `display` | `largeTitle` | |
| `title-l` | `title` | iOS name: title1 |
| `title-m` | `title2` | |
| `title-s` | `title3` | |
| `headline` | `headline` | |
| `body` | `body` | |
| `body-s` | `subheadline` | |
| `label` | `callout` | |
| `caption-l` | `footnote` | |
| `caption` | `caption` | iOS name: caption1 |
| `caption-s` | `caption2` | |

## 5. Extension kinds

| Kind | Supported | Realised as |
|---|---|---|
| `share` | yes | Share extension |
| `action` | yes | Action extension |
| `notification` | yes | Notification Service or Content extension |
| `quick-action` | yes | App Intents |
| `keyboard` | yes | custom keyboard |
| `web-extension` | yes | Safari extension |

## 6. System chrome

- Status bar on top; home indicator at the bottom edge on devices without a home button; Dynamic Island on supported iPhones. Content stays inside `safe-insets`.
- The `top-bar` is the navigation bar; the `primary-nav` is the tab bar.
- Visual style options: system materials; Liquid Glass is an option declared in `02-design-direction.md`.

## 7. Permissions and distribution

- Permissions and capabilities are declared in Info.plist and entitlements (`permission-manifest`); each permission needs a usage reason shown to the user.
- Store: App Store; approval is App Review; pre-release distribution is TestFlight; the data-use form is App Privacy.

## 8. Toolchain facts the project fills in

Scheme, unit-test target, UI-test target, bundle id and App Group are project facts kept in the project's `CLAUDE.md` or `AGENTS.md`, never in the spec.

## 9. Navigation and entry points

| Nav | Realised as |
|---|---|
| `push` | `NavigationStack` with `navigationDestination` |
| `modal` | sheet; detents for a very short task |
| `modal-full` | full-screen cover; needs a `dismiss` or `replace` edge out |
| `tab` | `TabView`; each tab keeps its own stack |
| `replace` | switch the root view on state |
| `pop` | the Back button |
| `dismiss` | the environment `dismiss` action |
| `open-app` | `widgetURL` or `Link`, `extensionContext.open`, a user-activity hand-off |

| Entry | Realised as |
|---|---|
| `ongoing-activity` | Live Activity and Dynamic Island |
| `wearable-launch` | watch app launch; complications and watch notifications are their own entries |
| `shortcut` | App Intents and Shortcuts |
