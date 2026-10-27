---
spec: 04-wireframes/WF-SCR-16-badges
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-16-badges@0.6
updated: 2026-10-27
---

# WF-SCR-16 · Wireframe Badges
Trace: SCR-16, DD-01, DD-03, DD-06, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-16` wins (Figma is the source of truth).

## References

- Screen: SCR-16 — show the milestones the user has earned and what the next ones need, so the record itself is the reward
- Surface: iphone
- Governing principles: DD-01 (one accent on the earned mark, the locked marks stay quiet) · DD-03 (every badge states a number) · DD-06 (state is carried by form and word, never by hue alone) · DD-07 (a locked badge is a fact about the future, never a debt)
- Option chosen in step 3: A, revised by CR-07 · K — one screen with two labelled groups, "Earned · n" (newest first, each with its date) and "Still ahead" (each with "x of y"); two separate screens stay refused because a locked badge on the same screen as an earned one is a fact, not a debt

## Layout regions

### R1 · The closest milestone
- Blocks: SCR-16.B03
- Priority: secondary — it names the single next milestone in one line, so the user does not have to hunt for it inside the set
- Surface: L0 none — the line and the medallion mark sit on the ground; the picture is an inset beside the type, not a framed card
- Relation: R1 restates the closest row of R2, so the answer is readable without scrolling the set; R1 itself is not a control, because the milestone is earned by the user's own entries and not by asking
- Principle: DD-07

### R2 · The earned count and the milestone set
- Blocks: SCR-16.B01, SCR-16.B02
- Priority: primary — First Glance is the earned set under its own labelled group with its count, because the number of earned milestones is the answer to "what have I done"
- Surface: L2 primary — one white card on TOK-42 holds the two labelled groups this screen is about, the milestones; the earned count sits on the cream ground above that card and stays visible while the set is read, because a container around a single number would be a card that holds a label with no reading (DD-05)
- Relation: R2 sits under R1 and scrolls under it; the earned rows sit under the label "Earned · n", newest first, and the locked rows sit under the separate label "Still ahead", each group printed as its own labelled block; the count in the first label is computed from the entries, never typed by the user
- Principle: DD-07

Inside this region, in reading order:
- the earned count, one line on the ground above the card, stating how many milestones are earned
- the set in one white card — first the group labelled "Earned · n" with its rows, newest first, then the separate group labelled "Still ahead" with its rows; each row carries its own name, its own reason or date or number, and each row's state told by its word and by its mark rather than by hue

### R3 · The badge-earned toast
- Blocks: SCR-16.B04
- Priority: secondary — it announces a milestone the moment the entries earn it, and it leaves on its own; the badge is already safe whether or not the toast is read
- Surface: L2 primary — a toast over whatever screen the user is on, holding two lines and one text action; it carries no third line and no count
- Relation: R3 belongs to no screen of its own: it can appear over Today when a check-in earns a milestone, and it never appears on this screen, because the earned rows here are the receipt already
- Principle: DD-07

## Content slots

- **earned-count** · text · source: the number of milestones the user has earned · "5 earned", one line · type TOK-28 · color TOK-04 · overflow: never truncates
- **badge-name** · text · source: the milestone's own name from the set of F-06 — First check-in (your first entry) · First week (7 days with a check-in) · First reset (finished one reset) · 25 check-ins · Five light days (5 days read Light) · Ten resets · A full month (a check-in on every day of a month) · 100 check-ins · one to three words, "First week" · type TOK-30 · color TOK-04 · overflow: never truncates
- **badge-reason** · text · source: the condition the milestone names · one line, at most 8 words, "7 days with a check-in" · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **badge-earned-date** · text · source: the date the milestone was earned · "12 March", one line · type TOK-31 · color TOK-05 · overflow: never truncates
- **badge-threshold** · text · source: the number the milestone needs and the number counted so far · "3 of 10", one line · type TOK-31 · color TOK-05 · overflow: never truncates
- **badge-mark** · native mark · source: the milestone medallion the app draws from the same frame as AST-06 · one mark per row, the same size in every row · earned: the ring in TOK-07; locked: the same mark in TOK-05; the state is also in the row's own word, never in the tone alone (DD-06)
- **medallion** · image · AST-06 · milestone mark for the closest milestone · inset · 1:1 · surface: `milestone-badge` · concept: a round medallion frame holding one small calendar page, so a milestone is a month of the user's own days and not a trophy · pattern: in-app · coverage: the medallion fills 88 % of the square with a thin even margin · the space beside the frame stays free for the milestone name and its number in native type · native layers: the milestone name, its number and its earned or locked state are native text beside the frame · alt: a round medallion with a small calendar page inside it
- **next-line** · text · source: the closest milestone, printed as its name and then its progress with the line that it arrives on its own · "Ten resets" then "3 of 10 · it earns itself", two strings on separate lines · type TOK-29 · color TOK-04 · overflow: wraps to two lines
- **toast-title** · text · source: the milestone just earned · "New badge · Five light days", one line · type TOK-29 · color TOK-04 · overflow: never truncates
- **toast-detail** · text · source: the condition it was earned by and the day · "5 days read Light · earned today", one line · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **toast-action** · control label · source: the way into the badge's sheet · "See" · type TOK-30 · color TOK-05 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| badge-row-earned | tap | the milestone opens in its sheet: its name, its long reason, the date it was earned, "Done" and "Share as image" | haptic.select TOK-51 | an earned milestone is a receipt, and a receipt can be read and shared (DD-03) |
| badge-row-locked | tap | nothing happens — a locked milestone is a fact, not a task | none | no badge is a button that starts a chore, and a missed day never costs the user anything (DD-07) |
| next-line | tap | nothing happens — the milestone is earned by the user's own entries | none | the closest milestone is information, not a request (DD-07) |
| toast-action | tap | the badge's sheet opens with the milestone named in the toast, and the toast closes | haptic.select TOK-51 | the toast announces; the sheet is where the receipt is read (DD-03) |

## States

### WF-SCR-16.S-default · The set of milestones
- R1 names the closest milestone and what it needs, and R2 states how many are earned and lists every milestone the app defines
- Earned rows are grouped under the label "Earned · n", newest first; the locked rows sit under a separate label, "Still ahead", each with its progress (CR-07 · K)
- An earned row carries its date, a locked row carries its count, and every row carries a number
- A milestone earned today shows today's date and nothing more: no animation beyond a short cross-fade (TOK-49)

### WF-SCR-16.S-empty · Nothing earned yet
- R2 reads "0 earned" and every locked row reads 0 ("0 of 10", "0 of 31 days", "0 of 100"), while the earned rows stay printed with their reasons and dates, so what is already earned is not taken away by the count
- R1 names the first milestone and what it needs: one check-in

### WF-SCR-16.S-error · The milestone rules could not be evaluated
- R2 keeps the earned rows visible, because what is already earned is already true
- R2 states that the count could not be computed, and the locked rows state that their thresholds could not be checked
- No row is shown as lost, broken or owed; the error says what is unknown and stops there (DD-07)

## Adaptivity

- Largest Dynamic Type: each row stacks its name, its reason and its number line; the set stays scannable because the name is always the first line of a row
- Smallest supported screen: R1 and R2 are kept first, the medallion shrinks to the size of the row mark, and the set scrolls under them
- Dark mode: the earned mark uses the dark accent TOK-07 and the locked mark TOK-05, so the two states stay apart; the medallion frame is drawn in ink on the card
- VoiceOver: reading order R1 → R2; each row announces its name, its state and its number — "First week, earned, 7 days with a check-in, 12 March" and "Ten resets, not yet earned, 3 of 10"; a locked row is not announced as a button
- Reduce Motion: the milestone earned today cross-fades (TOK-49); the reveal motion TOK-50 runs at most once per session and becomes an opacity fade

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One accent on the earned mark; the locked marks stay quiet in TOK-05, so the earned ones are found first, and no card on this screen is filled orange |
| DD-02 | One subject, the milestones; the closest one is a line in R1, not a second screen or a second list |
| DD-03 | Every badge states a number, and the count line that opens R2 is the primary reading of the screen |
| DD-06 | Each row carries a name, a word for its state and a number; the earned and locked forms differ, so the state never depends on hue |
| DD-07 | No points, no streak, no penalty and no countdown; a locked badge is a fact about the future and nothing on this screen can be lost |

- Anti-goals respected: one accent family, the orange is the only hue besides the neutrals and the four mood colours; at most one filled orange block, and this screen has none; no gradient and no glow; one card holding the whole set and no nested card, no card holding a lone label; two type families; no chart without numbers — the set has no chart at all.
- Signature motifs used: the number with a smaller unit on every row ("3 of 10"); the white card with one soft shadow (R2); the milestone medallion (R1 and the native marks in R2).
- Vocabulary: PRD §8 words only — the badge set of F-06 and its done-or-not-done logic, with no new scale and no new level word.
- Anti-slop scan (style vocabulary section 5): none found — no card soup, no trophy or confetti, no decorative glow on the medallion, no percentage bar standing in for the truth, and the locked state is a form and a word rather than a hue.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the two labelled groups read as one set, the numbers are visible without scrolling, and nothing on the screen asks the user for anything.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-16 and DD-01, DD-03, DD-06, DD-07
- ✅ Every SCR-16.Bxx block sits in exactly one region — B01 and B02 in R2, where the earned count and the milestone set are one group, B03 in R1, B04 in R3 (the toast, which appears over another screen); no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ The image slot names AST-06, the `milestone-badge` surface, the pattern, the coverage, the free text zone, the native layers and the alt text
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Badges · full scroll (Retro Dark) | WF-SCR-16.S-default | baseline: R1 next milestone, R2 the earned and the ahead lists |
| 2 | Badges · None yet (first week) (Retro Dark) | WF-SCR-16.S-empty | the count and the locked thresholds read zero while the earned rows stay printed, R1 swaps its milestone |
| 3 | Badges · Error (progress can’t be checked) (Retro Dark) | WF-SCR-16.S-error | R1 gains a retry line; the earned rows stay, the locked rows show "—" |
| 4 | Badges · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | milestone rows run taller, the ahead list is below the fold |
| 5 | Badges · full scroll (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-16, SCR-16.B01…B03, AST-06 |
| 0.2 | 2026-10-20 | SCR-16.B01 merged into one region (R2, the earned count and the milestone set); the closest milestone moves to R1, the regions are renumbered and every cross-reference updated | WF-SCR-16, SCR-16.B01 |
| 0.3 | 2026-10-23 | CR-07 · K: eight-badge set from Figma; Earned and Still ahead as two groups | WF-SCR-16 |
| 0.4 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-16 supersede conflicting slots | WF-SCR-16 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-16, WF-SCR-16.S-default, WF-SCR-16.S-empty, WF-SCR-16.S-error, TOK-05 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: the set is two labelled groups ("Earned · n" then "Still ahead"), the badge sheet drops the entries list, the next block is three strings as printed, the empty state keeps the earned rows printed, and the badge-earned toast sits in R3 with its copy | WF-SCR-16, WF-SCR-16.S-default, WF-SCR-16.S-empty, SCR-16.B04 |
| 0.6 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
