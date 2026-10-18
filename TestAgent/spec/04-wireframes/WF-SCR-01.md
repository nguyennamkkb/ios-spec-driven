---
spec: 04-wireframes/WF-SCR-01
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-01-first-checkin@0.1
updated: 2026-10-18
---

# WF-SCR-01 · Wireframe First check-in
Trace: SCR-01, DD-03
Status: active

## References

- Screen: SCR-01 — log the first real check-in (mood and energy) while the app says why it asks
- Surface: iphone
- Governing principles: DD-03 (the question is the interface — the first-run idea is an action, not a message), DD-05 (every answer carries its word and a plain description), DD-02 (one accent, on the commit)
- Option chosen in step 3: try the real check-in inside onboarding, no message page (option A)

## Layout regions

### R0 · Launch screen

- Keeps: the page ground `TOK-01`, the status area the system draws, and nothing else — no navigation bar exists on this screen, so the launch screen has no bar to keep
- Drops: the question, the answers, the progress line and every word of copy (the launch image cannot be localised)
- Matches: light and dark appearance, and the current orientation
- Relation: the launch screen is replaced by R1 with no visible change of ground; the first frame the user sees must be the question appearing on the same page, never a flash of a different field
- Note: returning users land on `WF-SCR-03`, whose launch region keeps the same ground; one static launch image therefore serves both cases (per `_inventory.md` §Splash and onboarding)

### R1 · The first question

- Blocks: SCR-01.B01
- Priority: primary — the one thing a new user does here
- Surface: L0 none — grouping comes from spacing and the type scale, because this question must read as the app's own screen (it is the same question as `SCR-04.B01`), not as an onboarding page
- Relation: visible without scrolling at the default text size; R2 and R3 sit below it and R3 stays visible at every text size
- Principle: DD-03

### R2 · Why the app asks

- Blocks: SCR-01.B02
- Priority: secondary — it answers the question "why am I being asked this" without competing with the answer
- Surface: L0 none — one caption line in `TOK-13` and `color.text.secondary`; no container, because a container would make the explanation look like a required step (DD-01)
- Relation: sits after R1 in reading order and collapses to a single truncated line on the smallest screen
- Principle: DD-01

### R3 · Step and the way past

- Blocks: SCR-01.B03
- Priority: tertiary — progress and the exit, both read only when wanted
- Surface: L0 none — a progress line and a Skip control in `TOK-12`; no bar, no dots
- Relation: always visible, never scrolled away: the content above scrolls while R3 holds its place at the largest text size
- Principle: DD-07 (leaving must cost nothing and imply no failure)

## Content slots

- **question** · text · source: fixed copy · at most 8 words ("How did today feel?") · type `TOK-10` · color `TOK-03` · overflow: wraps to at most three lines at the largest size, never truncates
- **answer-option** (×4) · control · source: the mood vocabulary shared with `SCR-04.B01` · word at most 12 characters plus a description of at most 60 characters · type `TOK-12` · mark `TOK-24` · color `TOK-03` / `TOK-04` · state border `TOK-18` · overflow: the description drops first, the word never truncates
- **why-line** · text · source: fixed copy · at most 90 characters ("After a week, this is what the app can tell you about your mood.") · type `TOK-13` · color `TOK-04` · overflow: one line on the smallest screen, never pushes R1
- **energy-step** · control · source: user input · three labelled levels, each a word with a plain line (Spent, Enough, Full), no numeral without its word · type `TOK-12` · mark `TOK-24` · overflow: not applicable
- **progress** · text · source: the onboarding state · "Step 1 of 2" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **skip** · control · source: the onboarding state · "Skip for now" · type `TOK-12` · color `TOK-04` with full-size target · overflow: not applicable

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| answer-option | tap | selects the word; the entry is held, not yet saved | `TOK-28` haptic.select, `TOK-25` motion.feedback | one answer is one decision (DD-03) |
| energy-step | tap or drag the level | sets energy for the same entry | `TOK-28` | energy arrives after the mood, never before it (DD-06) |
| commit (the last answer's confirmation) | tap | saves the entry for real — the try-it result is an actual entry, not a demo (step 3, option A) — and reveals the energy beat on the same entry; finishing the step moves the run to `WF-SCR-02` | `TOK-29` haptic.success, `TOK-25` | the first-run value is the entry itself (KPI-01) |
| skip | tap | leaves onboarding and lands on `WF-SCR-03` in `S-empty` | none | leaving is free (DD-07) |

## States

### WF-SCR-01.S-default · First launch

- R1 holds the question with no answer selected, the commit is disabled and says in words why ("pick one to continue" as the control's helper, not as a tooltip)
- R2 reads the why line once; R3 reads "Step 1 of 2" and Skip

### WF-SCR-01.S-success · The first entry exists

- R1 keeps the chosen word with its mark and its description, R2 is replaced by the line that the entry now exists ("saved · this is your first entry"), R3 replaces Skip with the way on to `WF-SCR-02`
- Nothing celebrates: one haptic and one sentence (DD-02, DD-07)

### WF-SCR-01.S-error · The entry could not be saved

- R1 keeps the chosen answer (the user's input is never lost), a line states what failed and what to do ("not saved · try again"), and the commit stays available
- No dead end: Skip remains visible

### WF-SCR-01.S-offline · Saved on the device, not yet synced

- R1 shows the answer with a pending mark (`TOK-08`), and R2 states in one line that the entry is on the device and will sync

## Adaptivity

- Largest Dynamic Type: R1's question wraps to at most three lines and the answers become a single column; the descriptions drop before any word truncates; R3 stays visible while R1 scrolls
- Smallest supported screen: R2 collapses to one line; R1 keeps the question and two of its answers visible without scrolling
- Dark mode: every slot follows its `TOK` pair; no element draws its own ground, so the derived dark appearance changes nothing but the token values
- VoiceOver: reading order R1 → R2 → R3; the progress reads "Step 1 of 2"; each answer reads its word, then its description, then whether it is selected; Skip reads "Skip, leaves onboarding"
- Reduce Motion: `TOK-25` feedback becomes an opacity change; nothing moves position

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-03 | R1 is the question and the only primary region; the entry is saved from the answer itself, with no separate form and no explanation page before it |
| DD-05 | Every answer option carries a word plus a one-line description (content slots), so a user who cannot name the feeling still finds the word (MKT-07) |
| DD-02 | The accent appears only on the commit; a selected answer is marked by its mark, its description and `TOK-18`, not by a second accent |
| DD-01 | R2 and R3 are grouped by spacing and type at L0; no container anywhere on a first-run screen |
| DD-07 | Skip is always visible and phrased as leaving, not as failing; nothing counts a streak |

- Anti-goals respected: no chart anywhere · exactly one question on the screen (energy is the second step of the same answer, not a second question) · two type families (the serif `TOK-10` and the neutral `TOK-12`/`TOK-13`) · one accent on the commit · no numeral without a label (energy levels carry words) · no gradient · mood carried by mark plus word, never by colour alone
- Signature motifs used: the serif question (R1) and the word-with-description answer; the today tint is not used because onboarding is not a day
- Anti-slop scan (style vocabulary section 5): no card stack, no gradient, no decorative icon, no equal-weight blocks — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — 3 HIGH fixed (the energy step read as four levels against `SCR-01.B01`'s three; the commit handed the run to `SCR-05` instead of `SCR-02`, contradicting `SCR-01.B03` and the two-step inventory; the smallest-screen note counted the wrong answer set); no BLOCKER
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-01 and to DD-03, DD-05, DD-02
- ✅ Meets section 6 of onboarding-wireframes.md: one idea (the real check-in), a specific primary label via the commit, Skip always visible, R0 described here as the launch screen's first screen
- ✅ Every SCR-01.Bxx block sits in exactly one region; no element outside a block
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review slot; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states its edge cases require (success, error, offline)
- ✅ Adaptivity complete for iPhone
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
