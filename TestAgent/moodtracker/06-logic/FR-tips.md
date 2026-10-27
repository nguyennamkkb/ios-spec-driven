---
spec: 06-logic/FR-tips
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-27
---

# FR · First-visit tips

Group scope: the ten TipKit tips drawn in section 14 — when each may appear, what it says, and how it is dismissed. Each traces to the block whose control it points at. Copy lives in the tips table of `03-screens/_inventory.md`.

Seen rule (CR-15): there is no display-count limit. A tip counts as seen only when it is dismissed through one of its actions or when its target control is used; leaving the screen while it shows does not count, so it may show again on the next visit. Each tip offers “Got it” and a ✕ close, both of which only dismiss it (CR-33).

Pacing (CR-62): a new tip on a tab's root screen (TIP-01…TIP-04) shows at most once an hour; the tips inside a flow the user started (TIP-05…TIP-10) show as soon as their block appears. A tip waits until its target is fully on screen.

## Requirements


### FR-261 · TIP-01 · Your day at a glance
Trace: SCR-09.B01
Status: active

WHEN the user reaches the control TIP-01 points at while the tip is not yet seen THE SYSTEM SHALL show that tip, with its title and body, until it is seen, and never during onboarding.

#### FR-261.AC1 · Shown until seen
Status: active

- Given the tip is not yet seen
- When the host block is on screen and the user is past onboarding
- Then the tip appears with “Your day at a glance” and “Colour and word are the average of today’s check-ins. Tap ↗ to see each one.”

#### FR-261.AC2 · Dismissed for good
Status: active

- Given the tip is visible
- When the user taps “Got it” or the ✕, or uses the control the tip points at
- Then the tip closes, is recorded as seen, and does not appear again; leaving the screen with the tip open does not record it as seen

#### FR-261.AC3 · Reset from Settings
Status: active

- Given every tip was seen
- When the replay route is presented (no Settings entry since CR-64)
- Then every tip is unseen again and may appear on its next visit, without relaunching the app (CR-62)


### FR-262 · TIP-02 · Check in any time
Trace: SCR-09.B02
Status: active

WHEN the user reaches the control TIP-02 points at while the tip is not yet seen THE SYSTEM SHALL show that tip, with its title and body, until it is seen, and never during onboarding.

#### FR-262.AC1 · Shown until seen
Status: active

- Given the tip is not yet seen
- When the host block is on screen and the user is past onboarding
- Then the tip appears with “Check in any time” and “Each check-in updates today’s colour — three taps, no typing.”

#### FR-262.AC2 · Dismissed for good
Status: active

- Given the tip is visible
- When the user taps “Got it” or the ✕, or uses the control the tip points at
- Then the tip closes, is recorded as seen, and does not appear again; leaving the screen with the tip open does not record it as seen

#### FR-262.AC3 · Reset from Settings
Status: active

- Given every tip was seen
- When the replay route is presented (no Settings entry since CR-64)
- Then every tip is unseen again and may appear on its next visit, without relaunching the app (CR-62)


### FR-263 · TIP-03 · Your week, one face a day
Trace: SCR-09.B05
Status: active

WHEN the user reaches the control TIP-03 points at while the tip is not yet seen THE SYSTEM SHALL show that tip, with its title and body, until it is seen, and never during onboarding.

#### FR-263.AC1 · Shown until seen
Status: active

- Given the tip is not yet seen
- When the host block is on screen and the user is past onboarding
- Then the tip appears with “Your week, one face a day” and “Tap the card to see what lifted your days.”

#### FR-263.AC2 · Dismissed for good
Status: active

- Given the tip is visible
- When the user taps “Got it” or the ✕, or uses the control the tip points at
- Then the tip closes, is recorded as seen, and does not appear again; leaving the screen with the tip open does not record it as seen

#### FR-263.AC3 · Reset from Settings
Status: active

- Given every tip was seen
- When the replay route is presented (no Settings entry since CR-64)
- Then every tip is unseen again and may appear on its next visit, without relaunching the app (CR-62)


### FR-264 · TIP-04 · Hold a day to peek
Trace: SCR-12.B01
Status: active

WHEN the user reaches the control TIP-04 points at while the tip is not yet seen THE SYSTEM SHALL show that tip, with its title and body, until it is seen, and never during onboarding.

#### FR-264.AC1 · Shown until seen
Status: active

- Given the tip is not yet seen
- When the host block is on screen and the user is past onboarding
- Then the tip appears with “Hold a day to peek” and “See its word, value and check-ins without leaving the month.”

#### FR-264.AC2 · Dismissed for good
Status: active

- Given the tip is visible
- When the user taps “Got it” or the ✕, or uses the control the tip points at
- Then the tip closes, is recorded as seen, and does not appear again; leaving the screen with the tip open does not record it as seen

#### FR-264.AC3 · Reset from Settings
Status: active

- Given every tip was seen
- When the replay route is presented (no Settings entry since CR-64)
- Then every tip is unseen again and may appear on its next visit, without relaunching the app (CR-62)


### FR-265 · TIP-05 · Ranked from your own tags
Trace: SCR-14.B02
Status: active

WHEN the user reaches the control TIP-05 points at while the tip is not yet seen THE SYSTEM SHALL show that tip, with its title and body, until it is seen, and never during onboarding.

#### FR-265.AC1 · Shown until seen
Status: active

- Given the tip is not yet seen
- When the host block is on screen and the user is past onboarding
- Then the tip appears with “Ranked from your own tags” and “Tags that came with lighter days rise to the top — each needs 3 days.”

#### FR-265.AC2 · Dismissed for good
Status: active

- Given the tip is visible
- When the user taps “Got it” or the ✕, or uses the control the tip points at
- Then the tip closes, is recorded as seen, and does not appear again; leaving the screen with the tip open does not record it as seen

#### FR-265.AC3 · Reset from Settings
Status: active

- Given every tip was seen
- When the replay route is presented (no Settings entry since CR-64)
- Then every tip is unseen again and may appear on its next visit, without relaunching the app (CR-62)


### FR-266 · TIP-06 · Set your pace
Trace: SCR-15.B02
Status: active

WHEN the user reaches the control TIP-06 points at while the tip is not yet seen THE SYSTEM SHALL show that tip, with its title and body, until it is seen, and never during onboarding.

#### FR-266.AC1 · Shown until seen
Status: active

- Given the tip is not yet seen
- When the host block is on screen and the user is past onboarding
- Then the tip appears with “Set your pace” and “Slower stretches each breath out. We’ll remember your choice.”

#### FR-266.AC2 · Dismissed for good
Status: active

- Given the tip is visible
- When the user taps “Got it” or the ✕, or uses the control the tip points at
- Then the tip closes, is recorded as seen, and does not appear again; leaving the screen with the tip open does not record it as seen

#### FR-266.AC3 · Reset from Settings
Status: active

- Given every tip was seen
- When the replay route is presented (no Settings entry since CR-64)
- Then every tip is unseen again and may appear on its next visit, without relaunching the app (CR-62)


### FR-267 · TIP-07 · Hold a word for its meaning
Trace: SCR-10.B01
Status: active

WHEN the user reaches the control TIP-07 points at while the tip is not yet seen THE SYSTEM SHALL show that tip, with its title and body, until it is seen, and never during onboarding.

#### FR-267.AC1 · Shown until seen
Status: active

- Given the tip is not yet seen
- When the host block is on screen and the user is past onboarding
- Then the tip appears with “Hold a word for its meaning” and “Not sure between two? Press and hold to read what each one means.”

#### FR-267.AC2 · Dismissed for good
Status: active

- Given the tip is visible
- When the user taps “Got it” or the ✕, or uses the control the tip points at
- Then the tip closes, is recorded as seen, and does not appear again; leaving the screen with the tip open does not record it as seen

#### FR-267.AC3 · Reset from Settings
Status: active

- Given every tip was seen
- When the replay route is presented (no Settings entry since CR-64)
- Then every tip is unseen again and may appear on its next visit, without relaunching the app (CR-62)


### FR-268 · TIP-08 · Skip what you don’t know
Trace: SCR-10.B02
Status: active

WHEN the user reaches the control TIP-08 points at while the tip is not yet seen THE SYSTEM SHALL show that tip, with its title and body, until it is seen, and never during onboarding.

#### FR-268.AC1 · Shown until seen
Status: active

- Given the tip is not yet seen
- When the host block is on screen and the user is past onboarding
- Then the tip appears with “Skip what you don’t know” and “Energy and stress are optional. Empty stays empty — it never counts as low.”

#### FR-268.AC2 · Dismissed for good
Status: active

- Given the tip is visible
- When the user taps “Got it” or the ✕, or uses the control the tip points at
- Then the tip closes, is recorded as seen, and does not appear again; leaving the screen with the tip open does not record it as seen

#### FR-268.AC3 · Reset from Settings
Status: active

- Given every tip was seen
- When the replay route is presented (no Settings entry since CR-64)
- Then every tip is unseen again and may appear on its next visit, without relaunching the app (CR-62)


### FR-269 · TIP-09 · Tag what shaped the day
Trace: SCR-10.B03
Status: active

WHEN the user reaches the control TIP-09 points at while the tip is not yet seen THE SYSTEM SHALL show that tip, with its title and body, until it is seen, and never during onboarding.

#### FR-269.AC1 · Shown until seen
Status: active

- Given the tip is not yet seen
- When the host block is on screen and the user is past onboarding
- Then the tip appears with “Tag what shaped the day” and “Tags feed “What lifts you”. Add your own any time.”

#### FR-269.AC2 · Dismissed for good
Status: active

- Given the tip is visible
- When the user taps “Got it” or the ✕, or uses the control the tip points at
- Then the tip closes, is recorded as seen, and does not appear again; leaving the screen with the tip open does not record it as seen

#### FR-269.AC3 · Reset from Settings
Status: active

- Given every tip was seen
- When the replay route is presented (no Settings entry since CR-64)
- Then every tip is unseen again and may appear on its next visit, without relaunching the app (CR-62)


### FR-270 · TIP-10 · Save after any step
Trace: SCR-10.B05
Status: active

WHEN the user reaches the control TIP-10 points at while the tip is not yet seen THE SYSTEM SHALL show that tip, with its title and body, until it is seen, and never during onboarding.

#### FR-270.AC1 · Shown until seen
Status: active

- Given the tip is not yet seen
- When the host block is on screen and the user is past onboarding
- Then the tip appears with “Save after any step” and “Mood alone is a full check-in. Energy, stress and a note can wait.”

#### FR-270.AC2 · Dismissed for good
Status: active

- Given the tip is visible
- When the user taps “Got it” or the ✕, or uses the control the tip points at
- Then the tip closes, is recorded as seen, and does not appear again; leaving the screen with the tip open does not record it as seen

#### FR-270.AC3 · Reset from Settings
Status: active

- Given every tip was seen
- When the replay route is presented (no Settings entry since CR-64)
- Then every tip is unseen again and may appear on its next visit, without relaunching the app (CR-62)


## State machine

| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| unseen | host block appears | past onboarding, tip not seen | shown | FR-261…FR-270 |
| shown | `Got it` or ✕ | always | seen | FR-261…FR-270 |
| shown | the target control is used | always | seen | FR-261…FR-270 |
| shown | the user leaves the screen | always | unseen (may show again) | FR-261…FR-270 |
| seen | replay route presented (no Settings entry since CR-64) | always | unseen, at once (CR-62) | FR-261…FR-270 |

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| Two tips target blocks on the same screen | they appear in order, one at a time, never stacked | FR-261…FR-263 |
| The user leaves the screen with a tip open | the tip closes without being marked seen and may show again on the next visit | FR-261…FR-270 |
| “Got it” or ✕ on a check-in tip (TIP-07…TIP-10) | it dismisses the tip only; the check-in sheet stays open (CR-33) | FR-267…FR-270 |
| Reduce Motion on | the spotlight scrim fades instead of moving | FR-261…FR-270 |
| The tip would cover its own target | it is placed on the opposite edge, never over the control | FR-261…FR-270 |
| The user taps outside the tip, on the scrim | the tip stays and nudges with a light haptic; it is not marked seen and nothing behind the scrim reacts (CR-32) | FR-261…FR-270 |
| Another tab-root tip was first shown less than an hour ago | the tip waits; tips inside a flow (TIP-05…TIP-10) do not wait (CR-62) | FR-261…FR-264 |
| The target is below the fold or scrolled off | the tip waits until the target is fully on screen; a target taller than the screen needs its top on screen (CR-62) | FR-261…FR-270 |
| VoiceOver is on while a tip shows | the tip is a modal: focus stays on the tip until it is dismissed (CR-62) | FR-261…FR-270 |
| The device is in the light appearance | the tip and its ink scrim look the same as in dark (CR-32) | FR-261…FR-270 |

## Self-check

- ✅ One FR per tip, one behaviour each
- ✅ Every FR traces to the block whose control the tip points at
- ✅ Acceptance criteria are measurable: the copy, the seen rule and the reset
- ✅ No tip appears during onboarding; the reset lives in SCR-18
- ✅ No Swift or implementation detail beyond the datastore name

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft: the ten first-visit tips, shown once, resettable from Settings | FR-261…FR-270 |
| 0.2 | 2026-10-23 | CR-15: no display-count limit; a tip is seen only when dismissed through its action or when its target is used; “Open today” on check-in tips only dismisses | FR-261…FR-270, their AC1 and AC2 |
| 0.3 | 2026-10-25 | CR-32: a tap on the scrim keeps the tip; one look in light and dark | FR-261…FR-270 edge cases |
| 0.4 | 2026-10-25 | CR-33: “Open today” removed; a tip offers “Got it” and a ✕ close | FR-261…FR-270 AC2, state machine |
| 0.5 | 2026-10-27 | CR-62: Replay brings the tips back at once; tab-root tips paced hourly; a tip waits for its target to be on screen; VoiceOver modal | FR-261…FR-270 AC3, edge cases |
