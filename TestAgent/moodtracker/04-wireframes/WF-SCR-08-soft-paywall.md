---
spec: 04-wireframes/WF-SCR-08-soft-paywall
version: 0.7
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-08-soft-paywall@0.5
updated: 2026-10-27
---

# WF-SCR-08 · Wireframe What stays free
Trace: SCR-08, DD-01, DD-02, DD-03, DD-07
Status: active

## References

- Screen: SCR-08 — state the free and paid boundary plainly, then hand the user into Today with the data they already created, without a purchase
- Surface: iphone
- Kind: onboarding, step 10 of 10, the last step; leaving without a purchase is "Go to Today", which lands on the free tier
- Governing principles: DD-07 (trust wins: the free side first, a visible exit, nothing pre-selected, no countdown) · DD-01 (one filled block, the commit) · DD-02 (one decision — enter or look at plans)
- Option chosen in step 3: A — free first, paid second, enter Today as the commit, instead of a trial-first paywall
- Step frame: the exit is the commit itself — "Go to Today" closes onboarding on the free tier, and the screen carries no second way out. `onboarding-wireframes.md` section 6 asks for a step counter, and the build draws one: a progress track (`CMP-R25`) in the top bar — one continuous bar, cream fill on the raised surface, filled to n/15 at sub-step n, with no number on it (CR-13, CR-14). The numeric "Question N of 3 · tap a word" footer is SCR-04's own and appears only there
- Handover: the flow ends on SCR-09 with the first entry already in place — the reading state, not the empty state, because a record exists

## Layout regions

- Screen margins: `space.ml` (TOK-71) on both sides and `space.l` (TOK-36) between blocks — the onboarding frames sit on the wider margin, with more air around the question than a main screen uses.
### R1 · What stays free
- Blocks: SCR-08.B01
- Priority: primary — this is the first thing read, because the fear is losing the history
- Surface: L0 none — three short lines on the page ground; a container would hold a single label (DD-05)
- Relation: reads first and sets the tone for R2; it stays on the page above the commit, so the user reads it before deciding
- Principle: DD-07

### R2 · What the paid plans add
- Blocks: SCR-08.B02
- Priority: secondary — the paid additions matter, but they never remove anything already granted
- Surface: L0 none — three lines on the ground, quieter in type than R1, with no accent surface of their own
- Relation: directly under R1 and clearly subordinate to it; no price, no trial and no countdown appear here — they live on SCR-19
- Principle: DD-02

### R3 · The commit and the way to the plans
- Blocks: SCR-08.B03
- Priority: primary — the one action that ends onboarding and hands the user into their own record, and the quieter way to the plans
- Surface: L2 primary — the commit is the only filled orange block on the step; the plan link is a text action on the ground below it (DD-01)
- Relation: always reachable without scrolling, at every text size; the commit reads after R1 and R2, never before, the handover line naming the user's own first entry sits directly above it, and the plan link never competes with it
- Principle: DD-01

Inside this region, in reading order:
- the handover line, naming the user's own first entry, directly above the commit
- the commit, the one filled orange block on the step, which closes onboarding and opens Today
- the plan link on the ground beneath it, which opens the plan screen

## Content slots

- **free-line** · text · source: what the free tier keeps · "Check in on phone, watch and Lock Screen" · "The month and the year of colours" · "No account, no ads" — one line each, at most 9 words · type TOK-30 · color TOK-04 · overflow: wraps to two lines
- **free-mark** · mark · source: that the line is part of the free tier · one filled check mark beside each of the three lines · color TOK-07 for the mark, TOK-09 for its glyph · overflow: not applicable
- **paid-line** · text · source: what the paid plans add · "Your year of colours" · "Share your month and year as an image" · "Comparisons over longer periods" (CR-70) — one line each, at most 9 words · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **handover** · text · source: what the user already has · "Your first entry is already in the month" — one line, at most 9 words, placed in R3 directly above the commit · type TOK-29 · color TOK-04 · overflow: wraps to two lines
- **today-label** · control label · source: the commit · "Go to Today" · type TOK-30 · color TOK-64 · overflow: never truncates
- **plans-label** · control label · source: the way to the plan screen · "See plans" · type TOK-30 · color TOK-05 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| today-label | tap | closes the flow, marks onboarding complete and opens SCR-09 with the first entry already in place | haptic.success TOK-52 | the user leaves with their own record, not with a purchase (DD-07) |
| plans-label | tap | opens SCR-19, where the plans, the trial and the restore live | haptic.select TOK-51 | the paid side is one tap away and never in the way |
| free-line | none — the lines are the statement, not a control | none | none | the boundary is read, not tapped |

## States

### WF-SCR-08.S-default · The boundary is stated
- R1 lists the free side first, R2 the paid additions, R3 holds the commit and the plan link
- No price, no trial and no countdown appear on this step — they belong to SCR-19, after a week of use (DD-07)
- The handover line names the user's own first entry, so the last step ends on what they made rather than on an ask

### WF-SCR-08.S-empty · The first entry was not saved
- R1 and R2 keep their statements; the handover line names that the first entry was not saved and points back to SCR-04
- R3 still opens Today: the user is never held here for a record they never made

### WF-SCR-08.S-error · The plans could not be loaded
- R1 and R2 keep their statements; the step shows no price it cannot stand behind
- R3 still hands over to Today, and SCR-19 reports the failure with a retry when the user goes there
- Nothing about the free tier changes, and nothing is asked of the user twice

## Adaptivity

- Largest Dynamic Type: R1's three lines wrap to two lines each; the commit moves below them and stays reachable; R3 stays reachable and nothing is truncated
- Smallest supported screen: R1 and R3 are kept first; R2's additions wrap rather than shrink, and the plan link stays below the commit
- Dark mode: the free lines use TOK-04 on TOK-01 and their check marks keep their accent ground, so they stay visible against the dark page; the paid lines stay one step back at TOK-05
- VoiceOver: reading order R1 → R2 → R3; each free line announces its claim and "free"; R3 announces "Go to Today" and then "See plans", neither read as "button" alone
- Reduce Motion: nothing moves on this step; the handover appears instantly and no plan card animates in

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One filled block on the step, R3; the plans are words, not accent surfaces |
| DD-02 | One decision — enter or look at plans — and the plans themselves are deferred to SCR-19 |
| DD-03 | The boundary is stated as words and the handover as a sentence; nothing is charted and nothing is counted down |
| DD-05 | No card on the step: the free side, the paid additions and the commit with its plan link are three separate things on the ground |
| DD-07 | Trust wins: the free side is stated first, the exit is the commit, nothing is pre-selected, no price and no countdown |

- Anti-goals respected: one accent family (orange plus the neutrals); one filled block (R3); no gradient and no glow; no card, so no nested card and no card holding a lone label; no orange text below large size; one type family; no chart, so no chart without numbers.
- Signature motifs used: the deep-orange pill as the one verb button (R3).
- Vocabulary: PRD §8 words only — no scale appears on this step; the feature names are the PRD's own (check-in, month, year, insight comparisons, export and backup, the extra tools).
- Anti-slop scan (style vocabulary section 5): none found — the step is two short lists, one line and one button; no card soup, no decorative icon, no gradient, no badge, no centred-everything.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the value contract holds (what stays free wins the first glance), the primary decision is clear and the exit is one tap, and the commit stays reachable at the largest text size.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-08 and DD-01, DD-02, DD-03, DD-07
- ✅ (Onboarding) Meets section 6 of onboarding-wireframes.md: one idea on the step, a primary action whose label names what happens, a visible exit that lands on the free tier, and a way back; the step counter the rule asks for is the continuous progress track in the top bar (filled to n/15), which carries no number (CR-14)
- ✅ Every SCR-08.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3, where the commit and the plan link are one block; nothing sits outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Onboarding · Free & paid (Retro Dark) | WF-SCR-08.S-default | baseline: R1 free list, R2 Plus list, R3 the commit and See plans |
| 2 | Onboarding · Free & paid · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | both lists run taller in one column, the commit and plan link below the fold |
| 3 | Onboarding · Free & paid (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-08, SCR-08.B01…B03 |
| 0.2 | 2026-10-20 | SCR-08.B03 merged into one region (R3, the commit and the two ways past it); the progress region is renumbered and every cross-reference updated | WF-SCR-08, SCR-08.B03 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-08, WF-SCR-08.S-default |
| 0.3 | 2026-10-23 | CR-13 review pass 2: the Close control removed (the commit is the exit), step counter dropped | WF-SCR-08 |
| 0.5 | 2026-10-24 | CR-17: the track is named without measurements | WF-SCR-08 |
| 0.6 | 2026-10-27 | CR-63: step 10 of 10, track filled to n/15 | WF-SCR-08 |
| 0.7 | 2026-10-27 | CR-70: paid lines updated | WF-SCR-08 |
