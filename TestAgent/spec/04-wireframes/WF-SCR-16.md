---
spec: 04-wireframes/WF-SCR-16
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-16-intents-log-and-answer@0.1
updated: 2026-10-18
---

# WF-SCR-16 · Wireframe Log and answer
Trace: SCR-16, DD-03
Status: active

## References

- Screen: SCR-16 — log a mood or an energy level, or hear this week's short form, without opening the app
- Surface: extension:intents — Siri, the Shortcuts app and the Control Center control
- Governing principles: DD-03 (one intent, one answer, no second question), DD-05 (every returned string carries its label; a bare number never comes back), DD-07 (a missing sentence says what is still needed, not what the user failed to do), DD-04 (the sentence layer appears only in its declared short form)
- Option chosen in step 3: one intent per answer with a fixed labelled parameter (option A), so the intent finishes in one call inside the extension's budget (NFR-08)
- Target overrides (from `02-design-direction` §7): the host owns the chrome — no ground, no accent of the app's own, no tonal grouping; the extension returns one line of text or performs one logged answer
- Fixed intent set: log a mood, log an energy level, answer with the week's short form. It never browses history and never opens the app to finish an answer

## Layout regions

Host-provided chrome (context, not drawn by the app): Siri's and the Shortcuts app's own surfaces, and the Control Center control's container, own the frame, the colour and the display budget. The app draws no ground, no navigation and no cancel control; what the app contributes is one returned string and, in the control, the labelled words it presents.

### R1 · The one line returned to Siri or a Shortcut

- Blocks: SCR-16.B01, SCR-16.B02
- Priority: primary — the returned string is the whole surface, read or heard once
- Surface: L0 none — DD-01 and DD-02 are overridden here: the host owns the chrome, so the app adds no ground and no accent
- Relation: it replaces the host's thinking state; there is no second region to compare it with and no follow-up line the app controls
- Principle: DD-05

### R2 · The Control Center control's own surface

- Blocks: SCR-16.B03
- Priority: primary when the control is the host — the four words in the control's own container, and the confirmation in the same place
- Surface: L0 none — the control's container belongs to the system; the app contributes its labelled words and its confirmation line only
- Relation: the control never navigates on success, so the confirmation is the last thing the user sees here
- Principle: DD-03

## Content slots

- **returned-mood** · text · source: the entry just written · "Today: steady, logged." — the mood word is the longest string the vocabulary allows · type `TOK-36` · color: the host's own; the extension sets none · overflow: the string is composed to the host's display budget before it is returned and is never truncated by the host (`TOK-36`)
- **returned-energy** · text · source: the entry just written · "Energy: enough, logged." (23 characters) · type `TOK-36` · color: the host's own · overflow: composed to the budget, never cut mid-phrase
- **short-form-line** · text · source: the weekly driver · "sleep lifts your mood", at most five words; the pre-sentence line "not enough entries yet — two more days" is the longest the intent returns · type `TOK-36` · color: the host's own · overflow: composed to the budget; the long sentence is never returned, not even shortened from it (DD-04)
- **failure-line** · text · source: a failed write · "Not saved — open MoodTracker to finish" (39 characters) · type `TOK-36` · color `TOK-07` where the host allows the app a colour, otherwise words alone · overflow: never truncated; it is the whole answer
- **premium-line** · text · source: the shared container's entitlement · "this is part of premium — open MoodTracker", composed to the host's budget and pointing to SCR-10 · type `TOK-36` · color: the host's own · overflow: shortened before it is returned
- **control-word** · control in the Control Center surface · source: the mood vocabulary · "rough", "low", "steady", "good"; longest 6 letters · type `TOK-36` · color `TOK-05` only if the control's own container allows an app accent, otherwise the system tint · overflow: the words are never truncated; the control shows four and no more
- **control-confirmation** · text · source: the entry just written · the same labelled confirmation as R1 · type `TOK-36` · color: as the control's container allows · overflow: never truncated; on failure it is replaced by the failure line

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| a mood or energy answer (B01) | one utterance or one parameter | writes today's entry into the shared store through the shared model, inside the extension, and returns the labelled confirmation; an existing entry keeps its other values | `TOK-29` where the host passes the app's haptic through, otherwise the host's own feedback | one intent, one answer, no app launch (DD-03, NFR-08) |
| the week's short form (B02) | one utterance | returns the composed string, read-only; a follow-up link to the week insight is offered only when the host provides one and is never required to get the answer | none | the sentence layer appears once here, in its declared short form (DD-04) |
| a word in the control (B03) | tap | writes the answer and shows the labelled confirmation inside the control; the control never navigates anywhere on success | `TOK-29` | the control is a one-tap host for B01 (NFR-08) |
| a failed write (B01, B03) | — | returns the failure line and hands off to SCR-03 in `S-default` so nothing is lost | the host's warning presentation | a failure keeps its way out (NFR-08) |
| a lapsed entitlement | — | returns the premium line and points to SCR-10 without writing | none | the limit is said in words, with no answer written (DD-05) |
| the intent before the first check-in | — | returns one labelled line and hands off to SCR-01, because onboarding owns the first entry | none | the app never writes a first entry through a shortcut |
| cancel or dismiss | the host's own dismissal | the intent is abandoned having written nothing; the app exposes no half-written entry and stays out of the way | none | a dismissed intent leaves no trace (NFR-08) |

## States

### WF-SCR-16.S-default · The intent is ready
- Regions that change: none — the host draws the invoking surface and the app waits
- Replacement content: in the control, the four labelled words are presented and nothing else; for Siri and Shortcuts the intent exposes its fixed parameter vocabulary (`TOK-37`) and nothing is shown by the app before the call
- What the user does next: say the answer, pass the parameter, or tap a word in the control

### WF-SCR-16.S-success · The answer is written
- Regions that change: R1 or R2, and only for the length of the confirmation
- Replacement content: the labelled string ("Today: steady, logged." / "Energy: enough, logged.") or the same line inside the control; the app then returns to the host and stays out of the way
- What the user does next: nothing; the entry exists and the app never opens

### WF-SCR-16.S-error · The answer is not written
- Regions that change: R1 or R2
- Replacement content: the failure line and the explicit hand-off to SCR-03 in `S-default`; a lapsed entitlement returns the premium line and points to SCR-10 instead
- What the user does next: open the day page to finish there, or retry the intent; the intent never writes a partial entry

## Adaptivity

- Host size limits: the returned string is composed to the declared display budget of each host before it is returned, so no host ever truncates it (`TOK-36`); the control shows four words and one confirmation line and no more
- Dark mode: the extension draws no ground, so the host's appearance decides; where the host allows the app a colour, `TOK-07` is used for a failure and no other app colour is introduced
- Largest Dynamic Type: the string reflows in the host's own type; it shortens to a complete shorter phrase rather than being cut, and the length of the answer is chosen so the longest string still fits
- VoiceOver: the returned string is one element and is read whole, label first; in the control each word is its own target with its own label and state, and the confirmation is announced once
- No scrolling and no app surface: the extension has no scroll, no navigation and no second screen to fall back on (NFR-08)

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-03 | One intent, one answer, no second question and no browsing; R2's control writes in place, and the short form answers a question that was already asked once a week |
| DD-05 | Every returned string carries its label — "steady", "energy: enough", "5 of 7 days" — and a bare number is never returned (`TOK-36`) |
| DD-07 | A missing sentence says how many days are still needed instead of what the user failed to do; no streak and no missed-day line |
| DD-04 | B02 is the sentence layer's only appearance here, and only in its declared short form |
| DD-01 (overridden) | Restated below: the host owns the chrome, so the extension draws no ground and groups nothing |
| DD-02 (overridden) | Restated below: the extension adds no accent of its own and never competes with the host's control colour |
| DD-08 (overridden) | Restated below: no tonal grouping and no second floating layer exist in the extension |

- Anti-goals measured here: no chart without a sentence — no chart and no image is returned · at most one question per screen — one intent, one answer · at most two type families — the host's type only · at most one accent per view — none drawn by the app · no numeral without a label — every count arrives inside a labelled phrase · no gradient — none · mood never carried by colour alone — the answer is a word
- Target overrides restated: DD-01 — no ground; DD-02 — no accent of the app's own; DD-08 — no tonal grouping; and DD-04 is limited to the declared short form
- Signature motifs used: the serif sentence is not used and only its declared short form appears; the today tint is absent; the dot row appears only as the labelled count inside B02's string when the sentence names one
- Anti-slop scan (style vocabulary section 5): no card stack, no badge, no decorative illustration, no centred hero, no nested container, no gradient — nothing found
- Host chrome: named as context and never redrawn — no navigation bar, no Cancel control and no background is described as belonging to the app
- Review: `mobile-ui-master` mode=review target=lowfi — HIGH fixed: no cancel or dismiss behaviour was stated (a dismissal writes nothing and leaves no half-written entry, now a row in Interactions). No BLOCKER.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-16 and to DD-03, DD-05, DD-07
- ✅ The host-provided chrome is named as context and not redrawn; the app's own regions are minimal (two)
- ✅ Every SCR-16.Bxx block sits in exactly one region (B01 and B02 in R1, B03 in R2); no element outside a block
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the target overrides, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has default, success and error, and the hand-off and cancel behaviour is described
- ✅ Extension adaptivity complete: host size limits, dark mode, largest Dynamic Type, VoiceOver
- ✅ Every returned string carries a label and is composed to the host's budget; the intent finishes without launching the app (NFR-08)
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
