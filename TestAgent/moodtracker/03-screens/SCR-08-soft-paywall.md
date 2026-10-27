---
spec: 03-screens/SCR-08-soft-paywall
version: 0.7
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-08 · What stays free

Trace: F-08
Kind: onboarding
Surface: iphone
Status: active

## Goal

State the free and paid boundary plainly, then hand the user into Today with the data they already created — without a purchase.
Success metric: ≥ 90 % reach Today from this step; ≤ 10 % of first-run users buy here (the trial belongs to `SCR-19`, after a week of use); the free tier is reachable in one action.
First Glance: what remains free — the whole record and the check-in — because MKT-03 says users fear losing their history.
Value contract: nothing they have made so far is behind this screen; the paid plans add features, never access to their own record.

## Usage context

- Persona: PER-03 (previous bad experience with a paywall) and PER-02 (sceptical of subscriptions)
- Moment and mood: has done the work, is now suspicious of the ask
- Comes from: `SCR-07`
- Surface context: iPhone in hand, portrait; tenth and last step of ten; skippable by closing to the free tier

## Functional blocks

### SCR-08.B01 · The free side stated first
Trace: F-08
Status: active

- Function: name exactly what the free tier keeps, in the user's terms.
- Data: three short lines — check-in on phone, watch and Lock Screen; the month of colours; no account, no ads (CR-70).
- Actions: none; this is the first thing read.

### SCR-08.B02 · What the paid plans add
Trace: F-08
Status: active

- Function: list the paid additions without removing anything already granted.
- Data: three additions — the year of colours, sharing the month and year, and comparisons over longer periods (CR-70); each with one line.
- Actions: none on this step; the plans themselves live on `SCR-19`.

### SCR-08.B03 · Enter Today
Trace: F-08
Status: active

- Function: hand over to the app with the first entry already in place.
- Data: one primary action "Go to Today"; one secondary line "See plans" that defers to `SCR-19`.
- Actions: close the flow, mark onboarding complete, open `SCR-09`.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b4_11 Headspace paywall (G2) | Trial stated in the headline, plan rows with post-trial price, restore and terms before the commit | Post-trial price on the row; a visible close; restore and terms before committing | Hero pushing the price below the fold | Yes — stated price and a close satisfy DD-07 |
| b4_13 (G2) | A receipt of what was done, plus a defer path | A secondary defer path beside the primary | Gradient celebration | Yes — DD-03 |
| b8_25 Badge detail | One earned thing stated with its date and one action | The plain statement of what was earned | Confetti | Partly: receipt structure fits, celebration does not (DD-07) |

### Block SCR-08.B01

| Criterion | Option A: free first, paid second, enter Today as the commit | Option B: trial-first like a standard paywall |
|---|---|---|
| Steps to reach Today | 1 tap on the commit | 1 tap on close, after reading a price |
| Fit with DD-01 | The accent sits on "Go to Today" | The accent sits on a purchase, competing with the user's own record |
| Informed by | b4 G2 (11, 13) | b4 11 only |
| Risk / build cost | Same screen, different copy order | Same |
| Accessibility | One primary and one secondary; both labelled with outcomes | Two competing primaries; the exit is an icon |

**Choice:** A — because MKT-03 records that a paywall before any value reads as betrayal, and the direction's DD-07 puts trust above growth; a trial-first layout would spend the accent on a purchase the user did not come for.

## Delight moments

- The step closes with the user's own first entry named ("Your Thursday is already in the month"), so the handover feels earned rather than gated (DD-03).

## Image need

- none — the boundary is a list of words; an image beside a price would soften a decision that has to stay legible.

## Edge cases

- First launch: the only time this step appears.
- No data: if the first entry was not saved, the handover names that and points back to `SCR-04` instead of pretending.
- A lot of data: not applicable.
- Error / lost permission: if StoreKit cannot load products, the step still hands over to Today and `SCR-19` reports the failure with retry.
- Skipped halfway: closing the step is the skip and lands on the free tier.
- Largest text size: the three free lines wrap; the commit moves below them and stays reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One filled block: "Go to Today". Plans are words, not accent surfaces |
| DD-02 | One decision — enter or look at plans — with the plans deferred to their own screen |
| DD-03 | The boundary is stated as words and numbers, not as a chart or a badge |
| DD-07 | Trust wins: the free side is stated first, the close is visible, nothing is pre-selected, no countdown |

- Anti-goals respected: one accent family; one filled block; no gradient or glow; no nested cards; no orange text at body size; no chart without numbers.
- Signature motifs used: the ink pill for the commit; the number with a smaller unit for any plan value (on `SCR-19`, not here).
- Vocabulary: PRD §8 words only — no scale is used; the feature names are the PRD's own.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); no scale is used
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone, matches `_inventory.md`
- ✅ Kind onboarding, soft paywall after value, skippable, no terms beyond a "restore and terms" line deferred to `SCR-19`
- ✅ Every block traces to F-08
- ✅ Blocks ordered by value: free first, additions second, exit third
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error, skip
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## States drawn or dropped (CR-09, 2026-10-23)

- Drawn: three frames — the default step, its largest-text adaptation and one Retro Light frame.
- Dropped: "entry not saved" (SCR-05 blocks the flow before this step) and "plans can't load" (no prices are shown here).

## Copy as built (CR-10, 2026-10-23)

- Title "Your record stays free." · support "Your check-ins and your month never sit behind a paywall." · "Free, always": "Check in on phone, watch & Lock Screen" · "Your month of colours" · "No account. No ads." · "Plus adds": "Your year of colours" · "Share your month and year as an image" · "Comparisons over longer periods" · closing line "Your Thursday is already in the month." · commit "Go to Today" · secondary "See plans".

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section 08 of the Figma file; the default state is the first column. A screen may therefore have several state screens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-08 · Onboarding · Free & paid (Retro Dark)` | default | — |
| 2 | `SCR-08 · Onboarding · Free & paid · Largest text (AX adapted) · full scroll (Retro Dark)` | largest text | free and paid lists grow and the screen scrolls; both actions stay reachable |
| 3 | `SCR-08 · Onboarding · Free & paid (Retro Light)` | light theme | same copy and layout on the light palette |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-08, SCR-08.B01…B03 |
| 0.2 | 2026-10-23 | CR-09: states drawn / dropped | SCR-08 |
| 0.3 | 2026-10-23 | CR-10: copy as built in Figma | SCR-08 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-08 |
| 0.6 | 2026-10-27 | CR-63: tenth and last step of ten | — |
| 0.7 | 2026-10-27 | CR-70: free list keeps the month; Plus adds the year, sharing, comparisons | SCR-08.B01, SCR-08.B02 |
