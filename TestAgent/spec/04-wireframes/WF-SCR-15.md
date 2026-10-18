---
spec: 04-wireframes/WF-SCR-15
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-15-watch-glance@0.1
updated: 2026-10-18
---

# WF-SCR-15 · Wireframe Today glance
Trace: SCR-15, DD-06
Status: active

## References

- Screen: SCR-15 — see whether today already has an entry, and the day's mark, without opening anything
- Surface: watch — complications on the watch face, in the circular (`accessoryCircular`), `accessoryCorner`, rectangular (`accessoryRectangular`) and inline (`accessoryInline`) families
- Governing principles: DD-06 (one dominant reading per family), DD-05 (every family keeps its label; the inline family is the proof that no state is shape-only), DD-07 (a state, never a streak), DD-02 (nothing competes with the one mark)
- Option chosen in step 3: one composition whose families differ only in room (option A), so a user who changes faces does not have to relearn the complication
- Target overrides (from `02-design-direction` §7): no page and no sentence — the complication answers "does today have an entry" and asks nothing; the dimmed Always-On treatment keeps the primary content and drops the secondary; no tonal grouping
- Independence: reads the watch's own copy of the shared store and never waits for the phone; a state that has not synced says so in words

## Layout regions

#### accessoryCircular

### R1 · The day's state as one mark (circular)

- Blocks: SCR-15.B01
- Priority: primary — the dominant object, read within a second of a wrist raise
- Surface: L0 none — DD-01 is overridden on the wrist: the face is the ground, so the app draws the mark and its caption and nothing else
- Relation: the family's only region; everything else in this family is caption size or absent
- Principle: DD-06

- Not shown in `accessoryCircular`: SCR-15.B02 and SCR-15.B03 — a circular family has room for one object and its caption, and the count is the first thing dropped.

#### accessoryCorner

### R2 · The day's state as one mark (corner)

- Blocks: SCR-15.B01
- Priority: primary — the same dominant object, placed by the face's own corner convention
- Surface: L0 none — the mark and its caption only; the face supplies the ground
- Relation: the corner family's only region; the label stays at caption size
- Principle: DD-06

- Not shown in `accessoryCorner`: SCR-15.B02 and SCR-15.B03 — the corner holds one mark and its caption.

#### accessoryRectangular

### R3 · The labelled state line (rectangular)

- Blocks: SCR-15.B02
- Priority: primary — the family's own shape is a line of words, so the label is never dropped
- Surface: L0 none — one line of the family's own type; the mark travels inside this line as B02's own data, never as a second region
- Relation: read first; R4 is added below it only when a week's count exists
- Principle: DD-05

### R4 · The week at caption size (rectangular)

- Blocks: SCR-15.B03
- Priority: tertiary — the optional third reading, and the first thing dropped when luminance or room runs out
- Surface: L0 none — seven small shapes plus their label at caption size, separated from R3 by `TOK-14`
- Relation: never separately tappable; it disappears before R3 at any compression
- Principle: DD-05

- Not shown in `accessoryRectangular`: SCR-15.B01 as a standalone mark — in this family the day's state is the line's own shape (B02), not a second dominant object.

#### accessoryInline

### R5 · The labelled state line (inline)

- Blocks: SCR-15.B02
- Priority: primary — words alone, because this family has room for one line and no object
- Surface: L0 none — a single line in the family's own type
- Relation: the whole family is this line; a tap opens the matching destination for the day
- Principle: DD-05

- Not shown in `accessoryInline`: SCR-15.B01 (no room for a mark) and SCR-15.B03 (no room for a second reading) — the inline family is the proof that a state is never shape-only.

## Content slots

Each slot is listed once; the family it appears in is fixed by the regions above.

- **state-mark** · mark · source: `TOK-24` · one shape per mood level when the day has an entry, the empty outline when it does not; non-text · color `TOK-34` · overflow: the silhouette is what survives the dimmed and tinted renderings; only the fill drops
- **state-word** · text · source: the shared store on the watch · "logged" (6 letters) or "no entry" (8 letters), at caption size inside R1 and R2 · type `TOK-34` · color `TOK-03` · overflow: never truncated; it is the caption the family is sized to
- **state-line** · text · source: the shared store on the watch · "logged · steady" or "no entry · log"; the mood word is the longest the vocabulary allows · type `TOK-34` · color `TOK-03` · overflow: the mood word is never dropped; the line is never truncated, only shortened to "no entry · log"
- **waiting-line** · text · source: the last write's sync state · "waiting for the phone" (21 letters) · type `TOK-34` · color `TOK-04` · overflow: never truncated; it replaces the state word rather than sitting beside it
- **week-count** · text plus seven small shapes · source: the current week's entries · "5 of 7 days" with its label; the numeral never appears alone · type `TOK-34` · color `TOK-04` · overflow: dropped whole, never partially shown
- **premium-line** · text · source: the entitlement read on the watch · "the check-in is part of premium" — reached only through R3's destination, never on the face · type `TOK-34` · color `TOK-04` · overflow: never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| the day's state (R1, R2) | tap | deep-link intent to SCR-03 in `S-default` when today has an entry, and to SCR-14 in `S-default` when it has none | `TOK-28` on the tap | the face answers, the tap continues the day (DD-06) |
| the state line (R3, R5) | tap | deep-link intent to SCR-03 in `S-default` with an entry, to SCR-14 `S-default` without one | `TOK-28` | the same rule in the families that are words rather than objects |
| the week count (R4) | tap | falls through to the same destination as R3; it is not separately tappable | none | the week is context for today, not a second door (DD-06) |
| the complication (any family) | no gesture | nothing moves on its own; the state is already filled when the wrist turns | none | nothing pulses or counts to attract attention (DD-07) |
| the premium destination (SCR-14) | tap in SCR-14 | SCR-14 states the premium requirement in words and points to SCR-10 | none | the state itself is never hidden by a lapse (NFR-10) |

## States

### WF-SCR-15.S-default · A state to read
- Regions that change: every family's primary region
- Replacement content: R1 and R2 carry the mark with its caption; R3 and R5 carry the labelled state line; R4 carries the week count
- What the user does next: nothing, or one tap to today's page (SCR-03) or to the check-in (SCR-14)

### WF-SCR-15.S-empty · No entry yet
- Regions that change: every family's primary region
- Replacement content: the empty outline with "no entry" (R1, R2) or "no entry · log" (R3, R5); the honest first state, with the tap going to SCR-14
- What the user does next: tap to check in, or leave it — the empty outline is not a prompt and carries no colour of alarm

### WF-SCR-15.S-loading · Waiting for the first sync
- Regions that change: R3 and R5
- Replacement content: "waiting for the phone" in words instead of a state word, so the complication never claims "no entry" before the phone has spoken
- What the user does next: nothing; the state arrives with the next render and a tap still opens SCR-14

### WF-SCR-15.S-offline · The phone is not reachable
- Regions that change: R3 and R5
- Replacement content: the state is read from the watch's own store and stays correct for everything logged on the wrist; a pending write keeps the "waiting for the phone" line
- What the user does next: check in on the wrist (SCR-14); nothing about the glance blocks

### WF-SCR-15.S-success · The mark just filled
- Regions that change: the primary region of every family, at its next render
- Replacement content: the same mark the user just chose on the wrist, filled without an announcement and with no notification
- What the user does next: nothing; the raise already answered the question

## Adaptivity

- Dimmed Always-On: the mark keeps its shape and loses its fill; the state word and R4 drop, so the primary content stays and the secondary goes (NFR-05)
- Tinted faces: the shape carries the state alone with no hue, and the label stays at the family's caption where the family holds one; `TOK-34` is the proof for every family in this rendering
- Smallest case: R1, R2 and R5 keep their one object or one line; R3 keeps the state line and R4 drops before it
- Largest Dynamic Type: the line families shorten to "no entry · log" rather than truncating; the shape families keep the caption at the family's own type role
- VoiceOver: one sentence at every family ("today has an entry, steady"), so the meaning does not change when the user changes faces; in the rectangular family the day's state is read before the week count, and the count reads as "5 of 7 days" with its label, never as seven separate marks
- Reduce Motion: nothing animates on the face; the mark's fill arrives with the render, not with a transition

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-06 (overridden) | Restated below: one dominant object per family, the week only where room survives, everything else at caption size |
| DD-05 | Every family keeps its label: R3 and R5 carry words, R1 and R2 carry a caption, R4's count always reads "of 7 days", and the inline family proves that no state is shape-only |
| DD-07 | The complication shows a state, never a streak and never a missed day; an empty day reads "no entry" and nothing counts up |
| DD-02 | No accent is introduced: there is one mark and one label, so nothing competes for attention |
| DD-01 (overridden) | Restated below: the watch face is the ground, so the app draws only the mark and its label and separates them by `TOK-14` and weight |
| DD-04 (overridden) | Restated below: no sentence appears on the wrist; the complication answers and asks nothing |
| DD-08 (overridden) | Restated below: the system's dimmed treatment replaces tonal grouping and the app adds no container |

- Anti-goals measured here: no chart without a sentence — no chart on the face · at most one question per screen — the complication asks nothing · at most two type families — the family's own type at two roles, the mark's caption and its value · at most one accent per view — none · no numeral without a label — "5 of 7 days" only · no gradient — none · mood never carried by colour alone — shape plus word in every family and in the dimmed state
- Target overrides restated: DD-01 and DD-08 — no page and no tonal grouping, so the face is the field and the dimmed treatment carries the hierarchy; DD-04 — no sentence on the wrist; DD-06 — the wrist is a glance surface, so one reading per family and the week drops first
- Signature motifs used: the mood shape (R1, R2, and inside R3) stands in for the today tint, which the face does not have; the dot row appears only as R4's seven small shapes at caption size; no serif
- Anti-slop scan (style vocabulary section 5): no card stack, no badge, no decorative illustration, no centred hero, no gauge that needs a legend, no gradient — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — HIGH fixed: the rectangular family's reading order put the week count beside the day's state with no order stated (state now read first); MEDIUM fixed: slots are family-scoped and the caption's tinted-face rendering is stated. No BLOCKER.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-15 and to DD-06, DD-05, DD-07
- ✅ One primary glance region per family, visible without scrolling at the smallest case; R4 is tertiary and drops first
- ✅ Every SCR-15.Bxx block sits in exactly one region per family, or is marked "not shown" with its reason
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the target overrides, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has default, empty, loading, offline and success
- ✅ Watch adaptivity complete: dimmed Always-On, tinted faces, smallest case, largest Dynamic Type, VoiceOver, Reduce Motion
- ✅ One composition whose families differ only in room; no crown or scroll interaction is needed on a face, and none is invented
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
