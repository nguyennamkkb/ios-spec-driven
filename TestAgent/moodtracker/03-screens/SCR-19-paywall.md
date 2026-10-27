---
spec: 03-screens/SCR-19-paywall
version: 0.12
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-19 · Paywall

Trace: F-08
Kind: main
Surface: iphone
Status: active

## Goal

Let the user choose the free tier, the monthly plan or the yearly plan, with the price, the renewal and the trial stated before anything is bought.
Success metric: the plan chosen in ≤ 3 taps; ≥ 5 % of trials convert within 30 days (KPI-04); a purchase never happens without a confirm.
First Glance: what the plan costs and when it renews, in words, because that is the information reviews say is missing.
Value contract: the user's own record never moves behind the plan — the paid tiers add tools, not access to what they already made.

## Usage context

- Persona: PER-03 (was annoyed by another app's paywall) and PER-02 (decides on price, not on features)
- Moment and mood: sceptical, comparing, willing to pay only if the terms are clear
- Comes from: `SCR-08` (the soft mention), `SCR-18` (the plan row), a feature that needs a paid tier
- Surface context: iPhone in hand, portrait; presented as a full-screen cover over the screen that asked (CR-08: the hero bleeds to every edge)

## Functional blocks

### SCR-19.B01 · The plans
Trace: F-08
Status: active

- Function: state each plan with its price, its period and what it adds.
- Data: two plans (CR-06) — Monthly ("$3.99 / month", with a "7-day trial" note) and Yearly ("$19.99 / year · ≈ $1.67/month", tagged "Best value"; CR-52); the trial length and its end date when a trial is offered.
- Actions: Monthly is pre-selected; the user may choose Yearly instead (CR-64).

### SCR-19.B02 · What the plan adds
Trace: F-08
Status: active

- Function: name the paid additions, and restate that the record stays free.
- Data: one line stating that the check-in and the month stay free, then the six additions (CR-07 · B, CR-48, CR-70, CR-72): "Unlock every Plus feature" · "Your year of colours" · "Share your month and year as an image" · "Comparisons over 90 days and a year" · "A recap of every month" · "Charts and AI reads for mood, energy and stress". "Restore purchase" sits on a raised capsule so it reads over the hero art.
- Actions: none.

### SCR-19.B03 · The renewal line
Trace: F-08
Status: active

- Function: say exactly when the price changes and how to stop it.
- Data: one line naming the renewal date and the price after it, and how to cancel.
- Actions: open the terms and the restore link.

### SCR-19.B04 · Confirm
Trace: F-08
Status: active

- Function: make the purchase explicit and reversible-looking, and never silent.
- Data: one primary action — "Choose a plan" until a row is chosen, then "Start the 7-day trial" (Monthly) or "Subscribe for $19.99 / year" (Yearly); a restore action and a terms link.
- Actions: run the StoreKit purchase; on success, raise the confirm sheet (FBK-11 · "Trial started") that states what was bought and when it renews; on cancellation, say nothing was charged.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b4_11 Headspace paywall (G2) | Trial in the headline, plan rows with the post-trial price, restore and terms above the commit | The post-trial price on the row; a visible close; restore and terms before the commit | The hero pushing the price below the fold; one badge marking the best plan | Yes — a stated price and a visible way out satisfy DD-07 |
| b4_13 (G2) | A receipt states what happened and offers a defer path | The receipt names the action, not the app's feature | Gradient celebration | Yes — DD-03 |
| b8_25 Badge detail | One earned thing stated with its reason and one action | A plain statement plus a single action | Confetti as the reward | Partly: the receipt structure fits (DD-03) |

### Block SCR-19.B01

| Criterion | Option A: one row per plan with the price and the period on each row | Option B: one highlighted plan with the others behind a link |
|---|---|---|
| Steps to compare plans | 0 — both plans are readable at once | 2 taps to see the other prices |
| Fit with DD-01 | One accent on the chosen row; no pre-filled hero | A filled hero card competes with the commit and hides the alternatives |
| Informed by | b4 G2 (11) | none — no reference hides the other plans |
| Risk / build cost | Two rows with prices from StoreKit (one auto-renewing subscription with an introductory offer, one non-consumable) | The same prices plus a reveal rule and an analytics event |
| Accessibility | Each row is one focusable element with price and period | The hidden prices are unavailable to a screen reader user in the same way |

**Choice:** A — because MKT-02 records that the subscription mechanics, not the price, drive the angriest reviews; showing both plans with their periods and the post-trial price answers the mechanics in one read, and a filled hero would spend the single accent on decoration.

## Delight moments

- The receipt after a successful purchase states what was bought, what it costs and the exact renewal date in one sentence, so nothing about the subscription is a surprise later (DD-03, DD-07).

## Image need

- paywall-header (paywall-header) — one calm image that carries "your record stays yours" without a price in it; the price is never in the picture.

## Edge cases

- First launch: reached from the soft mention on `SCR-08` or later from Settings; the trial state is empty for a first-time buyer.
- No data: a user with three days of entries sees a line naming what their record already contains before the price.
- A lot of data: not applicable; the screen shows no user data beyond a count.
- Error / lost permission: StoreKit unavailable → the screen states that plans cannot be loaded and offers a retry, with the free tier still reachable; a failed purchase states that nothing was charged; a restore finds an earlier purchase.
- Cancelling a trial: the renewal line states how, and cancelling in iOS stops the renewal.
- Largest text size: the plan rows stack their price line; the commit moves below and stays reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent on the commit; the chosen plan is marked with a check only, without a word and without a filled card |
| DD-02 | One decision — plan, or free — with the terms reachable but not demanded |
| DD-03 | Prices, periods and the renewal date are printed; no chart, no badge as the argument |
| DD-07 | No countdown, no pre-selection, restore and terms before the commit, the record never paywalled |

- Anti-goals respected: one accent family; one filled block (the commit); no gradients or glows; no nested cards; no orange text at body size; no chart without numbers.
- Signature motifs used: the number with a smaller unit for every price; the ink pill for the one verb.
- Vocabulary: PRD §8 words only — no scale is used on this screen.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric (KPI-04); First Glance and value contract stated as intent
- ✅ Image need stated (paywall-header, and the price stays in type)
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to F-08
- ✅ Blocks ordered by value: plans, additions, renewal, confirm
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03 and DD-07
- ✅ Edge cases cover first time, empty, error, cancellation
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- Presented **full screen** with the hero AST-280 bleeding to the top, left and right edges; the chosen plan is marked with a **check** only (#20).
- Under the commit, the text action **"Continue free"** (CMP-R26) closes to the free tier; ✕ in the top bar does the same (#7).

## Copy as built (CR-13, 2026-10-23)

- Title by source (CR-51): "See what moves your mood" (charts, AI read) · "Compare every period" · "Your month, in full" · "Keep your record safe" · "More ways to reset" · "See your whole year" (year, CR-70) · "Share your month and year" (share, CR-70); first addition in Semibold, e.g. "Charts and AI reads for mood, energy and stress". Yearly row with its price known: "$19.99 / year · ≈ $1.67/month" (CR-52).
- Free-week offer sheet (CR-51, Figma 103:19715): "5 days in a row" · "You showed up five days straight" · "That is enough for your charts to start saying something." · "Plus free for 7 days" · "• Your charts and AI reads, unblurred" · "• Compare every period" · "• Monthly recap and export" · "Start my free week" · "Maybe later" · "Free for 7 days, then $3.99/month. Cancel anytime."

- Header: "Restore purchase" in the top bar.
- Section title: "More from your record"; first line "Check-in and month stay free"; then "Unlock every Plus feature", "Your year of colours", "Share your month and year as an image", "Comparisons over 90 days and a year", "A recap of every month", "Charts and AI reads for mood, energy and stress".
- Plan rows: "Monthly" · "$3.99 / month" · "7-day trial"; "Yearly" · "$19.99 / year · ≈ $1.67/month" · "Best value".
- Monthly trial line, verbatim: "Free until 29 Oct 2026, then $3.99 every month. Cancel any time in iOS Settings › Subscriptions." A "Terms" link follows it.
- Monthly chosen (default): "Free for 7 days, then $3.99/month. Cancel anytime."
- Yearly chosen: "$19.99/year from today. Cancel anytime." (with an introductory offer: "Free for 7 days, then $19.99/year. Cancel anytime.")
- Plus active: header "You’re on Plus"; Monthly row "Active" with "$3.99/mo · renews 29 Nov"; Yearly row offers "Switch"; Yearly active reads "$19.99/year · renews 29 Oct"; the line reads "Renews 29 Nov 2026 at $3.99. Cancel any time in iOS Settings › Subscriptions — your record stays free."; the commit reads "Manage subscription".
- Purchase failed: "Purchase didn’t go through" · "You weren’t charged — try again." · "Retry".
- Commit labels: "Choose a plan" · "Start the 7-day trial" · "Buy for $49.99" · "Manage subscription"; the text action under it is "Continue free".
- Monthly without the introductory offer (CR-24): the line reads "$3.99 every month from today. Cancel any time in iOS Settings › Subscriptions." and the commit reads "Subscribe for $3.99"; no trial line is drawn.
- Yearly purchase receipt (CR-52): same as the Monthly receipt; with a trial the line reads "Free until 3 Nov 2026 · then $19.99/year".
- "Terms" is a tappable control while the Monthly or Yearly line is shown (nothing chosen and Plus active carry no "Terms"; CR-52), and it opens `AppConfig.termsURL` (Apple's standard EULA).
- "Continue free" is drawn in every column, including Plus active (FR-240.AC3 wins over the frame, which omits it).

### FBK-11 · Purchase done (`CMP-R21 Sheet dialog · Confirm`)

- Surface: a confirm sheet over the paywall, raised when StoreKit returns success.
- Copy, verbatim: title "Trial started" · body "Plus is on. Your record, check-in and colours stay exactly as they are." · line "Free until 29 Oct · then $3.99/mo" · primary "Great" · secondary "Manage subscription".
- Actions: "Great" closes the sheet back to the paywall as the Plus active state; "Manage subscription" opens the system subscription screen.
- The record, the check-in and the colours are named as unchanged, so the purchase never reads as a change to what the user already built.

### FBK-12 · Plans can’t load (`CMP-R23 · Plans unavailable`)

- Surface: a banner over the paywall when StoreKit cannot be reached; it is drawn over the default section, which keeps "More from your record" and its three lines behind it.
- Copy, verbatim: "Plans can’t load right now" · "The free tier still works. Try again in a moment." · "Retry" · "Nothing can be bought until plans load. Your check-in and month stay free." · "Continue free".
- Actions: "Retry" asks StoreKit again; "Continue free" closes to the free tier, which keeps working.
- The paywall is never a dead end: the free tier is named as working in the same sentence that reports the failure.

## States drawn or dropped (CR-09, 2026-10-23)

- Yearly chosen: the commit reads "Subscribe for $19.99 / year"; the line reads "$19.99/year from today. Cancel anytime." (CR-52).
- Monthly chosen is drawn by default: the Monthly row carries the check and the commit reads "Start the 7-day trial" (CR-64).
- Purchase failed is drawn as a sheet over the default: "Purchase didn’t go through" with "You weren’t charged — try again." and "Retry".
- Plus active is drawn as the manage state: the header becomes "You’re on Plus", the Monthly row is "Active", and the commit becomes "Manage subscription".
- Plans can’t load, the trial confirmation sheet and the largest-text / light-theme columns are drawn outside the paywall's own states (FBK-11, FBK-12, CR-11).
- Nothing chosen is dropped: the app preselects Monthly, so no column renders it (CR-64; kept in Figma as drawn history).

## States drawn (columns, left→right)

CR-13 (2026-10-23): the Figma build draws each state as its own column; every column below is a frame in `SCR-19` in file order, and the build wins on every conflict.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | SCR-19 · Paywall · Monthly chosen (Retro Dark) | Monthly chosen (default) | The Monthly row carries the trial line "Free until 29 Oct 2026, then $3.99 every month. Cancel any time in iOS Settings › Subscriptions."; commit "Start the 7-day trial". |
| 2 | SCR-19 · Paywall · Purchase failed (Retro Dark) | Purchase failed | Default behind a sheet: "Purchase didn’t go through" · "You weren’t charged — try again." · "Retry". |
| 3 | SCR-19 · Paywall · Plus active (manage) (Retro Dark) | Plus active | Header "You’re on Plus"; Monthly row "Active" with "$3.99/mo · renews 29 Nov"; Yearly row offers "Switch"; line "Renews 29 Nov 2026 at $3.99. Cancel any time in iOS Settings › Subscriptions — your record stays free."; commit "Manage subscription". |
| 4 | SCR-19 · Paywall · One-time chosen (Retro Dark) | Yearly chosen | The Yearly row is chosen; line "$19.99/year from today. Cancel anytime."; commit "Subscribe for $19.99 / year" (CR-52; frame name unchanged in Figma). |
| 5 | SCR-19 · Paywall · Monthly chosen · Largest text (AX adapted) · full scroll (Retro Dark) | Largest text | The default content at the largest text size, scrolled to its full height; the plan rows and the commit stay last. |
| 6 | SCR-19 · Paywall · Monthly chosen (Retro Light) | Light theme | The default content on the light ground. |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-19, SCR-19.B01…B04 |
| 0.2 | 2026-10-23 | CR-06 and CR-07 · B applied: two plans (Monthly with trial, One-time unlock), Plus additions as built in Figma, commit labels | SCR-19.B01, B02, B04 |
| 0.3 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-19 |
| 0.4 | 2026-10-23 | CR-09: states drawn / dropped | SCR-19 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-19, SCR-19.B01, SCR-19.B03, SCR-19.B04 |
| 0.6 | 2026-10-23 | CR-13 review pass 2: FBK-11 confirm sheet and FBK-12 banner copy added verbatim, check-only marking, typographic apostrophes | SCR-19, SCR-19.B04 |
| 0.7 | 2026-10-27 | CR-52: One-time unlock replaced by a Yearly subscription at $19.99 | SCR-19.B01, SCR-19.B04 |
| 0.8 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
| 0.10 | 2026-10-27 | CR-70: free line names check-in and month; "Your year of colours" leads the additions; sources year and share lead with their own headline and line | SCR-19.B02 |
| 0.11 | 2026-10-27 | CR-70: titles for the year and share sources | SCR-19.B01 |
| 0.12 | 2026-10-27 | CR-72: additions open with "Unlock every Plus feature"; export and reset tools removed; share and analysis listed | SCR-19.B02 |
