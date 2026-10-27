---
spec: 04-wireframes/WF-SCR-06-reminder-priming
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-06-reminder-priming@0.7
updated: 2026-10-27
---

# WF-SCR-06 · Wireframe A reminder, if you want one
Trace: SCR-06, DD-01, DD-02, DD-03, DD-07
Status: active

## References

- Screen: SCR-06 — let the user pick a reminder time and, only if they pick one, open the system notification alert once
- Surface: iphone
- Kind: onboarding, step 6 of 10; skippable, default 21:00
- Governing principles: DD-07 (trust wins: no pre-checked permission, no repeated prompt, no dark-pattern urgency) · DD-02 (one question — when, if at all) · DD-03 (the first occurrence is stated as a time, not implied)
- Option chosen in step 3: A — prime the permission here with one labelled time, instead of asking at launch
- Step frame: "Not now" is the deferral and is always visible while the step is open. `onboarding-wireframes.md` section 6 asks for a step counter, and the build draws one: a progress track (`CMP-R25`) in the top bar — one continuous bar, cream fill on the raised surface, filled to n/15 at sub-step n, with no number on it (CR-13, CR-14). The numeric "Question N of 3 · tap a word" footer is SCR-04's own and appears only there
- Image: AST-03, the `onb-spot` surface, one small picture beside the sentence that states the cost; the times themselves stay native

## Layout regions

- Screen margins: `space.ml` (TOK-71) on both sides and `space.l` (TOK-36) between blocks — the onboarding frames sit on the wider margin, with more air around the question than a main screen uses.
### R1 · The cost, the times and the next occurrence
- Blocks: SCR-06.B01
- Priority: primary — the cost is the thing to read before anything else, because the fear here is being nagged, and the times are the only objects competing for the tap
- Surface: L0 none — the question, the cost line and the spot picture sit on the page ground, and the four times are independent with their own state; a container would be a card around four buttons (DD-05)
- Relation: reads first; R2 opens the system alert, R3 defers it
- Principle: DD-07

Inside this region, in reading order:
- the question and the cost line, with the spot picture beside them, stating what the reminder is and is not
- four independent times — each with its own state, with 21:00 marked as the suggestion before any tap
- the next occurrence, one line that names the exact first landing

### R2 · Turn on the reminder
- Blocks: SCR-06.B02
- Priority: primary — the one action that opens the system alert and schedules the reminder
- Surface: L2 primary — the only filled orange block on the step (DD-01)
- Relation: always reachable without scrolling, at every text size; it carries the chosen time in its label, and it is the only place the system alert is triggered
- Principle: DD-01

### R3 · Not now
- Blocks: SCR-06.B03
- Priority: secondary — a real way past the request, quieter than the commit
- Surface: L0 none — a text action on the ground
- Relation: never competes with R2; it states that the reminder can be turned on later in Settings
- Principle: DD-07

## Content slots

- **question** · text · source: the step's headline · "One reminder a day." — one line, 4 words · type TOK-26 · color TOK-04 · overflow: wraps to two lines at the largest text size, never truncated
- **cost** · text · source: what the reminder is and is not · "Nothing else. We’ll ask iOS once." — one line, 5 words · type TOK-29 · color TOK-04 · overflow: wraps to two lines
- **spot** · image · AST-223 · spot · inset · 1:1 · surface: `onb-spot` · concept: one hand bell ringing once and stopping, so a reminder is a single quiet nudge · pattern: V7 · coverage: the bell and its motion arc fill 72 % of the width and 78 % of the height of the frame in the lower middle, the upper quarter stays plain ground · text zone free: the upper quarter of the frame, where the cost line sits · native layers: none · alt: a hand bell ringing once, with a short motion arc beside it
- **time-word** · control label · source: one of four reminder times with its period word · "08:00 Morning" · "12:30 Midday" · "18:00 Evening" · "21:00 Night · suggested" — a clock value with one word beside it · type TOK-30 for the clock value, TOK-31 for the period word · color TOK-04 · overflow: never truncates
- **next-occurrence** · text · source: when the first reminder lands · "Next: today at 21:00" — a clock value with its date · type TOK-29 · color TOK-04 · overflow: wraps to two lines
- **turn-on-label** · control label · source: the action that opens the system alert · "Turn on the 21:00 reminder" — at most 24 characters, the time inside it follows the choice · type TOK-30 · color TOK-64 · overflow: never truncates
- **not-now-label** · control label · source: the deferral and what it promises · "Not now — turn it on later in Settings" — one line, as drawn · type TOK-30 · color TOK-05 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| time-word | tap | chooses the time; the choice is stated as a clock value and R1 names the exact first occurrence | haptic.select TOK-51 | the user sees when the first one lands, not the word "daily" (DD-03) |
| turn-on-label | tap | opens the system notification alert once and the step waits for the answer | haptic.select TOK-51 | the request comes after the time is understood, never at launch (DD-07) |
| not-now-label | tap | advances to SCR-29 with the default time stored and no alert shown | haptic.select TOK-51 | declining costs nothing and is never asked twice from this screen (DD-07) |
| back | tap on the system back control | returns to SCR-05 with the chosen time kept in memory | none | every step has a way back (onboarding rule) |

## States

### WF-SCR-06.S-default · The time is offered
- R1 states the cost, shows the spot picture, offers the four times with 21:00 marked as the suggestion, and shows the next occurrence once a time is chosen; R2 offers the alert; R3 offers the deferral
- No alert has been shown yet: the app spends its one system prompt here, at the moment the time is understood (DD-07)
- Nothing is pre-checked as a permission: a time is a preference, an alert is a request, and the user makes both in the open

### WF-SCR-06.S-permission · The system alert is on screen
- The step stays behind the system alert; the app draws no dialog of its own and describes none
- No in-app skip is visible while the alert is up: the user answers the system alert, and there is no second prompt behind it (onboarding rule)
- R2 and R3 keep their state, so nothing shifts when the alert closes

### WF-SCR-06.S-success · The user allowed notifications
- R2 becomes a short confirmation that one reminder a day is scheduled at the chosen time, and the flow continues to SCR-29
- R3 is no longer needed: the deferral is not offered to someone who has already said yes, and the alert is never requested again from this screen

### WF-SCR-06.S-error · The user declined notifications
- R2 states that reminders are off and that the reminder can be turned on in Settings; the flow continues to SCR-29 with the feature off
- R3 stays available, so the step can also be left without a reminder at all
- Declining is not a dead end: the rest of onboarding is unaffected, the app never asks again from this screen, and the stored time is kept for Settings (DD-07)

- There is no empty state: the four times always offer a value, and declining the request is "Not now" rather than a missing value

## Adaptivity

- Largest Dynamic Type: R1's times stack in two rows and its cost line wraps; R2 and R3 stay reachable without scrolling; the spot picture may be dropped before the cost line is
- Smallest supported screen: R1's cost line and R2 are kept first; R1's times wrap into two rows rather than shrinking below the touch target
- Dark mode: the question, the cost line and the time words use TOK-04 on TOK-01; the spot picture keeps its own ground, so it separates from the page instead of glowing
- VoiceOver: reading order R1 → R3 → R2; the times announce "08:00 Morning" and "21:00 Night, suggested", the chosen one adds "selected"; R2 announces its full label "Turn on the 21:00 reminder"; the system alert belongs to the system and is announced by it
- Reduce Motion: nothing moves on this step; the spot picture is a still image and the chosen time appears instantly

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | The accent sits on the single action that triggers the alert (R2); the times and the deferral stay quiet |
| DD-02 | One question — when, if at all — and one picture that only explains the cost |
| DD-03 | The first occurrence is stated as a clock value, not implied by the word "daily" |
| DD-05 | No card on the step: the question with its times and its occurrence, the commit and the deferral are three separate things, not one group |
| DD-07 | Trust wins: no pre-checked permission, one system prompt only, a visible way out, and a declined request never blocks the flow |

- Anti-goals respected: one accent family (orange plus the neutrals); one filled block (R2); no gradient and no glow; no card, so no nested card and no card holding a lone label; no orange text below large size; one type family; no chart, so no chart without numbers; no urgency, no countdown, no dark pattern.
- Signature motifs used: the deep-orange pill as the one verb button (R2); the number with a smaller unit in the time line (R1).
- Vocabulary: PRD §8 words only — no scale appears on this step; the times are clock values and the words are the PRD's own feature names.
- Anti-slop scan (style vocabulary section 5): none found — the step is one headline, one cost line, one picture, four times, one line and one button; no card soup, no decorative icon, no gradient, no centred-everything.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the value contract holds (the cost is stated before the request), the decline path stays a first-class outcome with a way on, and the commit stays reachable at the largest text size.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-06 and DD-01, DD-02, DD-03, DD-07
- ✅ (Onboarding) Meets section 6 of onboarding-wireframes.md: one idea on the step, a primary action whose label names what happens, a visible deferral, and a way back; the step counter the rule asks for is the continuous progress track in the top bar (filled to n/15), which carries no number (CR-14)
- ✅ (Permission step) Has S-default, S-permission, S-success and S-error; the system alert is never described by the app, and declining still continues to the next step
- ✅ Every SCR-06.Bxx block sits in exactly one region — B01 in R1, where the cost, the times and the next occurrence are one reading, B02 in R2, B03 in R3; nothing sits outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ The one image slot names AST-03, the `onb-spot` surface, its aspect, coverage, free text zone, native layers and alt text
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (permission, success, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Onboarding · Reminder (Retro Dark) | WF-SCR-06.S-default | baseline: R1 four times, R2 turn on, R3 later |
| 2 | Onboarding · Reminder · Permission denied (Retro Dark) | WF-SCR-06.S-error | R1 gains a banner row above the times — the wireframe has none; the status line above the footer is not drawn in this column (CR-17) |
| 3 | Onboarding · Reminder (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |
| 4 | Onboarding · Reminder · Set (success) (Retro Dark) | WF-SCR-06.S-success | R2 swaps to a confirmed line and a plain Continue |
| 5 | Onboarding · Reminder · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | the time list runs taller, R2 and R3 sit below the fold |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-06, SCR-06.B01…B03, AST-03 |
| 0.2 | 2026-10-20 | SCR-06.B01 merged into one region (R1, the cost, the times and the next occurrence); the regions after it are renumbered and every cross-reference updated | WF-SCR-06, SCR-06.B01 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-06, WF-SCR-06.S-default, WF-SCR-06.S-error, WF-SCR-06.S-success |
| 0.3 | 2026-10-23 | CR-13 review pass 2: drawn headline and support split, period words on the times, no reminder row, one-line "Not now", step counter dropped | WF-SCR-06 |
| 0.5 | 2026-10-24 | CR-17: denied column draws no status line, track named without measurements | WF-SCR-06.S-error |
| 0.6 | 2026-10-27 | CR-63: step 6 of 10, track filled to n/15; every way out leads to SCR-29 | WF-SCR-06, WF-SCR-06.S-success, WF-SCR-06.S-error |
