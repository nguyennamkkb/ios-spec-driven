---
spec: 04-wireframes/WF-SCR-19-paywall
version: 0.8
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-19-paywall@0.6
updated: 2026-10-24
---

# WF-SCR-19 · Wireframe Paywall
Trace: SCR-19, DD-01, DD-02, DD-03, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-19` wins (Figma is the source of truth).

## References

- Screen: SCR-19 — let the user choose the free tier, the monthly plan or the one-time unlock, with the price, the renewal and the trial stated before anything is bought
- Surface: iphone
- Governing principles: DD-01 (one accent on the commit, the chosen plan marked with a check only, never a word and never a filled card) · DD-02 (one decision — plan, or free — with the terms reachable but not demanded) · DD-03 (prices, periods and the renewal date are printed, no badge as the argument) · DD-07 (no pre-selection, no countdown, restore in the top bar and the terms above the commit, the record never paywalled)
- Option chosen in step 3: A — one row per plan (two plans, CR-06) with the price and the period on each row; one highlighted plan with the others behind a link was refused because the subscription mechanics, not the price, drive the angriest reviews

## Layout regions

### R1 · The header art and the plans
- Blocks: SCR-19.B01
- Priority: primary — First Glance is what the plan costs and when it renews, and both prices are readable at once; the picture above them sets the aspiration but is not the argument
- Surface: L2 primary — one white card on TOK-42 holds the one group, the two plans, as plain rows with a hairline separator (TOK-11); the card is not filled, so the single accent can stay on the commit; the picture above it is the one image-led part of the sheet and fades into the cream ground before the card, so no price is ever read over art
- Relation: R1 sits at the top of the sheet, above R2; the picture ends where the plans begin and never pushes the price and the period out of the first glance, and the price is never in the picture
- Principle: DD-03

Inside this region, in reading order:
- the picture — twelve small calendar months, each with its own filled days, fading into the cream ground
- the two plan rows (Monthly, One-time unlock) in one card, each carrying its own name, its price and its period, with the trial on its own row when a trial is offered, and no row marked as chosen when the sheet opens

### R2 · What stays free, and what the paid tier adds
- Blocks: SCR-19.B02
- Priority: secondary — one line states that the user's own record stays free, then three lines name the additions
- Surface: L0 none — four lines of type on the ground; a container would frame a list of words that need no frame
- Relation: R2 sits under R1 and answers the question the rows raise, which is what the money buys; the free line comes first, because what the user already owns is read before what the money adds, and the three additions follow it under the section title "More from your record"
- Principle: DD-07

### R3 · The renewal line and the links it carries
- Blocks: SCR-19.B03
- Priority: primary — the renewal date and the price after it are the information reviews say is missing, so they are not small print; "Terms" below it is the quietest action on the sheet
- Surface: L0 none — one line of type on the ground, in the secondary text colour, readable without being a heading, with the "Terms" link under it as a text action
- Relation: R3 sits under R2 and directly above R4, so the terms are the next thing the eye reaches before the money; "Restore purchase" is not here — it stands in the top bar with the sheet's close control, so an earlier purchase is found before any price is read as a new charge
- Principle: DD-03

### R4 · The free tier and the commit
- Blocks: SCR-19.B04
- Priority: primary — the one action that spends money, and the only filled orange thing on the sheet
- Surface: L2 primary — the deep-orange pill on TOK-62 with its white label (TOK-64); the one filled block of this screen (DD-01); the free-tier action above it is a text action on the ground, so the way out is never mistaken for a price
- Relation: R4 sits at the foot of the sheet, below everything the user must read first, and it is never scrolled away; the free-tier action stands directly above the commit as the other way out of the same decision, so the user's own record never moves behind the plan; the commit label names the chosen plan's action
- Principle: DD-01

## Content slots

- **header-art** · image · AST-05 · the year's own record · inset · 4:3 · surface: `paywall-header` · concept: twelve small calendar months, each with a different number of filled day cells, so what a year of the user's own record looks like is the picture, never a trophy · pattern: in-app · coverage: the twelve pages span 92 % of the width and 80 % of the height, the lower fifth of the frame stays plain ground · the band above the plan rows is free of type, so the price is never read over the art · native layers: the plan rows, the price, the trial terms, the restore link and the sheet's close control are native over it · alt: twelve small calendar pages in three rows, each with a different number of filled day cells
- **record-line** · text · source: the size of the record the user already holds · "3 entries so far", one line · type TOK-29 · color TOK-05 · overflow: wraps to two lines
- **plan-name** · text · source: the plan's own name · one of Monthly · One-time unlock · type TOK-30 · color TOK-04 · overflow: never truncates
- **plan-price** · numeral with unit · source: the price StoreKit returns for this plan · "$3.99", the unit beside it in the caption style · type TOK-27 · color TOK-04 · overflow: never truncates
- **plan-period** · text · source: the period the price covers · one of per month · once, no renewal · type TOK-31 · color TOK-05 · overflow: never truncates
- **plan-trial** · text · source: the trial length and the date it ends, when a trial is offered · "7-day free trial, ends 20 April", one line · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **plan-state** · mark · source: the plan the user marked · one accent check in TOK-07, and nothing beside it — the row is chosen by the check alone, never by colour alone and never by a word; empty when no plan is marked, because nothing is chosen for the user (DD-07)
- **additions-line** · text · source: the three paid additions of F-08 (CR-07 · B), under the section title "More from your record" · one line each: "Unlock every Plus feature" · "Your year of colours" · "Share your month and year as an image" · "Comparisons over 90 days and a year" · "A recap of every month" · "Charts and AI reads for mood, energy and stress" (CR-70, CR-72) · type TOK-30 · color TOK-04 · overflow: wraps to two lines
- **free-line** · text · source: the fixed statement that the record stays free, printed above the three additions · "Check-in and month stay free", one line · type TOK-29 · color TOK-04 · overflow: wraps to two lines
- **renewal-line** · text · source: the renewal date, the price after it and how to stop it · "Free until 29 Oct 2026, then $3.99 every month. Cancel any time in iOS Settings › Subscriptions." for Monthly; "$49.99 once — no renewal, nothing to cancel. Plus stays on this Apple ID." for One-time · up to three lines · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **terms-label** · control label · source: the name of the document, following the renewal line · "Terms" · type TOK-30 · color TOK-04 · overflow: never truncates
- **restore-label** · control label · source: the action that finds an earlier purchase, in the top bar beside the close control · "Restore purchase" · type TOK-30 · color TOK-04 · overflow: wraps to two lines
- **free-label** · control label · source: the way to keep using the app for nothing · "Continue free" · type TOK-30 · color TOK-04 · overflow: never truncates
- **commit-label** · control label · source: the action of the chosen plan · "Choose a plan" until a row is marked, then "Start the 7-day trial" (Monthly) or "Buy for $49.99" (One-time unlock) · type TOK-30 · color TOK-64 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| plan-row | tap | the row is marked with a check and the commit label becomes that plan's action | haptic.select TOK-51 | the choice is explicit and visible, and nothing is chosen for the user (DD-07) |
| commit-label | tap | the StoreKit purchase starts and the system sheet asks the user to confirm | haptic.select TOK-51 | no purchase happens silently and the price is stated twice before the charge (DD-07) |
| restore-label | tap | an earlier purchase is found and the plan is restored, and the sheet closes with a receipt | haptic.success TOK-52 | a user who already paid never pays twice (DD-07) |
| terms-label | tap | the terms open | motion.transition TOK-49 | the terms are reachable before the commit, not after it (DD-03) |
| free-label | tap | the sheet closes and the app continues on the free tier with the whole record intact | none | the free tier is always reachable, and the user's own record never moves behind the plan (DD-07) |
| header-art | tap | nothing — the picture carries meaning, not action | none | the art says what a year of the record looks like; the price stays in type where it can be read (DD-03) |

## States

### WF-SCR-19.S-default · The two plans, none chosen
- R1 prints both rows with their price and their period; no row is marked, and the sheet says so by marking nothing
- The commit in R4 carries the words "Choose a plan" and is not tappable until a row is marked; the free tier in R4 is one tap away at all times
- The picture in R1 carries no price, and R2's first line states that the record stays free, before the three additions
- A trial is offered as a line on the row, never as a banner above the price

### WF-SCR-19.S-empty · No trial is offered
- The trial line is withdrawn from the row and the price is printed directly
- The renewal line is shortened to the price after the trial, or to the single charge of the one-time unlock
- Nothing else changes: the two rows, the additions and the free line stay as they are

### WF-SCR-19.S-error · The plans cannot be loaded, or the purchase failed
- When StoreKit cannot be reached, R1 states that the plans cannot be loaded and offers one retry; the free tier in R4 stays reachable, so the user is never held at a door
- When a purchase fails, the sheet states that nothing was charged, and the chosen row stays marked so the user may try again
- The chosen plan, the price and the renewal date stay printed; a failure never leaves the terms in doubt

### WF-SCR-19.S-success · The purchase went through
- The sheet states in one sentence what was bought, what it costs and the exact renewal date, and offers the way to manage the plan
- The record is untouched by the purchase, and the screen closes to the place it came from
- The receipt is type on the ground; there is no celebration and no confetti (DD-07)

## Adaptivity

- Largest Dynamic Type: each plan row stacks its price and its period on two lines, R2's lines wrap, the commit moves lower and stays reachable without scrolling the terms away
- Smallest supported screen: R1 and R4 are kept first, the header art may be dropped rather than squeezed, and both prices stay on the screen together
- Dark mode: the art keeps its own cream ground so the picture and the type separate; the plan rows use the dark card ground TOK-02 and the price keeps TOK-04 on TOK-01
- VoiceOver: reading order R1 → R2 → R3 → R4; each plan row announces its name, its price, its period, the trial when there is one, and whether it is chosen; the picture is announced by its alt description, and the commit announces its full label rather than "button"
- Reduce Motion: the sheet appears with a cross-fade (TOK-49), and the header art does not move

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One filled block, the commit in R4; the chosen plan is marked with a check only, without a word and without a filled card, and the other row stays ink |
| DD-02 | One decision — plan, or free — with the terms, the restore and the free tier reachable but never demanded before the choice |
| DD-03 | The price, the period, the trial, the renewal date and the price after it are all printed; there is no chart and no badge used as the argument |
| DD-07 | Monthly is pre-selected, there is no countdown and no fake urgency, "Restore purchase" stands in the top bar and the terms above the commit, and the user's own record is never paywalled |

- Anti-goals respected: one accent family, the orange is the only hue besides the neutrals; exactly one filled block on the sheet, the commit; no gradient and no glow, the art is a flat duotone; no nested card, and the plan rows are not cards inside the group card; no orange text at body size, the price is ink; two type families; no chart without numbers — there is no chart.
- Signature motifs used: the number with a smaller unit for every price; the deep-orange pill as the one verb button; the calendar month as the recurring object in the header art.
- Vocabulary: PRD §8 words only — no scale appears on this screen, and the plan names are the ones F-08 defines.
- Anti-slop scan (style vocabulary section 5): none found — no crown, no ribbon and no diamond in the art, one small "Best value" note on the One-time row (CR-06) and nothing louder, no countdown ring, no gradient celebration after the purchase, and the free tier is a plain link rather than a footnote.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; both prices and the renewal date are readable in one glance, the commit is never ambiguous, and the exit is visible before the money.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-19 and DD-01, DD-02, DD-03, DD-07
- ✅ Every SCR-19.Bxx block sits in exactly one region — B01 in R1, where the picture and the two plan rows are one group, B02 in R2, where the free line opens and the three additions follow it, B03 in R3, where the renewal line and its "Terms" link stand together ("Restore purchase" lives in the top bar, outside the regions), B04 in R4, where the free tier and the commit are one decision; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, error, success)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ The image slot names AST-05, the `paywall-header` surface, the pattern, the coverage, the free text zone, the native layers and the alt text, and no price is in the picture
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Paywall · Monthly chosen (Retro Dark) | WF-SCR-19.S-default | baseline: R1 plans, R2 what Plus adds, R3 renewal, R4 commit |
| 2 | Paywall · Nothing chosen (Retro Dark) | Retired (CR-64) | Monthly is pre-selected; this column no longer renders |
| 3 | Paywall · Purchase failed (Retro Dark) | WF-SCR-19.S-error | R4 gains an error line and Retry under the button |
| 4 | Paywall · Plus active (manage) (Retro Dark) | WF-SCR-19.S-success | R2 and R3 swap to a renewal line and Manage subscription |
| 5 | Paywall · One-time chosen (Retro Dark) | — (not drawn) | R3 swaps to the once-only line; R4 reads Buy, no renewal |
| 6 | Paywall · Monthly chosen · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | the plan cards stack, R3 and R4 sit below the fold |
| 7 | Paywall · Monthly chosen (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-19, SCR-19.B01…B04, AST-05 |
| 0.2 | 2026-10-20 | SCR-19.B01, B02 and B03 each merged into one region (R1 the picture with the plans, R2 the additions, R3 the renewal line with its links) and the quiet exits folded into R4 with the commit; the regions are renumbered and every cross-reference updated | WF-SCR-19, SCR-19.B01, SCR-19.B02, SCR-19.B03, SCR-19.B04 |
| 0.3 | 2026-10-23 | CR-06 and CR-07 · B applied: two plans, "Best value" note on One-time, renewal and commit copy as built, Plus additions as built in Figma | WF-SCR-19 |
| 0.4 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-19 supersede conflicting slots | WF-SCR-19 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-19, WF-SCR-19.S-default, WF-SCR-19.S-error, WF-SCR-19.S-success |
| 0.5 | 2026-10-23 | CR-13 review pass 2: two plans and both prices (no Annual left), free line first then the three additions, "Continue free", restore in the top bar, the full one-time sentence, check-only marking | WF-SCR-19, WF-SCR-19.S-default |
| 0.7 | 2026-10-27 | CR-70: additions and free line updated | WF-SCR-19 |
| 0.8 | 2026-10-27 | CR-72: additions open with "Unlock every Plus feature"; export and reset tools removed | WF-SCR-19 |
