---
spec: 03-screens/_inventory
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 02-design-direction@X.Y
updated: YYYY-MM-DD
---

# Screen inventory · <App name>

## Splash and onboarding

<!-- Designed with the mobile-onboarding skill. Order (the Order column of ## Screen inventory): splash (optional) → 7–13 onboarding screens → home. -->

- Promise: <one outcome the app can keep, in the user's words>
- Believe / feel / do before Home: <…> / <…> / <the core action, done once>
- Aha moment: <action> on <SCR-xx>
- Will not: <fake urgency, required account, permissions at launch, …>
- Category leaders: <app — URL — read YYYY-MM-DD>
- Splash: <none | SCR-xx — its real job and reason>
- Launch screen: resembles <SCR-xx> for new users; resembles <restored screen> for returning users
- Returning users: <how splash/onboarding are skipped and state restored>
- Reopen onboarding/tutorial from: <Settings / Help / nowhere>

| SCR | Kind | Step | Archetype | Goal | Image need | Skippable | Trace |
|---|---|---|---|---|---|---|---|
| SCR-0w | onboarding | 1/N | A1 Welcome | <one sentence> | hero | yes | F-.. |
| SCR-0x | onboarding | 2/N | A2 Goal | <one sentence> | none | yes (default …) | F-.. |
| SCR-0y | home | — | — | <first main screen; onboarding hands over here> | <…> | — | F-.. |

### Personalization map

| Screen | Archetype | Question / input | Options (PRD §8 words for scales) | Default when skipped | Changes later (screen · element · how) | Stored as |
|---|---|---|---|---|---|---|
| SCR-0x | A2 Goal | <question> | <…> | <…> | <SCR-xx element — how> | <field> |

## Screen inventory

<!-- Every screen, one row each. Order = the order users meet the iPhone screens (splash → onboarding → home → inner
     screens), then the other surfaces; mobile-trace checks the order from this column, never from the ID number.
     IDs only grow: a screen added later keeps its new ID and takes its place through Order.
     Name = the standard name used in the screen file, Figma and conversation (1–3 words, Title Case, unique). -->

| Order | SCR | Name | Kind | User goal | Type | Surface |
|---|---|---|---|---|---|---|
| 1 | SCR-0w | <Welcome> | onboarding | <one sentence> | system | iphone |
| 9 | SCR-0x | <Today> | home | <one sentence> | main | iphone |
| 10 | SCR-0y | <Entry Detail> | main | <one sentence> | secondary | iphone |

## F → SCR matrix

| F | Priority | Target | SCR |
|---|---|---|---|
| F-01 | Must | iphone | SCR-01, SCR-03 |

## Journey walkthrough

<!-- ux-review.md §1: the core loop and the 1–3 most important other tasks, walked through this inventory before approval. -->

| Task | Path (entry → SCR → … → done) | Taps | Screens | Fields typed | Depth | Way back at each step | Findings (severity) |
|---|---|---|---|---|---|---|---|
| Core loop: <task> | <Launch → SCR-0x → SCR-0y → done> | | | | | | |

- `mobile-ui-master` mode=review target=prototype: <BLOCKER/HIGH fixed by changing the inventory · open MEDIUM with reason>

## Feedback surfaces

<!-- Toasts, banners, dialogs, popovers and system alerts — one FBK each. Figma frame: `FBK-NN · <Screen name> · <Event>`. -->

### FBK-01 · <Screen name> · <Event>
Trace: SCR-0x
Status: active

- Kind: <toast | banner | dialog | popover | system alert>
- Trigger: <what makes it appear>
- Copy: <keys from the screen's ## Copy>
- Dismissal: <auto after n s | swipe | a named control>
- Haptic: <haptic TOK or none>

## Tips

<!-- First-visit tips — one TIP each. Figma frame: `TIP-NN · <Screen name> · <Target>`. -->

### TIP-01 · <Screen name> · <Target>
Trace: SCR-0x
Status: active

- Shown when: <first visit, after n uses, …>
- Points at: <block or control>
- Copy: <keys from the screen's ## Copy>
- Dismissal: <tap anywhere | a named control>; never shown again after dismissal

## Features without screens

| F | Priority | Reason |
|---|---|---|
| | Could / Won't | |

## Other targets

<!-- One subsection per optional target in 01-prd targets:. When targets is only iphone, replace everything below with: iPhone only. -->

### widget

| SCR | Name | Kind of surface | Families / presentations | Refresh | Tap opens | Trace |
|---|---|---|---|---|---|---|
| SCR-1x | <name> | widget / Live Activity | systemSmall, accessoryRectangular | <when content changes> | SCR-0x | F-.. |

### watch

| SCR | Name | Goal (glance) | Complications | Works without phone | Trace |
|---|---|---|---|---|---|
| SCR-1x | <name> | <one sentence> | <families or none> | yes / partly / no | F-.. |

### extension:<type>

| SCR | Name | Host | Hand-off to app | Trace |
|---|---|---|---|---|
| SCR-1x | <name> | <share sheet / notification / …> | SCR-0x | F-.. |

## Self-check

- ⬜ `## Screen inventory` has Order and Name columns and a row for every screen; Order runs splash (optional, with a reason) → 7–13 onboarding screens → one home → inner screens; iPhone surface only for splash/onboarding/home
- ⬜ Every screen has a standard name: 1–3 words, Title Case, unique
- ⬜ Every toast, banner, dialog and alert is an FBK; every first-visit tip is a TIP; each traces its screen
- ⬜ Onboarding philosophy, aha moment and category leaders written; every onboarding screen has an archetype, an image need and a personalization-map row or a stated non-question job
- ⬜ First value precedes permissions and the paywall; the paywall (if any) is soft and after value; the flow is skippable
- ⬜ Launch screen and Returning users lines present
- ⬜ Journey walkthrough covers the core loop and the core tasks for a first-time and a returning user; every step passes want · see · link · progress; no open BLOCKER or HIGH
- ⬜ Every Must/Should F has at least one SCR
- ⬜ Screens grouped by user goal, not one per F
- ⬜ Required system screens present (onboarding, permissions, settings…) per NFR; a paywall screen reachable after onboarding when the PRD sells a plan
- ⬜ Screen count is sensible (8–15 iPhone main screens for a small app, not counting splash and onboarding) or explained
- ⬜ Every SCR's Surface is a target declared in `01-prd` `targets:`; iPhone screens ordered before other surfaces
- ⬜ Each optional target has ≥ 1 SCR with that Surface; every F with `Target: <t>` maps to a screen of surface `<t>`
- ⬜ Other targets lists every non-iPhone surface, or says `iPhone only.`

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
