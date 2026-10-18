---
spec: 04-wireframes/WF-SCR-04
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-04-checkin-question@0.1
updated: 2026-10-18
---

# WF-SCR-04 · Wireframe Check-in question
Trace: SCR-04, DD-03
Status: active

## References

- Screen: SCR-04 — answer how today felt and have that answer saved as today's entry
- Surface: iphone, presented as the app's one sheet
- Governing principles: DD-03 (the question is the interface), DD-02 (one accent, on the commit only), DD-05 (a word plus a plain line), DD-06 (one reading: the question)
- Option chosen in step 3: SCR-04.B01 option A — the mood alone, energy and context afterwards on `WF-SCR-05`

## Layout regions

### R1 · The day's question and its one answer
- Blocks: SCR-04.B01
- Priority: primary — the question is the screen (DD-03); the user must feel asked before any answer is weighed
- Surface: L0 inside the one presented sheet — the sheet is the app's single floating layer (`TOK-20`, `TOK-22`); the question and its answers group by `TOK-14` spacing and type, never by a container of their own (DD-01, DD-08)
- Relation: the view's first reading; R2's cost line and R3's existing-entry line read inside this region's own order (day label → question → cost → entry, when present → answers → commit); the system sheet's close is this step's way out — a platform convention, stated here rather than given a region
- Principle: DD-03

### R2 · The cost, stated once
- Blocks: SCR-04.B02
- Priority: tertiary — it can be passed without being read; it exists so the question is known to be the whole cost
- Surface: L0 none — one caption line in `TOK-13` and `TOK-04`; a container would make the promise look like a required step (DD-01)
- Relation: reads directly after the question and before the answer set, so the price is known before the choice is made
- Principle: DD-05

### R3 · A day that already has an entry
- Blocks: SCR-04.B03
- Priority: secondary — it must be readable before the answer, because it changes what committing means (a new entry, or one that already exists)
- Surface: L1 tonal — one line on a tonal ground `TOK-19` with the today tint `TOK-02`, because it is a state of today (DD-08: a surface with a state reason)
- Relation: present only when today already holds an entry; it sits with the day label it qualifies, before the answers; absent in the default state
- Principle: DD-06

## Content slots

- **day-label** · text · source: the day being recorded · "Today, Sat 18 Oct", at most 24 characters · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **question** · text · source: fixed copy · "How did today feel?", at most 8 words · type `TOK-10` · color `TOK-03` · overflow: wraps to at most three lines at the largest size, never truncates
- **answer-option** (×5) · control · source: the mood vocabulary shared with `SCR-01.B01` · a word of at most 12 characters plus one plain line of at most 60 characters (Low, Down, Even, Good, High) · type `TOK-12`, mark `TOK-24` · color `TOK-03` value / `TOK-04` plain line, selected state `TOK-18` · overflow: the plain line drops first; the word never truncates
- **answer-readback** · text · source: the selected answer · the chosen word plus its plain line · type `TOK-12`, mark `TOK-24` · color `TOK-03` · overflow: wraps; never truncates
- **commit** · control · source: fixed copy · "Save today" — disabled and labelled before an answer exists (the state matrix disables by state, never by colour alone) · type `TOK-12` · color `TOK-05` (the screen's only accent) · overflow: the label stays; never an icon alone
- **saved-time** · text · source: the stored entry · "22:04" with its "saved" label · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **failure-line** · text · source: the save state · "not written · try again" · type `TOK-13` · color `TOK-07` · overflow: never truncates
- **promise-line** · text · source: fixed copy (UI copy) · "About five seconds. Energy and context are optional, after.", at most 80 characters · type `TOK-13` · color `TOK-04` · overflow: at most two lines, then it is cut by the layout; the question is never cut
- **existing-entry-line** · text · source: today's stored entries · "Today · Low · 08:12", at most 30 characters · type `TOK-12`, mark `TOK-24` · color `TOK-03` on `TOK-19` · overflow: never truncates
- **existing-count** · text · source: today's stored entries · "3 check-ins today" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **existing-edit** · control · source: fixed copy · opens today's page to change the entry that exists · type `TOK-12` · color `TOK-04` (plain; the accent stays on the commit) · overflow: not applicable

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| answer-option | tap | selects one answer and reads it back as a word with its plain line before anything is committed | `TOK-28`, `TOK-25` | one answer is the whole decision (DD-03) |
| answer-option (another) | tap | changes the selection before the commit; nothing is written yet | `TOK-28` | a change of mind costs nothing before the commit (DD-07) |
| commit | tap | writes today's entry, confirms once, then continues to `WF-SCR-05` for the optional context | `TOK-29`, `TOK-25` | the accent appears on the commit alone and only once an answer exists (DD-02) |
| existing-edit | tap | opens today's day page (`WF-SCR-06`) to change the entry that exists | `TOK-26` | the new answer is added, never merged over an earlier one (DD-06) |
| sheet close (system convention) | tap or drag | closes without writing; today is unchanged and no draft is kept | none | skipping costs nothing and implies no failure (DD-07) |
| retry (only after a failed write) | tap | writes once and clears the failure line | `TOK-29` | a failed write never claims the entry exists (NFR-06) |

## States

### WF-SCR-04.S-default · The question
- R1 reads the day label, the question, five answers with none selected, and the commit disabled with its label kept; R2 reads the cost line once; R3 is absent while today holds no entry, and when today already holds one or more it appears above the answers naming the word, the time and, past the first, the count
- What the user does next: choose one answer — that is the whole decision; the commit then becomes the one accented control

### WF-SCR-04.S-success · The answer is saved
- R1 keeps the chosen word with its mark and its plain line as the read-back, and replaces the commit with the saved time and the way on to `WF-SCR-05`; R2 stays; R3 now states that today has an entry, with its word and time
- Nothing celebrates beyond the one confirmation and one line (DD-02, DD-07)
- What the user does next: continue to the optional context, or close — the entry already exists

### WF-SCR-04.S-error · The entry could not be written
- R1 keeps the chosen answer (the user's input is never lost), adds one line in `TOK-07` stating what failed ("not written · try again"), and the commit stays available; no success haptic plays and the state never claims the entry exists
- R2 and R3 stay as they were
- What the user does next: retry — a retry writes once; the sheet close is still available

## Adaptivity

- Largest Dynamic Type: R1's question wraps to at most three lines; the five answers become a longer single-column reading that keeps every word and its plain line, and R1's commit stays reachable; R2 can be passed without being read; the sheet scrolls while the commit holds its place
- Smallest supported screen: R2's cost line drops first, then R1's plain lines under the answers one by one; the question, the answer words and the commit stay
- Dark mode: every slot follows its `TOK` pair; the sheet uses the derived dark `TOK-20`; no region draws its own ground
- VoiceOver: reading order R1's question → R2 → R3 → R1's answers → R1's commit; the sheet takes focus and returns it to the check-in control when it closes; each answer reads its word, its plain line and whether it is selected; the commit reads "Save today" and, while disabled, why it is unavailable
- Reduce Motion: selecting an answer becomes an opacity change with no scale; presenting and dismissing the sheet becomes a cross-fade with no directional slide

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-03 | R1 is the screen; R2 is one quiet line and R3 is a line about today, and energy, tags and the note are deferred to `WF-SCR-05`. |
| DD-05 | Every answer is a word plus a plain line, and the chosen answer reads back as a sentence; no emoji-only set and no numeric scale. |
| DD-02 | `TOK-05` sits on the commit alone and appears only once an answer exists; the chosen answer is marked by word, shape and `TOK-18`, never by the accent. |
| DD-06 | One reading: the question. R3 adds a line about today, not a second metric, and no history is visible. |
| DD-07 | A low answer costs exactly what a high one costs and never asks for a reason; no streak, no missed-day state and no count of days. |
| DD-01 | R1, R2 and R3 group by `TOK-14` spacing and type; the only surface is the single presented sheet (`TOK-20`), not a wrapper around the answers. |
| DD-08 | One floating layer at a time (`TOK-22`); R3's tonal line has a state reason; nothing else draws a surface. |

- Anti-goals respected: no chart without a sentence — no chart and no count stand without a word (`DD-04`) · at most 1 question per screen — the question and its one answer set, one commit (`DD-03`) · at most 2 type families — `TOK-10` carries the question while every word, label and value stays in the neutral system family · at most 1 accent per view — `TOK-05` on the commit alone · no numeral without a label — "22:04" is a labelled time and "3 check-ins today" is a labelled count · no gradient anywhere · mood carried by word, plain line and shape, never by colour alone
- Signature motifs used: the serif question (`TOK-10`) · the today tint on the day being recorded (`TOK-02`, R3 and the day label); no dot row and no weekly reveal, because the check-in is one day and the week belongs to `WF-SCR-03` and `WF-SCR-08`
- Anti-slop scan (style vocabulary section 5): no card stack — the sheet is the only surface and the answers are type and state, not cards; no pill row; no decorative icon; no gradient — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER/HIGH findings (First Glance holds: the question is the only primary reading, one accent on the commit, one presented layer, and the several-check-ins case is covered inside `S-default`)
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-04 and to DD-03, DD-02, DD-05, DD-06
- ✅ (Splash/onboarding/first screen) not applicable — Kind is main; this screen carries no R0
- ✅ Every SCR-04.Bxx block sits in exactly one region (B01 in R1, B02 in R2, B03 in R3); no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict "on direction"
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has `S-default` and the states its edge cases require (success, error); the several-check-ins case is covered inside `S-default`
- ✅ Adaptivity complete for iPhone (Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion)
- ✅ (Widget) not applicable — this screen is on the iPhone surface
- ✅ (Watch) not applicable — this screen is on the iPhone surface
- ✅ (Extension) not applicable — this screen is on the iPhone surface
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
