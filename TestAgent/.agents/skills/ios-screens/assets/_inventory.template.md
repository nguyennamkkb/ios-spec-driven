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

<!-- Designed with the ios-onboarding skill. Order: splash (optional, SCR-01) → 7–13 onboarding screens → home. -->

- Promise: <one outcome the app can keep, in the user's words>
- Believe / feel / do before Home: <…> / <…> / <the core action, done once>
- Aha moment: <action> on <SCR-xx>
- Will not: <fake urgency, required account, permissions at launch, …>
- Research: informed-by: references/visual-research/bN-pattern-onboarding/ANALYSIS.md#G1 · category leaders: <app — URL — read YYYY-MM-DD>
- Splash: <none | SCR-01 — its real job and reason>
- Launch screen: resembles <SCR-xx> for new users; resembles <restored screen> for returning users
- Returning users: <how splash/onboarding are skipped and state restored>
- Reopen onboarding/tutorial from: <Settings / Help / nowhere>

| SCR | Kind | Step | Archetype | Goal | Image need | Skippable | Trace |
|---|---|---|---|---|---|---|---|
| SCR-01 | onboarding | 1/N | A1 Welcome | <one sentence> | hero | yes | F-.. |
| SCR-0x | onboarding | 2/N | A2 Goal | <one sentence> | none | yes (default …) | F-.. |
| SCR-0y | home | — | — | <first main screen; onboarding hands over here> | <…> | — | F-.. |

### Personalization map

| Screen | Archetype | Question / input | Options (PRD §8 words for scales) | Default when skipped | Changes later (screen · element · how) | Stored as |
|---|---|---|---|---|---|---|
| SCR-0x | A2 Goal | <question> | <…> | <…> | <SCR-xx element — how> | <field> |

## Screen inventory

| SCR | Name | User goal | Type | Surface |
|---|---|---|---|---|
| SCR-0x | <name> | <one sentence> | main / secondary / system | iphone |

## F → SCR matrix

| F | Priority | Target | SCR |
|---|---|---|---|
| F-01 | Must | iphone | SCR-01, SCR-03 |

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

- ⬜ Order splash (optional, with a reason) → 7–13 onboarding screens → one home → inner screens; iPhone surface only
- ⬜ Onboarding philosophy, aha moment and research written; every onboarding screen has an archetype, an image need and a personalization-map row or a stated non-question job
- ⬜ First value precedes permissions and the paywall; the paywall (if any) is soft and after value; the flow is skippable
- ⬜ Launch screen and Returning users lines present
- ⬜ Every Must/Should F has at least one SCR
- ⬜ Screens grouped by user goal, not one per F
- ⬜ Required system screens present (onboarding, permissions, settings…) per NFR
- ⬜ Screen count is sensible (8–15 iPhone screens for a small app) or explained
- ⬜ Every SCR's Surface is a target declared in `01-prd` `targets:`; iPhone screens numbered before other surfaces
- ⬜ Each optional target has ≥ 1 SCR with that Surface; every F with `Target: <t>` maps to a screen of surface `<t>`
- ⬜ Other targets lists every non-iPhone surface, or says `iPhone only.`

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
