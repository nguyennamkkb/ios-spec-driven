# Glossary — controlled vocabulary of the mobile spec set

One source of truth for every word the spec chain uses to name a platform concept. The spec describes **behaviour** in these neutral terms; the platform profiles (`profiles/ios.md`, `profiles/android.md`) say what each term becomes on a platform, and the architect skill turns that into code. `trace.py` reads the tables below.

Edit this file in `tools/ios-spec-shared/`, then run `bash tools/ios-spec-shared/sync.sh`. Never edit the copies inside the skills.

## 1. Principles

- **N1. Say what happens, not which framework object does it.** "Opens as a partial layer over the current screen" — then the term `modal`.
- **N2. One definition per term and kind.** A word may appear under several kinds (`widget` is a target and an entry point) but each (term, kind) pair has one definition; a second word for the same idea is a defect.
- **N3. A value that differs per platform is a profile parameter**, not a number in prose. The spec says "meets the minimum touch target"; the profile says 44 or 48.
- **N4. Framework, API and tool names live only in profiles and architect skills.** Section 4 lists them.
- **N5. Actions are named by what the user or the system does:** tap, long-press, swipe, drag, open, dismiss, go back, enter, leave.
- **N6. A word that is already neutral stays.** Renaming it would cost every spec already written.

## 2. How to read the tables

| Column | Meaning |
|---|---|
| `Term` | the neutral word, as written in a spec file (backticks) |
| `Kind` | the family of the term; `trace.py` uses it to know where the word may appear |
| `Definition` | one sentence, platform-free |
| `ios`, `android` | what the term becomes there; `n/a` means the platform has no equivalent and a spec that needs the term must not declare that platform |
| `Legacy` | older spelling still accepted by `trace.py` with a `deprecated` warning; banned in new text. A legacy spelling that is also an ordinary English word (`title`, `sheet`, `tab bar`) is checked only where a value is expected: inside backticks, in a `Nav:` or `Surface:` field, or in a type-scale or states table cell |

A legacy spelling never has a different meaning from the new term that lists it. A new term never reuses a legacy spelling of another term; if it would, the new term takes another name.

## 3. Terms

### 3.1 Platforms and targets

| Term | Kind | Definition | ios | android | Legacy |
|---|---|---|---|---|---|
| `ios` | platform | Value of `platforms:` in `01-prd.md` for the Apple platform | iOS | n/a | — |
| `android` | platform | Value of `platforms:` in `01-prd.md` for the Android platform | n/a | Android | — |
| `phone` | target | The primary handheld device; always built | iPhone | Android phone | `iphone` |
| `wearable` | target | A wrist-worn companion device | Apple Watch | Wear OS watch | `watch` |
| `widget` | target | Glanceable content on a system surface such as the home or lock screen | WidgetKit widget | App Widget (Jetpack Glance) | — |
| `extension:<kind>` | target | Code the system or another app runs on behalf of this app; kinds in 3.2 | app extension | depends on kind | — |

### 3.2 Extension kinds

| Term | Kind | Definition | ios | android | Legacy |
|---|---|---|---|---|---|
| `share` | ext-kind | Receives content that the user shares from another app | Share extension | share target | — |
| `action` | ext-kind | Acts on content inside another app | Action extension | intent filter for text or content processing (approximate) | — |
| `notification` | ext-kind | Changes how a notification is processed or drawn | Notification Service or Content extension | custom notification style (approximate) | — |
| `quick-action` | ext-kind | Actions the system or an assistant can start without opening the app | App Intents | App Actions, shortcuts | `intents` |
| `keyboard` | ext-kind | Replaces text input | custom keyboard | input method (IME) | — |
| `web-extension` | ext-kind | Extends the system browser | Safari extension | n/a | `safari` |

### 3.3 Entry points (`From: ENTRY:<name>`)

| Term | Kind | Definition | ios | android | Legacy |
|---|---|---|---|---|---|
| `first-launch` | entry | The first time the app opens after install | app icon | launcher icon | — |
| `launch` | entry | Any later open from the app icon | app icon | launcher icon | — |
| `notification` | entry | The user taps a notification | notification tap | notification tap | — |
| `widget` | entry | The user taps a widget | widget tap | widget tap | — |
| `deeplink` | entry | A link opens the app at a given place | universal link, URL scheme | app link, deep link | — |
| `shortcut` | entry | The user runs a shortcut or assistant command | Shortcuts, Siri | launcher shortcut, assistant | — |
| `ongoing-activity` | entry | The user taps a live, time-bound surface owned by the app | Live Activity, Dynamic Island | ongoing notification | `live-activity` |
| `wearable-launch` | entry | The app opens on the wearable | watch app launch | Wear OS app launch | `watch-launch` |
| `extension` | entry | An extension hands the user to the app | extension hand-off | extension hand-off | — |

### 3.4 Navigation (`Nav:` on a flow edge)

| Term | Kind | Definition | ios | android | Legacy |
|---|---|---|---|---|---|
| `push` | nav | Go one level deeper; going back returns here | navigation stack push | back stack navigate | — |
| `pop` | nav | Go back one level | navigation stack pop | back stack pop | — |
| `modal` | nav | Open a partial layer over the current screen; the screen below stays visible | sheet | modal bottom sheet or dialog | `sheet` |
| `modal-full` | nav | Open a full-screen layer over the current screen | full-screen cover | full-screen dialog | `fullScreenCover` |
| `tab` | nav | Switch to another root section of the app | tab selection | bottom navigation item | — |
| `replace` | nav | Swap the current root content; there is no way back | root replacement | clear back stack and navigate | — |
| `dismiss` | nav | Close a `modal` or `modal-full` layer | dismiss | dismiss | — |
| `open-app` | nav | A widget, extension or wearable hands off to the phone app | open URL, user activity | intent, deep link | — |

### 3.5 Structure words

| Term | Kind | Definition | ios | android | Legacy |
|---|---|---|---|---|---|
| `stack-navigation` | concept | Screens pushed one over another and popped in reverse | NavigationStack | back stack | `NavigationStack` |
| `tab-navigation` | concept | Parallel root sections switched from one control | TabView | bottom navigation | `TabView` |
| `primary-nav` | concept | The control that switches root sections | tab bar | navigation bar | `tab bar` |
| `top-bar` | concept | The bar at the top of a screen holding title and actions | navigation bar | top app bar | `navigation bar` |
| `safe-insets` | concept | Screen edges kept clear of system bars, notches and gesture areas | safe area | window insets | `safe area` |

### 3.6 States

`default`, `empty`, `loading`, `error`, `success`, `offline`, `permission`, `placeholder`, `locked` keep their meaning in spec-conventions 3.2. `largest-text` stays a check, not a state.

| Term | Kind | Definition | ios | android | Legacy |
|---|---|---|---|---|---|
| `placeholder` | state | Redacted content shown before real data arrives; required on every widget screen | redacted placeholder | placeholder layout | — |
| `largest-text` | check | The largest text size the user can choose, applied to a temporary clone of `default` | largest accessibility Dynamic Type size | font scale 200 % | — |

### 3.7 Data, storage and system capabilities

| Term | Kind | Definition | ios | android | Legacy |
|---|---|---|---|---|---|
| `shared-storage` | concept | Data the app shares with its widget, extension or wearable | App Group container | shared database or DataStore | `App Group` |
| `device-sync` | concept | Data moved between the phone and the wearable | WatchConnectivity | Wear Data Layer | `WatchConnectivity` |
| `ongoing-activity` | concept | A live, time-bound surface that outlives the screen | Live Activity | ongoing notification | `Live Activity` |
| `handoff-payload` | concept | The data an entry or hand-off carries into the app | user activity | intent extras | `NSUserActivity` |
| `preferences-store` | concept | Small key-value settings kept on the device | UserDefaults | DataStore preferences | `UserDefaults` |
| `local-database` | concept | Structured data kept on the device | SwiftData | Room | `SwiftData` |
| `secure-store` | concept | Secrets kept encrypted on the device | Keychain | Keystore | `Keychain` |
| `in-app-purchase` | concept | Paid content or plans bought inside the app | StoreKit | Play Billing | `StoreKit` |
| `permission-manifest` | concept | The declaration of permissions, capabilities and usage reasons | Info.plist keys, entitlements | AndroidManifest permissions | `Info.plist`, `entitlement` |
| `system-icons` | concept | The platform's own icon set | SF Symbols | Material Symbols | `SF Symbols` |
| `haptic` | concept | Touch feedback named by meaning: `success`, `warning`, `error`, `selection`, `impact` | feedback generators | haptic feedback constants | — |

**Capability names** (the `Capability:` field of a block, spec-conventions 4.1 — each brings its own states, 3.2): `camera`, `photo-library`, `network`, `storage`, `notification:<kind>`, `background-sync`. Search and list/grid/collection/feed are functional patterns, not capabilities; they bring `no-results` and the loading/empty/error family when a block names them.

### 3.8 Accessibility and appearance

| Term | Kind | Definition | ios | android | Legacy |
|---|---|---|---|---|---|
| `text-scaling` | a11y | Text grows with the user's system setting | Dynamic Type | font scale | `Dynamic Type` |
| `screen-reader` | a11y | The built-in spoken interface | VoiceOver | TalkBack | `VoiceOver` |
| `reduced-motion` | a11y | The user asks for less movement | Reduce Motion | animation scale off | `Reduce Motion` |
| `reduced-transparency` | a11y | The user asks for fewer translucent surfaces | Reduce Transparency | n/a | `Reduce Transparency` |
| `increased-contrast` | a11y | The user asks for stronger contrast | Increase Contrast | high-contrast text | `Increase Contrast` |
| `bold-text` | a11y | The user asks for heavier text | Bold Text | bold text | `Bold Text` |
| `platform-guidelines` | concept | The platform vendor's design rules | Human Interface Guidelines | Material guidelines | `HIG` |
| `min-touch-target` | parameter | Smallest tappable size, set by the profile (`profiles/*.md` section 3) | 44 px | 48 px | — |

### 3.9 Distribution

| Term | Kind | Definition | ios | android | Legacy |
|---|---|---|---|---|---|
| `store-listing` | store | The app's public page in the store | App Store page | Play Store listing | `App Store` |
| `store-review` | store | The store's approval of a release | App Review | Play review | `App Review` |
| `beta-channel` | store | Pre-release distribution to testers | TestFlight | internal or closed testing | `TestFlight` |
| `privacy-disclosure` | store | The store form describing data use | App Privacy | Data safety | `App Privacy` |

### 3.10 Units, fields and text roles

| Term | Kind | Definition | ios | android | Legacy |
|---|---|---|---|---|---|
| `px` | unit | Logical pixel: 1 px in a 1x Figma frame = 1 pt on iOS = 1 dp on Android | pt | dp | `pt` |
| `Capability:` | field | On `SCR.B`: the permission, system capability or manifest entry the block needs | — | — | `Platform:` |
| `display` | role | Largest headline; hero and onboarding titles | largeTitle | displaySmall | `largetitle` |
| `title-l` | role | Screen title | title1 | headlineMedium | `title` |
| `title-m` | role | Section or card title | title2 | titleLarge | `title2` |
| `title-s` | role | Row or list title | title3 | titleMedium | `title3` |
| `headline` | role | Emphasised line at body size | headline | titleSmall | — |
| `body` | role | Default reading text | body | bodyLarge | — |
| `body-s` | role | Secondary text under body | subheadline | bodyMedium | `subheadline` |
| `label` | role | Controls and tab labels | callout | labelLarge | `callout` |
| `caption-l` | role | Larger supporting text | footnote | bodySmall | `footnote` |
| `caption` | role | Small supporting text | caption1 | labelMedium | — |
| `caption-s` | role | Smallest text | caption2 | labelSmall | `caption2` |

A text role names a purpose. The size and weight come from the Figma text style bound to the design token; the profile only says which platform style the code uses.

## 4. Platform-only terms

Banned in the bodies of the spec skills. They may appear in a profile, in an architect skill, in a platform reference file (`references/platform/<platform>-*.md` of a spec skill, read only when that platform is selected), in the `Legacy` and platform columns above, and in the `description` line of a skill's frontmatter (which has to name the platforms for the skill to trigger). A spec names a platform only by its id (`ios`, `android`) and a device only by its target (`phone`, `wearable`).

| Term | Platform | Why banned in the spec |
|---|---|---|
| `iOS`, `Android`, `iPhone`, `iPad`, `Apple Watch`, `watchOS`, `macOS`, `Apple` | both | platform and device names; use the ids and targets |
| `Swift`, `SwiftUI`, `UIKit`, `Xcode`, `xcodebuild` | ios | toolchain |
| `WidgetKit`, `ActivityKit`, `CloudKit`, `HealthKit`, `iCloud` | ios | framework |
| `Liquid Glass`, `Dynamic Island`, `home indicator` | ios | system look and chrome |
| `Human Interface`, `Universal Link`, `URL scheme` | ios | document or mechanism name |
| `App Intents`, `Siri`, `NavigationSplitView`, `Core Data` | ios | framework or system feature; use `quick-action`, `stack-navigation`, `local-database` |
| `Kotlin`, `Jetpack`, `Compose`, `Gradle`, `Material Design`, `Material You` | android | toolchain and design system |
| `TalkBack`, `DataStore`, `Room`, `Keystore`, `Play Console` | android | framework or tool |
