---
spec: 04-wireframes/WF-SCR-25-reset-activity
version: 0.3
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-25-reset-activity@0.4
updated: 2026-10-27
---

# WF-SCR-25 · Wireframe Reset session activity
Trace: SCR-25, DD-01, DD-03, DD-04, DD-06, DD-07
Status: active

## References

- Screen: SCR-25 — keep a running reset session visible on the Lock Screen and in the Dynamic Island, with the phase and the time left, and end it cleanly
- Surface: widget (from the screen file) — this screen is a Live Activity, so its regions follow the presentations rather than the widget families
- Presentations carried by this activity: Lock Screen banner, compact leading, compact trailing, minimal, expanded
- Governing principles: DD-01 (one accent: the stop action in the expanded presentation) · DD-03 (the remaining seconds leads; there is no chart) · DD-04 (the session runs without the user touching the phone) · DD-06 (the phase is always a word) · DD-07 (nothing private and nothing stale stays on the Lock Screen)
- Target overrides in §7 of the direction: DD-02 is overridden — the activity holds one fact per presentation by construction, so no second question can arise · DD-05 is overridden — the activity draws no container of its own; the system draws the banner and the island
- Option chosen in step 3: A — the expanded activity states the phase, the counts and one stop, rather than a progress ring with no numbers

## Layout regions

### R1 · The Lock Screen banner
- Blocks: SCR-25.B01
- Priority: primary — the banner is the reading the user came for: is the session still running and how long is left
- Surface: L0 none — the system draws the banner's container; the app contributes a state line, a number and a name, nothing else
- Relation: R1 is the widest presentation and it holds exactly what R3 holds minus the action; it never shows a chart, and it is the only presentation that names the reset
- Principle: DD-03

### R2 · The compact and minimal presentations (compact leading · compact trailing · minimal)
- Blocks: SCR-25.B02
- Priority: primary — the island carries the same single reading as R1 in a much smaller shape, and it competes with nothing
- Surface: L0 none — the system draws the island pill; the app contributes one glyph and, in the compact presentations, one number
- Relation: the compact leading side carries the phase glyph, the compact trailing side carries the remaining seconds, and the minimal presentation keeps only the glyph; all three are reductions of the same block, so they are described here rather than given three regions of their own
- Principle: DD-03

### R3 · The expanded presentation
- Blocks: SCR-25.B03
- Priority: secondary — it is reached from R2 and adds context and one action, but the session is already running without it
- Surface: L2 primary — the stop is the only filled element in the whole activity (DD-01)
- Relation: R3 is the only presentation with an action; expanding never changes the running session, and collapsing returns to R2 with the same numbers
- Principle: DD-04

### R4 · The end
- Blocks: SCR-25.B04
- Priority: secondary — it exists for the moment after the session, and it is the last thing the activity shows
- Surface: L0 none — a line and a number in the system's own container
- Relation: R4 replaces the running state when the session ends and the activity disappears from the Lock Screen shortly after; it never lingers past the session
- Principle: DD-07

## Content slots

- **phase-word** · level word · source: the current phase of the running session · one of "Breathe in", "Hold", "Breathe out" · type TOK-30 · color TOK-04 · overflow: never truncated — the banner is sized for one phrase
- **remaining-seconds** · count · source: the session clock · one number with a smaller unit, from the session length down to zero · type TOK-58 for the number, TOK-31 for the unit · color TOK-04 · overflow: the number is never truncated; the unit is the first thing shortened
- **elapsed-count** · count · source: the session clock · one number with a smaller unit, from zero up to the session length · type TOK-31 · color TOK-05 · overflow: never truncated; it is dropped before the remaining count
- **session-name** · text · source: the reset that is running · one name, "Breathe · 30 s" · type TOK-31 · color TOK-05 · overflow: never truncated
- **phase-glyph** · symbol · source: the current phase · one system symbol that stands for the phase, drawn so that each phase reads differently by shape · type TOK-55 · overflow: not applicable
- **stop-label** · control label · source: the one verb of the expanded presentation · one word, "Stop" · type TOK-30 · color TOK-64 · overflow: never truncated
- **end-line** · text · source: the finished session · one line, "30 seconds · Breathe" · type TOK-31 · color TOK-05 · overflow: never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| banner (R1) | tap | opens SCR-15 in S-default at the running session | none | the user can pick the session up on the phone without losing it (F-12) |
| compact island (R2) | press and hold | expands the activity to R3 | none | the island carries the session without stealing space, and expands only when it is asked for (DD-04) |
| stop-label (R3) | tap | ends the session immediately; the session is over and the activity closes | haptic.success TOK-52 | the session can be ended from the Lock Screen without unlocking the phone (DD-04) |

## States

### WF-SCR-25.S-default · The session is running
- R1 shows the phase word, the remaining seconds and the name of the reset; R2 carries the same state in the island; R3 adds the elapsed count and the one stop action
- The activity survives the screen locking and keeps the session alive while the phone is face down
- The phase and the counts only — the stress level and any note never appear here (NFR-07)

### WF-SCR-25.S-paused · The session is held
- The Lock Screen banner keeps its name line ("Breathe · 30 s") and its time left ("0:18 left"), and the phase word is replaced by "Paused"
- The time left is the one reading in this state, and it stops moving; resuming returns to S-default with the same number it stopped on
- Nothing ends here: the activity stays on the Lock Screen until the session resumes, is stopped or reaches its ten-minute limit

### WF-SCR-25.S-placeholder · Before the first update
- In the gallery preview and before the session's first update, the phase word and the counts are redacted in TOK-59 and keep their shape; the glyph keeps its shape as well
- The stop action is not shown, because no session is running to stop

### WF-SCR-25.S-success · The session ended
- R4 replaces the running state with the elapsed time and one line, and the activity leaves the Lock Screen shortly after
- The activity ends with the session, and is ended automatically after ten minutes so no stale session stays on the Lock Screen (NFR-07)

### WF-SCR-25.S-error · The activity could not start
- The session continues on the phone and the phone says so; nothing on the Lock Screen suggests that a session is running
- Nothing is lost and nothing is shown that is not true

## Adaptivity

- Tinted rendering: the accent collapses to the system tint; the phase word and the remaining seconds stay readable, so the state survives the loss of colour (DD-06)
- Always-On and luminance-reduced display: the banner dims with the system; the phase word and the remaining seconds stay legible, and the count keeps ticking down while the phone is face down
- Smallest presentation: the minimal presentation keeps only the glyph — it is the one place where the word cannot fit, so the glyph carries the phase there and its accessibility label always names the phase word; the state is never lost to a screen reader (DD-06)
- Largest Dynamic Type: the banner's line wraps to two lines rather than truncating, and the remaining seconds never shrinks below the other numbers
- VoiceOver: reading order R1 → R2 → R3 → R4; the banner reads as "Breathe out, 18 seconds remaining, Breathe session, 30 seconds"; the stop reads "Stop"; the phase change is announced as the phase word, so the meaning never depends on the glyph
- Reduce Motion: the change between phases is a short crossfade; with Reduce Motion it becomes an instant text change and the haptic tick carries the phase instead

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | The stop in R3 is the only filled element in the activity; the island keeps one glyph and no second colour |
| DD-02 | Overridden on this target — one fact per presentation is guaranteed by the presentation split itself: the banner states the phase and the count, the compact and minimal presentations reduce it, the expanded adds one action |
| DD-03 | The remaining seconds is the leading reading in every presentation and there is no progress ring and no chart |
| DD-04 | The session runs without the user touching the phone; the phase changes are quiet and the stop is one tap away in the expanded presentation |
| DD-06 | The phase is always a word wherever a word fits, and the glyph never carries the state alone for a screen reader |
| DD-07 | Nothing private is shown on the Lock Screen and the activity never outlives its session |

- Anti-goals respected: one accent family (TOK-07 for the stop, TOK-55 for the glyph) — no other hue · one filled element in the whole activity — no second filled block · no gradient and no glow · no card of our own, so no nested cards and no card holding a single label · two type families at most (TOK-58 with TOK-31 as its unit) · no chart, so no chart without numbers · no orange text below large size.
- Signature motifs used: the number with a smaller unit ("18 s") · the ink pill for the one verb (the stop in R3).
- Vocabulary: PRD §8 words only — the phase names ("Breathe in", "Hold", "Breathe out") and the reset names.
- Anti-slop scan (style vocabulary section 5): none found — no card soup, no decorative icon, no gradient, no centred-everything, no token explosion; the activity is one word, one number and one verb.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; every presentation carries one reading, and the activity cannot outlive the session.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-25 and to DD-01, DD-03, DD-04, DD-06, DD-07, with DD-02 recorded as overridden on this target
- ✅ Every SCR-25.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3, B04 in R4; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ One region group per Live Activity presentation: the Lock Screen banner, the compact leading and trailing sides with the minimal presentation, and the expanded presentation
- ✅ Slots sized to real data at the smallest presentation, with what is dropped first and what is never truncated
- ✅ WF-SCR-25.S-placeholder present: the redacted slots and the slots that keep their shape are named
- ✅ WF-SCR-25.S-paused present: the phase word reads "Paused" and the time left holds
- ✅ Every tap target names its deep-link intent and the state it lands in
- ✅ Adaptivity covers tinted rendering, always-on, the smallest presentation, the largest Dynamic Type, VoiceOver and Reduce Motion
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Reset session Live Activity · board (Retro Dark) | — (board of sub-states) | one board; four presentations, the wireframe keeps R1 to R4, plus the running, paused and ended Lock Screen states (S-default, S-paused, S-success); the expanded presentation is reached by press and hold, not by a tap |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-25, SCR-25.B01…B04 |
| 0.2 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-25 |
| 0.2 | 2026-10-23 | CR-13 review pass 2: the island expands on a press and hold, and the paused Lock Screen state is added (name line, "Paused", time left held) | WF-SCR-25, WF-SCR-25.S-paused |
| 0.3 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
