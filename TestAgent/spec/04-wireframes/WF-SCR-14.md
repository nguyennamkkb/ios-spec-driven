---
spec: 04-wireframes/WF-SCR-14
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-14-watch-checkin@0.1
updated: 2026-10-18
---

# WF-SCR-14 · Wireframe Watch check-in
Trace: SCR-14, DD-03
Status: active

## References

- Screen: SCR-14 — answer how today felt in a few seconds from the wrist
- Surface: watch — the watch app; no complication of its own (the glance lives on SCR-15)
- Governing principles: DD-03 (the question is the interface, one question answered in one interaction), DD-05 (every answer is a labelled word), DD-07 (what was saved is stated; nothing counts up), DD-06 (as overridden for the wrist: one idea per step)
- Option chosen in step 3: four labelled answers, one tap committing (option A), with the Digital Crown as a scroll shortcut inside it, never as the only way to answer
- Target overrides (from `02-design-direction` §7): no page and no ground; no sentence on the wrist; the check-in plus a state complication, not a reading surface; the dimmed Always-On treatment replaces tonal grouping
- Independence: answers are written to the shared store on the watch and sync later (NFR-06, NFR-09); the screen never waits for the phone

## Layout regions

### R1 · The question and its four answers

- Blocks: SCR-14.B01
- Priority: primary — the one idea the wrist was raised for, fully visible without scrolling at the smallest case
- Surface: L0 none — DD-01 is overridden on the wrist: the app draws no ground and separates the question from its answers by `TOK-14` and weight
- Relation: R2 and R3 arrive only after the answer is committed, so nothing competes with the question at rest
- Principle: DD-03

### R2 · Energy, then your existing tags

- Blocks: SCR-14.B02
- Priority: secondary — reached by scrolling or the Digital Crown, and skippable at every step
- Surface: L0 none — one labelled value per row, separated by `TOK-14`; no container is drawn
- Relation: never visible at the same time as R1's question, so the screen never asks two things at once
- Principle: DD-06

### R3 · What was saved, and whether it has synced

- Blocks: SCR-14.B03
- Priority: tertiary — the closing state, read once and left
- Surface: L0 none — one line plus the pending mark, separated by `TOK-14`
- Relation: replaces R1 when the answer is committed; R2 remains above it by scroll while the detail is added
- Principle: DD-07

## Content slots

- **question** · text · source: the daily question words of SCR-04 · "How did today feel?" (20 characters, 5 words) · type `TOK-33` · color `TOK-03` · overflow: never truncated; R1 is sized to it
- **mood-word** · control, four labelled words · source: `TOK-24`'s vocabulary · "rough", "low", "steady", "good"; longest 6 letters · type `TOK-33` · color `TOK-04` until chosen, then `TOK-03` with weight · overflow: the word is the label, so it is never shortened and never replaced by a shape alone
- **energy-word** · control, labelled levels · source: the entry's energy vocabulary · longest "enough"; each level is a word and never a numeral · type `TOK-33` · color `TOK-04` until chosen, then `TOK-03` · overflow: never truncated
- **tag-row** · control, list of labelled tags · source: the entry's existing tags · "sleep", "work", "exercise", "people", "food" and the user's own; longest realistic "exercise" (8 letters) · type `TOK-33` · color `TOK-04` · overflow: the list scrolls rather than compresses and is never cut
- **skip** · control · source: fixed copy · "Skip" · type `TOK-33` · color `TOK-04` · overflow: never truncates
- **saved-line** · text · source: the entry just written · "today has an entry" with the mood word and the energy word when set · type `TOK-33` · color `TOK-03` · overflow: the energy word drops before the mood word; the line is never cut
- **sync-mark** · mark plus text · source: `TOK-08` · the pending mark with "waiting to sync" (15 letters); nothing at all once the write has reached the store · type `TOK-33` · color `TOK-08` · overflow: never truncated; it is the one secondary reading R3 holds
- **done** · control · source: fixed copy · "Done" · type `TOK-33` · color `TOK-04` · overflow: never truncates
- **retry-line** · text · source: a failed write · "not saved — try again" · type `TOK-33` · color `TOK-07` · overflow: never truncated
- **premium-line** · text · source: the entitlement read on the watch · "the watch check-in is part of premium" (38 letters), stated in words and pointing to SCR-10 · type `TOK-33` · color `TOK-04` · overflow: wrapped to two lines at most, never cut mid-phrase

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| a mood word (R1) | tap | writes the entry to the watch's shared store immediately and moves to R2 | `TOK-35` | one interaction answers the question (DD-03) |
| the four mood words (R1) | Digital Crown scroll | moves focus across the four words; the answer still needs the tap, and touch remains the alternative | `TOK-28` at each word | precision for a shaky hand without making the Crown mandatory (A's own note) |
| an energy level (R2) | tap | writes the level to the same entry immediately | `TOK-28` | each tap is its own commit, after the answer and never before it (DD-03) |
| a tag row (R2) | tap | writes the tag to today's entry immediately | `TOK-28` | the sentence's context is added without a form (`TOK-33`) |
| the tag list (R2) | swipe or Digital Crown | scrolls the existing tags when the list is longer than the view | none | long lists scroll rather than compress |
| skip (R2) | tap | ends the session at any step, keeping everything already written | none | skipping costs nothing and is always present (DD-07) |
| done (R3) | tap | returns to the watch face; no further question is asked | none | the session ends with the wrist (DD-03) |
| a failed write | — | the chosen word stays on screen with the labelled retry line | the system warning haptic | the answer is never held in a queue the user cannot see (DD-05) |
| the premium line | tap | opens SCR-10 in `S-default`; no entry is written | none | the limit is said in words (DD-05, NFR-10) |

## States

### WF-SCR-14.S-default · The question
- Regions that change: R1 is the whole first view; R3 is absent until an answer is committed
- Replacement content: the question with its four labelled words; R2 follows by scroll once the answer exists
- What the user does next: tap one word, or scroll with the Crown and tap; the session ends at R3

### WF-SCR-14.S-empty · Today is empty
- Regions that change: R1 only
- Replacement content: the same question and the same four words — an empty day is the question's own empty state, with no empty illustration and no prompt to explain the app
- What the user does next: answer; the first answer creates today's entry

### WF-SCR-14.S-loading · Syncing from the phone
- Regions that change: R2 only
- Replacement content: the tag step says "tags arrive with the first sync" in words while the tag list is still arriving; the question and its answers are unaffected
- What the user does next: answer anyway — mood and energy work before the first sync (NFR-09)

### WF-SCR-14.S-offline · The phone is not reachable
- Regions that change: R3 only
- Replacement content: the saved line plus the pending mark and "waiting to sync"; the question never changes and no failure language is used
- What the user does next: nothing; the entry is already written on the watch and syncs when the phone is reachable (NFR-09)

### WF-SCR-14.S-success · The entry exists
- Regions that change: R1 is replaced by R3
- Replacement content: "today has an entry" with the mood word, and the energy word when it was set; nothing counts up and no streak appears
- What the user does next: tap "Done" to return to the face, or skip

### WF-SCR-14.S-error · A write did not go through
- Regions that change: the region that took the answer (R1 or R2)
- Replacement content: the chosen word stays selected and the labelled retry line appears with the system warning haptic
- What the user does next: tap the retry line, or skip and record it from the phone

## Adaptivity

- Dimmed Always-On: the check-in is not an Always-On view; when the wrist drops mid-session each answer already taken is saved, and the session resumes at the first unanswered step on the next raise
- Tinted faces and luminance reduction: the app draws no colour of its own, so the chosen answer is marked by weight and shape; the mark's silhouette keeps the state when the watch face tints it
- Smallest case: R1 stays fully visible without scrolling at the smallest case; R2 scrolls and R3 is one line, so nothing else is asked of the room
- Target separation: each answer is a full-width row and no two answers sit adjacent without separation, so a mis-tap cannot select a neighbouring mood and the Crown is never the only way to move between them
- Largest Dynamic Type: the question wraps, the four words keep their labels and stack if they must; a label is never shortened below its own word (`TOK-33`, at most three words per label)
- VoiceOver: order R1 → R2 → R3; each word reads as its label, then its state, then a hint; the sync mark reads as text, not as a mark alone; focus does not move on its own between steps
- Reduce Motion: the step change is instant; the only feedback is `TOK-35` and `TOK-28`, which are haptics and are unaffected

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-03 | R1 is one question answered in one interaction; R2 arrives only after the answer, so the screen never asks two questions at once |
| DD-05 | Every answer is a labelled word in R1 and R2, the saved state is stated in words in R3, and no icon-only or unlabelled state exists |
| DD-06 (overridden) | Restated below: the wrist is the check-in surface, not a reading surface, so one idea is shown per step and no history or week appears |
| DD-07 | R3 states what was saved and nothing counts up; a missed day is never mentioned and no streak exists |
| DD-02 (overridden for this target) | The wrist has no accent field: the chosen word is confirmed by weight, shape and `TOK-35`, and no second element competes with it |
| DD-01 (overridden) | Restated below: the wrist has no page, so the app draws no ground and separates its three steps by `TOK-14` and weight |
| DD-04 (overridden) | Restated below: no sentence appears on the wrist; the question itself is the only prose |
| DD-08 (overridden) | Restated below: the dimmed Always-On treatment replaces tonal grouping and no container is drawn |

- Anti-goals measured here: no chart without a sentence — no chart exists · at most one question per screen — one question in R1 and never two at once · at most two type families — system type at the answer scale (`TOK-33`) only · at most one accent per view — none, since the wrist has no accent field · no numeral without a label — the energy level is its word and no bare number appears · no gradient — none · mood never carried by colour alone — word plus shape in R1 and R3
- Target overrides restated: DD-01 and DD-08 — no page ground and no tonal grouping, so the steps are separated by `TOK-14` and weight and the dimmed treatment does the rest; DD-04 — no sentence on the wrist; DD-06 — the wrist is the check-in surface, not a reading surface
- Signature motifs used: the mood shape carries today and the today tint is replaced by weight, because the wrist has no tint field; the serif question is not used — no serif on the wrist
- Anti-slop scan (style vocabulary section 5): no card stack, no badge, no decorative illustration, no centred hero, no nested container, no gradient — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — HIGH fixed: the answer rows had no stated separation, so a mis-tap between two adjacent moods was possible (target separation added to Adaptivity); the four-versus-five-word vocabulary conflict is upstream at CR-05. No BLOCKER.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-14 and to DD-03, DD-05, DD-07
- ✅ Exactly one primary glance region (R1) visible without scrolling at the smallest case; R2 and R3 are secondary and tertiary
- ✅ Every SCR-14.Bxx block sits in exactly one region (B01 in R1, B02 in R2, B03 in R3); no element outside a block
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the target overrides, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has default, empty, loading, offline, success and error; every state is escapable
- ✅ Watch adaptivity complete: dimmed Always-On, tinted faces, smallest case, largest Dynamic Type, VoiceOver, Reduce Motion
- ✅ Digital Crown and scroll behaviour described, always with a touch alternative; no keyboard and no typing
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
