# Phase skeleton and sizing

## 1. Target-aware phase skeleton

Phases follow the PRD release plan: every `MVP` phase first, then `v1.1`, `v1.2`, `v2`. Inside a release the order is: setup and shared data → phone vertical slices → accessibility and test → optional target phases → release prep. Adapt to the real spec; merge or split, but keep vertical slices with a demo each, and never pad to reach 15.

### MVP

| # | Phase | Demo when done | Mainly covers |
|---|---|---|---|
| 01 | Project setup, folder structure, CI build | Empty app runs, automated build is green | NFR (minimum operating-system version) |
| 02 | Design system: tokens and components | Sample screen shows every token and every `CMP` in each state, light/dark | TOK, CMP |
| 03 | Data model, storage and shared data layer | Tests create/read/delete records; `shared-storage` readable when any target needs it | DM, NFR storage / `shared-storage` |
| 04 | Navigation shell | Move between empty tabs/root screens | structure in 05-flows |
| 05 | Onboarding and first launch | A new user goes through onboarding into the main app | onboarding SCR, first-launch FL |
| 06 | Core flow #1 (the PRD core loop: trigger → action → reward) | Complete the main task, data is saved | FR + SCR of Must F #1 |
| 07 | Core flow #2 (next `core loop` or `table stakes` Must) | | |
| 08 | Core flow #3 | | |
| 09 | Empty, error and offline states | Every screen shows the right states and leaves them the way the FR says | the FRs that name each WF.S |
| 10 | Notifications and system entry points | Opening the app from a notification lands on the right screen | FL ENTRY |
| 11 | Privacy and security | App lock works, permissions are asked at the right moment | security NFR |
| 12 | Accessibility | Fully usable with `screen-reader` and the largest text size | adaptations in WF |
| 13 | Motion and feedback | Feedback surfaces and delight moments play and respect `reduced-motion` | motion/haptic TOK, FBK, `## Delight moments` of SCR |
| 14 | Performance and stability | Meets the numbers in the performance AC | performance FR/NFR |
| 15 | Optional target in MVP (e.g. widget), only if the PRD puts it in MVP | Widget shows live data from the shared container, tap opens the right screen | F with `Target:`, SCR with `Surface:` |
| 16 | Services the PRD names: purchases, ads with consent, tracking | A test purchase unlocks the plan, a test ad shows for free users only, events arrive | purchase FR, third-party-services NFR |
| 17 | Interface languages | Every screen, target, permission text and notification reads in each PRD language | languages NFR |
| 18 | Full test pass, MVP release prep (`mobile-release` skill) | `beta-channel` build, `release-checklist.md` with a proof per row, store text and images in every language, MVP exit criteria met | everything in MVP |

### Later releases (v1.1, v1.2, v2 …)

Each later release repeats the same order at a smaller scale:

| Phase | Demo when done | Mainly covers |
|---|---|---|
| Phone slices for the release's features (Should/Could) | Each feature works end to end on phone | FR + SCR of those F |
| Optional target phases assigned to the release (widget, watch, extension) — one target per phase, after the phone slice and shared data it reads | Target works on device and hands off to the app correctly | F with `Target:`, SCR with `Surface:` |
| Release prep for the release (`mobile-release` skill), new strings translated, update over the released version tested | Build submitted, the release's exit criteria met | everything in the release |

Target notes:

- **Widget / `ongoing-activity`**: needs the `shared-storage` / shared data layer phase first; demo covers timeline refresh and deep link into the app.
- **Watch**: needs the data layer and the phone feature it mirrors; demo covers launch from `ENTRY:wearable-launch` and sync with the phone.
- **Extension** (share, action, notification, intents, keyboard, safari): needs the shared data layer; demo covers the system entry point and the memory limit.

## 2. Phase sizing

- 3–8 tasks, covering at most ~10 FRs.
- One developer finishes it in a few days to a week.
- Bigger → split by sub-flow; fewer than 2 tasks → merge into an adjacent phase of the same release.

## 3. Suggested /q-plan level

| QPlan | When |
|---|---|
| L1 | Small change, 1–2 files, low risk |
| L2 | One contained feature on one screen |
| L3 | Several screens, or new data/navigation |
| L4 | Foundation architecture, new system API, new target, data migration, high risk |

## 4. Phase example

``markdown
### PH-06 · Mood check-in
Release: MVP
Depends: PH-03, PH-04
QPlan: L3
Status: active

- Goal: the user logs a mood and sees it saved.
- Demo: open the app → check in → close the app → reopen, the entry is still there and the streak went up.
- Read before coding: SCR-02, WF-SCR-02, CMP-03, FL-01, FR-001…FR-006, DM-01

#### PH-06.T01 · Save a one-tap mood entry
Trace: FR-004
Status: active
``
