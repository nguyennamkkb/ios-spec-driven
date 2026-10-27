---
spec: 04-wireframes/WF-SCR-05-insight-receipt
version: 0.7
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-05-insight-receipt@0.6
updated: 2026-10-27
---

# WF-SCR-05 · Wireframe Your first reading
Trace: SCR-05, DD-01, DD-02, DD-03
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-05` wins (Figma is the source of truth).

## References

- Screen: SCR-05 — show the user's own check-in read back as a sentence and as the start of a month of colour
- Surface: iphone
- Kind: onboarding, step 5 of 10; skippable, the saved entry is kept either way
- Governing principles: DD-03 (the number and the sentence stay primary, the field supports them) · DD-06 (the day's level is a word beside its mark, and empty days read as absence) · DD-01 (only the commit is a filled orange block)
- Option chosen in step 3: A — the month field with one filled day, not a seven-day strip that would read as a streak
- Step frame: the exit is "Skip the rest", which leaves the remaining steps for Settings. `onboarding-wireframes.md` section 6 asks for a step counter, and the build draws one: a progress track (`CMP-R25`) in the top bar — one continuous bar, cream fill on the raised surface, filled to n/15 at sub-step n, with no number on it (CR-13, CR-14). The numeric "Question N of 3 · tap a word" footer is SCR-04's own and appears only there
- Image: AST-02, the `onb-spot` surface, one small picture beside the sentence; the month field itself stays native so no data is faked

## Layout regions

- Screen margins: `space.ml` (TOK-71) on both sides and `space.l` (TOK-36) between blocks — the onboarding frames sit on the wider margin, with more air around the question than a main screen uses.
### R1 · Their own reading
- Blocks: SCR-05.B01
- Priority: primary — the payoff of the step before: the user's own three words, spoken back
- Surface: L0 none — a small eyebrow ("Saved · Thu 22 Oct"), a sentence and three words on the page ground; a container would add a card around a single line (DD-05)
- Relation: reads first; R2 shows what the entry starts, R3 names the next milestone, R4 ends it
- Principle: DD-03

### R2 · The month this starts
- Blocks: SCR-05.B02
- Priority: secondary — the evidence for what a month of check-ins becomes, and the direction's signature object
- Surface: L1 tonal — one white card holds the month's field, its count and the spot picture: they are one group and one reading (DD-05)
- Relation: under R1; the count and the day's word sit inside the same card as the field, so the number and the picture are read together; the spot picture is never a control
- Principle: DD-01

### R3 · What the week will show
- Blocks: SCR-05.B03
- Priority: tertiary — it tells the user what is coming without inventing a statistic
- Surface: L0 none — one line of type on the ground
- Relation: under R2; it states the next milestone and asks nothing
- Principle: DD-03

### R4 · The commit and the way past it
- Blocks: SCR-05.B04
- Priority: primary — the one action that moves on, and the quieter way past it that leaves the remaining steps for Settings
- Surface: L2 primary — the commit is the only filled orange block on the step; the skip is a text action on the same ground, so the two exits of one block sit at one level (DD-01)
- Relation: always reachable without scrolling, at every text size; the commit reads after R1, never before, and the skip never competes with it
- Principle: DD-01

Inside this region, in reading order:
- the commit, the one filled orange block on the step, which moves on to the practical steps
- the skip, a text action on the ground beneath it, which ends the flow here, keeps the saved entry and leaves the remaining steps for Settings

## Content slots

- **receipt-eyebrow** · text · source: when the entry was saved · "Saved · Thu 22 Oct" — one line above the reading, at most 5 words · type TOK-31 · color TOK-05 · overflow: never truncates
- **reading** · text · source: the saved entry, spoken back · one sentence of at most 14 words — "Steady, low energy, tense — a level day with some tension" · type TOK-29 · color TOK-04 · overflow: wraps to four lines at the largest text size, never truncated
- **reading-words** · text · source: the three words the user chose, in their own order · "Steady · low energy · tense" — one line · type TOK-30 · color TOK-04 · overflow: wraps to two lines
- **day-field** · native marks · source: the current month, computed from the saved entry · one month of day cells with a single filled day at its level's colour and every other cell empty; the filled day is today · color TOK-14 to TOK-17 for the filled day, TOK-11 for the cell outlines, TOK-01 for the ground · overflow: the field keeps the month's own shape; at the largest text size the count line moves below it
- **day-word** · control label · source: the word of the level nearest the saved day's mean · one word, "Steady" · type TOK-30 · color TOK-04 · overflow: never truncates
- **count** · text · source: how many days are recorded · "1 day recorded" — the number is the oversized numeral and "day recorded" is its smaller unit · type TOK-27 for the number, TOK-31 for the unit · color TOK-04 for the number, TOK-05 for the unit · overflow: never truncates
- **stack** · image · AST-222 · spot · inset · 1:1 · surface: `onb-spot` · concept: three calendar month pages stacked, so single days accumulate into a month · pattern: V7 · coverage: the stack fills 88 % of the width and 80 % of the height of the frame and sits in the lower middle, the upper quarter stays plain ground · text zone free: the upper quarter of the frame, where the count line and the day's word sit · native layers: none · alt: three calendar month pages stacked, the top one showing six filled days
- **next-milestone** · text · source: the next comparison the user will see · "After 3 days you'll see your first comparison" — one line, at most 9 words · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **continue-label** · control label · source: the verb of the action · "Continue" · type TOK-30 · color TOK-64 · overflow: never truncates
- **skip-label** · control label · source: the exit that leaves the rest for later · "Skip the rest" · type TOK-30 · color TOK-05 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| day-field | none — the field is a preview of the month, not a control | none | none | the picture of the month is evidence, not a task (DD-02) |
| stack | tap | none — the art is not a control | none | the picture carries meaning, not action (DD-02) |
| continue-label | tap | advances to SCR-06 | haptic.select TOK-51 | the step has already given its value; one tap moves on |
| skip-label | tap | ends the flow here and leaves the remaining steps for Settings; the saved entry is kept | haptic.select TOK-51 | the user may stop without losing what they made (DD-07) |
| back | tap on the system back control | returns to SCR-04 with the entry still saved | none | every step has a way back (onboarding rule) |

## States

### WF-SCR-05.S-default · The reading is shown
- R1 states the entry back in the user's own three words; R2 shows the month with one filled day and the count; R3 names the next milestone; R4 holds the two exits
- Nothing on this step is invented: every word comes from the entry that was just saved, and the empty days are shown as empty
- Leaving the flow keeps the entry, so a next launch goes to the app, not back into onboarding

### WF-SCR-05.S-empty · The entry was not saved
- The whole screen is replaced: R1, R2 and R3 do not appear — there is no month to preview and no milestone to promise
- The state opens with "Not saved yet." and the line "Your first check-in wasn’t saved — try again. Your three words are still here."
- The three answers stay on screen as rows — MOOD Steady, ENERGY Low, STRESS Tense — each with Change, so nothing has to be re-entered
- The reason is stated in one line, "Couldn’t write to this iPhone’s storage", and the two exits are "Try again" and "Back to check-in"; there is no Continue and no "Skip the rest" in this state

### WF-SCR-05.S-error · The month could not be computed
- R1 and the count in R2 still show; only the field draws "This month can't be shown right now." in place of the grid (CR-17)
- R3 and R4 are unchanged — a missing picture never blocks the flow

## Adaptivity

- Largest Dynamic Type: R1's sentence wraps to four lines; the count line moves below the field; the field keeps its own shape; the spot picture may be dropped before the count is; R4 stays reachable
- Smallest supported screen: R1 and R4 are kept first; the field shrinks to the month's own grid rather than being cut, and the spot picture is the first thing dropped
- Dark mode: the filled day keeps its level colour on the dark ground (TOK-14 to TOK-17 have dark variants) and the empty cells stay outlines, so an empty day never reads as a level
- VoiceOver: reading order R1 → R2 → R3 → R4; the eyebrow reads "Saved, Thursday 22 October" first; the field announces "today, Steady, 1 day recorded" and every empty day announces "no entry", never a level; the spot picture is announced by its alt text and is not a control
- Reduce Motion: nothing animates in — data never animates on load, so the filled day is simply there

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One filled day inside the field wears its own mood colour, and the only filled orange block on the step is R4 |
| DD-02 | One idea — this is what your entry means; the next step is named in R3 but never asked here |
| DD-03 | The count and the sentence are the primary reading; the field and the spot picture support them |
| DD-05 | Exactly one container on the step, and it holds a real group: the month's field, its count and the picture that explains it |
| DD-06 | The day's level is a word beside its mark, and empty days read as absence rather than as Heavy |
| DD-07 | Nothing is gamified: no streak, no points, no badge for the first entry |

- Anti-goals respected: one accent family (orange plus the neutrals and the four mood colours, used only on mood marks); one filled orange block (R4); no gradient and no glow; no nested card; no card that holds a single label; no orange text below large size; one type family; the field's numbers travel with it, so no chart without numbers.
- Signature motifs used: the mood colour field with its empty slots and the number with a smaller unit (R2); the deep-orange pill as the one verb button (R4).
- Vocabulary: PRD §8 words only — the three scale words the user chose, "Not recorded" for an empty scale, and "no entry" for an empty day.
- Anti-slop scan (style vocabulary section 5): none found — the step is a sentence, one field, one line and one button; the spot picture carries meaning rather than decorating, no card soup, no gradient, no centred-everything.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the value contract holds (the user's own words win the first glance), the empty days are honest rather than motivating, the count and the picture are bound in one group, and the commit stays reachable at the largest text size.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-05 and DD-01, DD-03, DD-06, DD-07
- ✅ (Onboarding) Meets section 6 of onboarding-wireframes.md: one idea on the step, a primary action whose label names what happens, a visible way out that keeps what was made, and a way back; the step counter the rule asks for is the continuous progress track in the top bar (filled to n/15), which carries no number (CR-14)
- ✅ Every SCR-05.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3, B04 in R4, where the commit and the way past it are one block; nothing sits outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ The one image slot names AST-02, the `onb-spot` surface, its aspect, coverage, free text zone, native layers and alt text
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Onboarding · Insight receipt (Retro Dark) | WF-SCR-05.S-default | baseline: R1 eyebrow and reading, R2 month, R3 week line, R4 commit |
| 2 | Onboarding · Insight receipt · Not saved (Retro Dark) | WF-SCR-05.S-empty | whole screen replaced: the three kept rows with Change, the reason, Try again and Back to check-in |
| 3 | Onboarding · Insight receipt (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |
| 4 | Onboarding · Insight receipt · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | month grid runs taller, R4 moves below the fold |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-05, SCR-05.B01…B04, AST-02 |
| 0.2 | 2026-10-20 | SCR-05.B04 merged into one region (R4, the commit and the way past it); the progress region is renumbered and every cross-reference updated | WF-SCR-05, SCR-05.B04 |
| 0.3 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-05 supersede conflicting slots | WF-SCR-05 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-05, WF-SCR-05.S-default, WF-SCR-05.S-empty |
| 0.4 | 2026-10-23 | CR-13 review pass 2: saved eyebrow added, empty state rewritten to the drawn not-saved screen, step counter dropped | WF-SCR-05 |
| 0.6 | 2026-10-24 | CR-17: month-unavailable line in the error state, track named without measurements | WF-SCR-05.S-error |
| 0.7 | 2026-10-27 | CR-63: step 5 of 10, track filled to n/15 | WF-SCR-05 |
