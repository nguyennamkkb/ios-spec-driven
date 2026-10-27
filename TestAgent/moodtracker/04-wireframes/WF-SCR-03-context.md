---
spec: 04-wireframes/WF-SCR-03-context
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-03-context@0.6
updated: 2026-10-27
---

# WF-SCR-03 · Wireframe What usually drains you
Trace: SCR-03, DD-01, DD-02, DD-05, DD-06
Status: active

## References

- Screen: SCR-03 — pick up to four drains that become the starting tag set, so the first check-in can be answered without typing
- Surface: iphone
- Kind: onboarding, step 3 of 10; skippable, default the four suggested tags
- Governing principles: DD-02 (one question on the step) · DD-06 (each tag is a word and the chosen state is shown by more than hue) · DD-01 (only the commit is a filled block)
- Option chosen in step 3: A — a selectable set with a stated limit, not a free-text field for the first tag
- Step frame: the Skip (R3) is required on every onboarding step. `onboarding-wireframes.md` section 6 asks for a step counter, and the build draws one: a progress track (`CMP-R25`) in the top bar — one continuous bar, cream fill on the raised surface, filled to n/15 at sub-step n, with no number on it (CR-13, CR-14). The numeric "Question N of 3 · tap a word" footer is SCR-04's own and appears only there

## Layout regions

- Screen margins: `space.ml` (TOK-71) on both sides and `space.l` (TOK-36) between blocks — the onboarding frames sit on the wider margin, with more air around the question than a main screen uses.
### R1 · The question, the eight tags and the count
- Blocks: SCR-03.B01
- Priority: primary — the question is the screen and the eight words are the content, because the cheapest answer is to accept the four already chosen
- Surface: L0 none — the question is one line of type on the page ground, the eight tags are independent chips with their own state, and the count is one more line of type; a container would be a card around eight buttons (DD-05)
- Relation: reads first; R2 and R3 end the step
- Principle: DD-02

Inside this region, in reading order:
- the question, one line of type
- the eight starting tags, each with its own word and its own selection state; the four suggested ones are chosen before the user does anything
- the count line, which states how many tags are chosen and is replaced by the limit sentence once the limit is reached

### R2 · Continue
- Blocks: SCR-03.B02
- Priority: primary — the one action that ends the step
- Surface: L2 primary — the only filled orange block on the step (DD-01)
- Relation: always reachable without scrolling, at every text size; its label carries the number the user chose
- Principle: DD-01

### R3 · Skip
- Blocks: SCR-03.B03
- Priority: secondary — a real way past the question, quieter than the commit
- Surface: L0 none — a text action on the ground
- Relation: never competes with R2; names the four tags it keeps inside its own line
- Principle: DD-07

## Content slots

- **question** · text · source: the question the user answers · "What usually drains you?" — 4 words, one line at the default text size · type TOK-26 · color TOK-04 · overflow: wraps to two lines at the largest text size, never truncated
- **tag-word** · control label · source: one of the eight starting tags · Study · Work · Sleep · People · Exercise · Food · Health · Commute — one word each · type TOK-30 · color TOK-04 · overflow: never truncates
- **tag-state** · mark · source: the selection state of the chip · one filled check mark on a chosen chip, none on the others · color TOK-07 for the mark, TOK-09 for its glyph · overflow: not applicable
- **tag-ground** · ground · source: the selection state of the chip · the accent-soft ground TOK-10 under a chosen chip, the page ground under an unchosen one · color TOK-10 · overflow: not applicable
- **count** · text · source: how many tags are chosen · "4 of 4 chosen" — a number with its unit, updated on every tap · type TOK-31 · color TOK-05 · overflow: never truncates
- **limit-note** · text · source: what happens when the fifth tag is tapped · "4 of 4 — remove one to add another" — one line, at most 9 words · type TOK-31 · color TOK-04 · overflow: wraps to two lines
- **continue-label** · control label · source: the verb of the action plus the count · "Continue with these 4" — at most 20 characters, the number changes with the selection · type TOK-30 · color TOK-64 · overflow: never truncates
- **skip-label** · control label · source: the exit and the four tags it keeps · "Skip — keep Study, Work, Sleep, People" — one line, as drawn · type TOK-30 · color TOK-05 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| tag-word | tap | selects or deselects the tag; the count in R1 and the number in R2's label update immediately | haptic.select TOK-51 | one tap per tag, and the app shows the cost of the choice rather than a silent refusal (DD-06) |
| tag-word | tap on a fifth tag | the tag is not added; R1 replaces the count with the limit sentence | haptic.select TOK-51 | the limit is explained instead of failing silently |
| continue-label | tap | writes the chosen tags and advances to SCR-04 | haptic.select TOK-51 | the label speaks the user's own decision back, number included (DD-06) |
| skip-label | tap | stores the four suggested tags and advances to SCR-04 | haptic.select TOK-51 | the cheapest answer stays the cheapest, and nothing is held against the user (DD-07) |
| back | tap on the system back control | returns to SCR-02 with the chosen tags kept in memory | none | every step has a way back (onboarding rule) |

## States

### WF-SCR-03.S-default · The tag set is offered
- R1 asks, shows the eight tags with the four suggested ones already chosen, and reads "4 of 4 chosen"; R2 reads "Continue with these 4"; R3 names the default it keeps
- The step can be passed with one action, because the cheapest answer is already visible
- Nothing is stored yet; a next launch returns to this step, because onboarding is only marked complete when the flow ends at SCR-08

### WF-SCR-03.S-error · The tag set could not be stored
- R1 keeps its state, and the chosen tags are still shown
- R2's action is replaced by a message saying the tags are kept for this session and that the check-in row will show them anyway
- R3 stays available, so the flow continues either way and is never a dead end

- There is no empty state: the question always offers the eight starting tags, four of them already selected, so the set is never blank

## Adaptivity

- Largest Dynamic Type: R1's question wraps to two lines, the tags wrap to two lines each and the chip set grows downward; R2 and R3 stay reachable; nothing is truncated
- Smallest supported screen: R1 and R2 are kept first; the chips wrap rather than shrink below the touch target, and R3 stays
- Dark mode: type TOK-04 on TOK-01; a chosen chip uses the accent-soft ground TOK-10, which keeps its word at full contrast in both appearances, and the check mark keeps its own colour
- VoiceOver: reading order R1 → R3 → R2; each chip announces its word and "selected" or "not selected"; R2 announces "Continue with these 4"; the count announces "4 of 4 chosen"
- Reduce Motion: nothing moves on this step; chips change state instantly, with no scale (TOK-48 fallback)

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | Only the chosen tags carry an accent mark; R2 is the only filled orange block on the step |
| DD-02 | One question — what drains you — and no progress chrome competing with it |
| DD-03 | The count is a state, not an insight; no reading or chart appears on this step |
| DD-05 | The tag set is one group but needs no container: eight chips with their own states on the ground, so there is no card and no nested card |
| DD-06 | Every tag is a word; selection is shown by a check mark and a ground as well as by count, never by hue alone |
| DD-07 | Skip is visible, names the four tags it keeps, and carries no penalty |

- Anti-goals respected: one accent family (orange plus the neutrals); one filled block (R2); no gradient and no glow; no card, so no nested card and no card holding a lone label; no orange text below large size; one type family; no chart, so no chart without numbers.
- Signature motifs used: the deep-orange pill as the one verb button (R2); the accent-soft ground as the selected chip ground (R1).
- Vocabulary: PRD §8 words only — the eight starting tags are the PRD's tag set; no mood, energy or stress level appears on this step.
- Anti-slop scan (style vocabulary section 5): none found — the step is one question, eight chips, one count, one button and one text exit; no card soup, no decorative icon, no gradient, no chip overload beyond the eight words the PRD defines.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the value contract holds (one question, a pre-answered set, one commit), the limit is explained rather than silently refused, and the commit stays reachable at the largest text size.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-03 and DD-01, DD-02, DD-05, DD-06
- ✅ (Onboarding) Meets section 6 of onboarding-wireframes.md: one idea on the step, a primary action whose label names what happens, Skip always visible with its stated default, and a way back; the step counter the rule asks for is the continuous progress track in the top bar (filled to n/15), which carries no number (CR-14)
- ✅ Every SCR-03.Bxx block sits in exactly one region — B01 in R1, where the question, the eight tags and the count are one reading, B02 in R2, B03 in R3; nothing sits outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Onboarding · Context (Retro Dark) | WF-SCR-03.S-default | baseline: R1 eight tags with the count, R2 Continue, R3 skip |
| 2 | Onboarding · Context · Limit reached (Retro Dark) | — (not drawn) | the count line reads remove one to add another; tiles unchanged |
| 3 | Onboarding · Context (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |
| 4 | Onboarding · Context · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | tiles stack in one column, R2 and R3 pushed below the fold |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-03, SCR-03.B01…B03 |
| 0.2 | 2026-10-20 | SCR-03.B01 merged into one region (R1, the question, the eight tags and the count); the regions after it are renumbered and every cross-reference updated | WF-SCR-03, SCR-03.B01 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-03, WF-SCR-03.S-default |
| 0.3 | 2026-10-23 | CR-13 review pass 2: tag order People before Exercise, count reads "4 of 4 chosen", Skip as one drawn line, step counter dropped | WF-SCR-03 |
| 0.5 | 2026-10-24 | CR-17: the track is named without measurements | WF-SCR-03 |
| 0.6 | 2026-10-27 | CR-63: step 3 of 10, track filled to n/15 | WF-SCR-03 |
