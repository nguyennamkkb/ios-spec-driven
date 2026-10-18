---
spec: 03-screens/SCR-02-reminder-hour
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-02 · Reminder hour

Trace: F-05
Kind: onboarding
Surface: iphone
Status: active

## Goal

Choose the hour the reminder arrives and decide whether notifications are on, so the evening check-in happens without the app asking again.
Success metric: ≥ 80% of users who reach the step finish it with either choice, and ≥ 50% leave with the reminder on; the skip rate is recorded separately (KPI-02).
First Glance: the reminder as it will actually arrive — its words, its two actions and the hour attached to it — must win, because the user is deciding about an interruption in their evening, not about a system setting.
Value contract: one reminder at my own hour, it can record a mood or a rough day in one tap, and "not now" leaves a complete app — the reminder stays available later from settings (SCR-11).
Information budget: focal — the hour and the reminder it produces; supporting — the one reason the reminder exists and what its two actions do; contextual — the fact that the app works without it; deferred — the Live Activity and the widget (F-06, premium), which are never sold here; suppressed — any second permission, terms, ratings, and any instruction for how the system handles notifications.

## Usage context

- Persona: PER-01 on the first run, with PER-02 taking the same path; PER-01's evening is around 22:00 on the sofa, PER-02's day ends later and is less predictable (PRD §3).
- Moment and mood: step 2 of 2, reached seconds after the first entry (or after skipping it); roughly 20 seconds of patience, slightly tired, and the user has not yet seen a week of the app.
- Comes from: SCR-01, whether the first check-in was completed or skipped.
- Surface context: iPhone in hand, at the end of the first run; no system prompt is on screen until the user chooses to turn the reminder on.

## Functional blocks

Order: the reminder at the user's own hour, then the decision it supports — the decision depends on seeing the reminder, so it is read second even though it is the step's purpose.

### SCR-02.B01 · The reminder at my hour

Trace: F-05
Status: active

- Function: let the user name the hour at which a reminder would be welcome and show, at that hour, the reminder it produces — the notification's own words and its two actions — so the decision that follows is about a known interruption rather than about notifications in the abstract.
- Data: one hour value, "21:00" by default (between PER-01's 22:00 evening and PER-02's later day), with the repeat stated in words ("every evening"); the preview at that hour, "21:00 · How did today feel?", with the action labels "Log a mood" and "Rough day"; one line, "Rough day records the day without asking for a mood or a note." (UI copy); the chosen hour carried into SCR-11 later.
- Actions: change the hour, which changes the preview at once (`haptic.select` on each step of the hour); keep the default; the hour is remembered even when notifications stay off.

### SCR-02.B02 · Notifications on, or not now

Trace: F-05
Status: active

- Function: take the decision, request the system permission only after an explicit choice, and keep both outcomes complete; this block also carries the way past the step.
- Data: the reminder state ("on", "not now") and the line "The app works without it: check-ins are always here."; "Step 2 of 2".
- Actions: "Turn on the reminder" → the system notification prompt appears once; granted → the reminder is scheduled at B01's hour; denied at the system level → the reminder is stored as off and the step says so in words, with no second prompt; "Not now" → no system prompt, the step completes, the reminder stays off and remains editable in SCR-11.

## Implementation options

### Pattern research

informed-by: references/visual-research/b6-pattern-onboarding-paywall/ANALYSIS.md#Group-B

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b6 KEEP 15 | ask while showing what the reminder will look like and the hour it lands | the preview updates with the chosen hour, so the consequence is the evidence | asking for notifications without showing the reminder | yes — DD-03 (one decision), DD-06 |
| b6 KEEP 16 | every request carries its reason, the way past is visible and the app works either way | the reason beside the request and a complete skip | a wall of requests with no reason | yes — DD-06; the app keeps working when the step is skipped |
| b6 MAYBE 13 | permissions listed with a reason each | the reason-per-request structure | a list of toggles as the only control | yes for the reason line; no for a list, because this step asks for one thing |
| b6 KEEP 01 | one idea and one action per step | the way past is always reachable | a feature tour before the decision | yes — DD-06 |

### Block SCR-02.B01

| Criterion | Option A: the hour and its reminder are shown, then the decision | Option B: turn the reminder on at a default hour and edit the hour later |
|---|---|---|
| Steps for the main task | 3 interactions at most, and the user knows exactly what will arrive | 1 interaction, at an hour the user did not choose |
| Fit with DD-06 | one reading on the view — the reminder at the chosen hour — and the decision follows it | the reading is absent, so the decision is made without evidence |
| Informed by | b6 Group B (KEEP 15, 16) | b6 KEEP 16's "works either way" applied without the preview, plus the default-first rule |
| Risk / build cost | one more decision in the first run, and the preview must track the hour | cheapest to build, but a wrong hour in the first week reads as the app not listening, and the fix costs a trip to settings |
| Accessibility | the hour is a labelled value with an adjustable control; the preview wraps as text and the way past stays reachable | fewer controls, but the consequence of the choice is never stated in words |

**Choice:** A — because DD-06 makes one reading the basis of one decision, and b6 Group B's verdict is that a permission is trustworthy only when its consequence is on the same view; the default hour in B is the app's guess, while the evening belongs to the user (PER-01, PER-02).

## Delight moments

- The preview changes as the hour changes, so the user sees their own evening taking shape ("22:00 · How did today feel?") before deciding anything — the feeling is that the app is arranging to meet them rather than asking for a setting (DD-06, DD-05).
- Declining costs nothing and says so in one line; the step finishes as completely as accepting — the feeling is of being trusted with the answer (DD-07).

## Edge cases

- First launch: this is step 2 of the first run; if SCR-01 was skipped, the copy says "when you check in" and never assumes an entry exists.
- No data: no reminder has ever been scheduled; the default hour is shown as a proposal, not as a saved setting.
- A lot of data: not applicable — the step holds one hour and one decision, and nothing grows with the record.
- Error / lost permission: if the system prompt was denied earlier, the step states the reminder is off and does not ask again; the hour is kept and SCR-11 can turn it on later. No failure is shown for a choice that is allowed.
- Skipping halfway: "Not now" is the skip and completes the step with the reminder off; leaving the first run from this step also records no reminder.
- Denying notifications: the app continues unchanged — check-ins, tags and the weekly sentence do not depend on the reminder (F-01, F-03); the only loss is the evening nudge, and the copy names exactly that.
- Opening the app again before onboarding is finished: the run resumes at this step with the hour kept and the decision still open; a granted permission is never requested twice.
- The largest text size: the preview wraps as a paragraph, the hour value stays labelled, and the decision and the way past remain reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-03 | one decision: the hour produces one reminder, and on/off is that decision's outcome, not a second question; no settings list appears. |
| DD-06 | one reading on the view — the reminder at the chosen hour; the hour is its value, and no second metric (no count of notifications, no permission inventory) competes. |
| DD-07 | "Not now" is a complete answer, is never framed as a loss, and no copy counts missed reminders or warns about breaking a habit. |
| DD-02 | the accent appears only on "Turn on the reminder"; the hour control and the preview carry none. |
| DD-05 | the reminder's own words are shown instead of a description of notifications; both actions are labelled words and the way past is a word, not an icon. |

- Anti-goals respected: no chart appears (`DD-04`); one question at a time — when the reminder lands (`DD-03`); no serif is used at all, so the step stays inside one type family and the two-family limit (`DD-05`); one accent, on the turn-on action (`DD-02`); every numeral is labelled — "21:00" is an hour, "Step 2 of 2" is the step (`DD-06`); no gradient (`DD-08`); no mood is shown, and the rough-day action is named in words rather than carried by a colour (`DD-05`).
- Permission rule respected: arriving at the step requests nothing — the system prompt follows an explicit "Turn on the reminder" only, "Not now" completes the step, and the reminder is the one thing the app loses when it stays off (F-01 and F-03 do not depend on it).
- Signature motifs used: none needed, and deliberately so — the serif belongs to the daily question and the weekly sentence (TOK-10), and the today tint marks a day, which this step does not show; the reminder's own sentence carries the step instead.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` a finished batch); every pattern row says whether it fits the direction
- ✅ Direction check cites the governing DDs, every anti-goal and the signature motifs; verdict "on direction"
- ✅ `Surface:` is iphone and matches `_inventory.md`
- ✅ (Splash/onboarding) Kind is onboarding, iPhone surface only, skippable, with no terms, rating prompt or iOS how-to
- ✅ (Non-iPhone surface) not applicable — this is an iPhone screen
- ✅ Every block has `Trace:` to an F or NFR, matching `_inventory.md`
- ✅ Blocks ordered by value, with data and actions
- ✅ Comparison of 2 options with a choice and a DD-based reason
- ✅ Delight moment traced to DD
- ✅ Edge cases: first time, empty, error, plus skipping, denying, resume and the largest text size
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
