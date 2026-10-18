---
spec: 04-wireframes/WF-SCR-12
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-12-widget-today@0.1
updated: 2026-10-18
---

# WF-SCR-12 · Wireframe Today widget
Trace: SCR-12, DD-06
Status: active

## References

- Screen: SCR-12 — see today's state and log a mood without opening the app
- Surface: widget — one kind serving `systemSmall`, `systemMedium`, `accessoryCircular`, `accessoryRectangular` and `accessoryInline`
- Governing principles: DD-06 (one reading per family), DD-05 (words before chrome — every value keeps its word), DD-02 (the one accent sits on the in-place commit), DD-07 (an empty day is stated as today's fact)
- Option chosen in step 3: the four labelled words in place (option B), with option A's single labelled control as the fallback in the two accessory families
- Target overrides (from `02-design-direction` §7): no white page ground, no long sentence (the declared short form only), no tonal grouping — separation by `TOK-14` spacing and weight only, and the system surface is the field
- Privacy rule of §7: no mood value is readable on a locked device

## Layout regions

#### systemSmall

### R1 · Today's state (small)

- Blocks: SCR-12.B01
- Priority: primary — the widget exists to answer "what is today" before the control is read
- Surface: L0 none — DD-01 is overridden for this surface: the wallpaper owns the ground, so the state is separated from the control by `TOK-14` and weight, never by a container the app draws
- Relation: always visible without scrolling; R2 is read only after this answer
- Principle: DD-06

### R2 · Log in place (small)

- Blocks: SCR-12.B02
- Priority: secondary — present only while today has no entry; the one action that fills R1
- Surface: L0 none — the commit is separated by `TOK-14` and weight; the accent lives on the control's own fill, not on a wrapper
- Relation: absent once R1 holds an entry, and R1 then takes the whole family
- Principle: DD-02

- Not shown in `systemSmall`: SCR-12.B03 and SCR-12.B04 — both drop before B01 (DD-06), and this family holds the state and one action only.

#### systemMedium

### R3 · Today's state (medium)

- Blocks: SCR-12.B01
- Priority: primary — same answer as R1, with room beside it
- Surface: L0 none — DD-01 overridden as above; the state is separated from its neighbours by `TOK-14`
- Relation: the row is read first; R4, R5 and R6 follow in that order of value
- Principle: DD-06

### R4 · Log in place (medium)

- Blocks: SCR-12.B02
- Priority: secondary — only while today has no entry
- Surface: L0 none — the accent sits on the commit control; no container groups the four words
- Relation: absent once today has an entry, never pushing R5 or R6 off the family
- Principle: DD-02

### R5 · The week as a dot row (medium)

- Blocks: SCR-12.B03
- Priority: tertiary — the app's structural signature carried at day resolution
- Surface: L0 none — seven marks plus their label, separated from R4 and R6 by `TOK-14`; no frame is drawn
- Relation: sits after the log control and drops whole before B01; absent in every other family
- Principle: DD-05

### R6 · The week's short form (medium)

- Blocks: SCR-12.B04
- Priority: tertiary — the sentence layer's only appearance here
- Surface: L0 none — one line of `TOK-32` type, separated by `TOK-14`
- Relation: the lowest-value line; it drops before R5, and R5 drops before B01
- Principle: DD-04

#### accessoryCircular

### R7 · The day's state, redacted while locked (circular)

- Blocks: SCR-12.B01
- Priority: primary — one shape with its caption, read on a Lock Screen or a watch-face-adjacent face
- Surface: L0 none — the system renders the family against the wallpaper; the app draws the shape and its caption only
- Relation: while the device is locked the caption is the neutral labelled state and the shape is withheld
- Principle: DD-05

### R8 · One labelled control (circular)

- Blocks: SCR-12.B02
- Priority: secondary — the family's one action, present only while today has no entry, so the state keeps first glance
- Surface: L0 none — one labelled target, no accent added by the app
- Relation: present only while today has no entry; it hands the question to SCR-04 instead of asking it here
- Principle: DD-03

- Not shown in `accessoryCircular`: SCR-12.B03 and SCR-12.B04 — this family holds a single control and a single mark.

#### accessoryRectangular

### R9 · The day's state (rectangular)

- Blocks: SCR-12.B01
- Priority: primary — the shape plus its word on one Lock Screen line
- Surface: L0 none — the shape and its caption, separated by `TOK-14`
- Relation: the caption is the neutral labelled state while the device is locked
- Principle: DD-05

### R10 · One labelled control (rectangular)

- Blocks: SCR-12.B02
- Priority: secondary — the family's one action, present only while today has no entry
- Surface: L0 none — one labelled target, no accent added by the app
- Relation: present only while today has no entry; the question moves to SCR-04
- Principle: DD-03

- Not shown in `accessoryRectangular`: SCR-12.B03 and SCR-12.B04 — the family holds one mark and one control.

#### accessoryInline

### R11 · The labelled state line (inline)

- Blocks: SCR-12.B01
- Priority: primary — one line of words, and the only reading this family holds
- Surface: L0 none — a single line of `TOK-32` type in the system's own rendering
- Relation: the whole family is this line; a tap opens today's page
- Principle: DD-05

- Not shown in `accessoryInline`: SCR-12.B02, SCR-12.B03 and SCR-12.B04 — one line cannot hold a control, a dot row or a second reading.

## Content slots

Each slot is listed once; the families it appears in are fixed by the regions above, and a slot a family cannot hold is dropped whole rather than shrunk below its label.

- **today-word** · text · source: the shared store (today's entry) · one of the mood vocabulary's words, longest "steady"; the empty state reads "no entry yet"; the locked state reads "today: logged" · type `TOK-32` · color `TOK-31` · overflow: the word is never truncated; the family is sized to it and the redacted form keeps its length
- **today-mark** · mark (shape) · source: `TOK-24` · one shape per mood level, or the empty outline; non-text · color `TOK-06`, or `TOK-31` where the tint is removed · overflow: the silhouette never changes; the fill is what drops in the dimmed and tinted renderings
- **today-energy** · text · source: the entry's labelled energy level · longest "energy: enough" · type `TOK-32` · color `TOK-04` via `TOK-31` · overflow: drops before the mood word and never stands without its label
- **log-answer** · control, four labelled words · source: the mood vocabulary · "rough", "low", "steady", "good"; longest 6 letters · type `TOK-32` · color `TOK-05` on the commit, weight and a filled shape where the tint is removed (`TOK-31`) · overflow: the words are never truncated; a family that cannot hold four holds one labelled control instead (R8, R10)
- **log-single** · control · source: fixed copy · "Log a mood" · type `TOK-32` · color `TOK-31` · overflow: never truncates
- **week-dots** · mark row · source: the current week's entries · seven shapes, one per day, today's dot marked · color `TOK-06`, today's dot by `TOK-02` only where a tint survives · overflow: the row is dropped whole and never shows partially
- **week-label** · text · source: fixed copy plus the shared store · visible "this week"; VoiceOver "this week, 5 of 7 days logged" · type `TOK-32` · color `TOK-04` via `TOK-31` · overflow: the visible label drops before the dots; the announced range is always kept
- **short-form** · text · source: the weekly driver · "sleep lifts your mood", at most five words; the pre-sentence line "not enough entries yet" · type `TOK-32` · color `TOK-31` · overflow: never truncated — the string is composed for the family and the region is dropped when it cannot fit (DD-04)
- **premium-line** · text · source: the cached entitlement · "checking in from the widget is part of premium", shortened to the family before it is shown · type `TOK-32` · color `TOK-04` via `TOK-31` · overflow: shortened before display, never cut mid-phrase
- **retry-line** · text · source: a failed write · "not saved · try again" · type `TOK-32` · color `TOK-07` via `TOK-31` · overflow: never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| today's state (R1, R3, R7, R9, R11) | tap | deep-link intent to SCR-03 in `S-default`, showing the day the widget carries; when today has no entry the destination is SCR-03's empty state, which offers the check-in | none | the user already looked at today, so the day page is where they land (DD-06) |
| a mood word (R2, R4) | tap | writes today's entry through the App Intent into the shared store and reloads R1/R3 in place, with no app launch | `TOK-29` and `TOK-25` | the question is answered where it is asked (DD-03) |
| the single control (R8, R10) | tap | deep-link intent to SCR-04 in `S-default`, the check-in question | none | a family with one control cannot show four answers, so the question moves there (DD-03) |
| the dot row (R5) | tap | deep-link intent to SCR-07 in `S-default` | none | the week is the unit behind today (DD-06) |
| the short form (R6) | tap | deep-link intent to SCR-08 in `S-default` | none | the short form is the sentence layer's door (DD-04) |
| a failed write (any family) | — | the previous state stays and the retry line replaces the control's confirmation | the system warning haptic | a failure is stated, never silent (DD-05) |
| the premium line | tap | deep-link intent to SCR-10 in `S-default`; no answer is written | none | the limit is said in words and the state stays visible (DD-05, NFR-10) |

## States

### WF-SCR-12.S-default · Today, with a state to read
- Regions that change: the state region of every family; R2/R4 are absent once today has an entry
- Replacement content: the mark and its word; the second line is today's energy when the entry carries one and the four words when it does not; R5 and R6 are present in `systemMedium` only
- What the user does next: read the day, or answer the words where it is empty; a tap on the state opens SCR-03
- Stale data: the widget renders the last stored state at its own refresh points (after a check-in, at the reminder hour and at the day change); after midnight the day boundary is computed, so the mark clears and "no entry yet" returns even when the app never ran

### WF-SCR-12.S-placeholder · Before the first entry (gallery and first timeline)
- Regions that change: every family; the layout is held at its final shape with content redacted
- Replacement content: redacted bars at the mood word's length, the four words shown as unselected labels, the dot row and the short form with their marks withheld; the whole widget is announced as "MoodTracker, loading"; no sample mood is ever shown
- What the user does next: nothing, or wait for the first entry; a tap in the gallery still opens SCR-03

### WF-SCR-12.S-empty · No entry yet
- Regions that change: the second line of R1, R3, R7, R9 and R11
- Replacement content: "no entry yet" with the log control beneath it where the family holds one, and the empty outline in place of the mood shape; no illustration (`TOK-23` stays in the app) and no promotion line
- What the user does next: tap a word to log (R2, R4) or tap the single control to answer in SCR-04 (R8, R10)

### WF-SCR-12.S-error · A write did not go through
- Regions that change: only the region that carried the control
- Replacement content: the previous state is kept and the labelled retry line appears with `TOK-07`; no second question and no silent failure
- What the user does next: tap the retry line to try again inside the widget, or open SCR-03 to finish there

## Adaptivity

- Tinted and accented rendering: colour is removed, so the mood shape carries the level and the commit control keeps full weight and a filled shape instead of `TOK-05`; every value keeps its word (`TOK-31`), and no state is distinguished by hue alone; the week dots keep their silhouettes and today's dot is marked by weight where the today tint is gone
- Luminance-reduced Lock Screen: R7, R9 and R11 sit against the wallpaper; while the device is locked the mood word and shape are replaced by the neutral labelled state ("today: logged" / "log a mood"), so no mood value is readable there
- Target separation: adjacent answers keep a separation that prevents a mis-tap selecting a neighbouring mood; where a family cannot hold four separated targets, the four words collapse to the single labelled control (option A's fallback) instead of shrinking the targets
- Smallest family: `accessoryInline` keeps the one labelled line (B01); `accessoryCircular` keeps the shape with one caption and one control; `systemSmall` keeps B01 and B02 and drops the week row and the short form
- Largest Dynamic Type: the widget's own scale (`TOK-32`) reflows; the mood word is never truncated, the energy line drops before it, R5 drops whole, and the short form is composed to fit rather than cut
- VoiceOver: the widget is one element per family, reading the state first and its second line second ("today, steady, energy: enough"); the dot row announces the range ("this week, 5 of 7 days logged") instead of seven marks; each tap target carries its own label and hint, and a mood word reads its word before its action
- Reduce Motion: the in-place fill becomes an opacity change instead of `TOK-25`'s scale

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-06 | One reading per family: the state first (R1, R3, R7, R9, R11), then the log control (R2, R4, R8, R10), then the week row (R5) and the short form (R6), and the last two drop before the first |
| DD-05 | Every value keeps its word in every rendering: the mood word beside the shape, the week announced as "5 of 7 days logged", the locked state named in words, and no bare numeral anywhere |
| DD-02 | `TOK-05` sits on the in-place commit only (R2, R4); once today has an entry no element carries the accent, and the tinted rendering replaces the hue with weight and a filled shape |
| DD-03 | R2 and R4 deliver the question as its own answers in place; the single-control families (R8, R10) hand the question to SCR-04 rather than to a form |
| DD-07 | An empty day reads "no entry yet", never "missed"; no streak exists and the week is a count of days that have an entry |
| DD-01 (overridden) | Restated below: the wallpaper owns the ground, so regions are separated by `TOK-14` and weight and the app draws no container |
| DD-04 (overridden) | Restated below: only the declared short form appears (R6), composed to its family, never a truncation of the long sentence |
| DD-08 (overridden) | Restated below: no tonal grouping exists in the tinted and accented renderings, so the system surface is the only field |

- Anti-goals measured here: no chart without a sentence — no chart exists; the widget holds only the dot row (R5) and the short form (R6) · at most one question per family — R2/R4 is the only question and it is absent once today has an entry · at most two type families — system type at the widget scale (`TOK-32`) only · at most one accent per view — `TOK-05` on the commit alone, and none after the entry exists · no numeral without a label — "5 of 7 days logged" carries its label and no bare number appears · no gradient — none; the system surface is flat · mood never carried by colour alone — shape plus word in every family, in tinted, accented and luminance-reduced renderings
- Target overrides restated: DD-01 — the widget cannot carry the white page ground, so the wallpaper owns it; DD-04 — the widget cannot show the long sentence, so R6 carries the declared short form; DD-08 — the widget cannot group by tone, so separation is `TOK-14` spacing and weight only and the system surface is the field
- Signature motifs used: the dot row for the week (R5) and the today tint on today's dot where a tint survives; the serif sentence is not used — only its declared short form, in the widget's own scale
- Anti-slop scan (style vocabulary section 5): no card stack, no badge, no decorative illustration, no centred hero, no nested container, no gradient — nothing found
- Privacy: no mood value is readable on a locked device; R7, R9 and R11 show a neutral labelled state while locked
- Review: `mobile-ui-master` mode=review target=lowfi — HIGH fixed: R8 and R10 carried the family's only control at the same priority as the state (now secondary), and the four answer targets had no separation rule (target separation plus the single labelled control as fallback added to Adaptivity); MEDIUM fixed: slots are now scoped to the families. No BLOCKER.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-12 and to DD-06, DD-05, DD-02, DD-07
- ✅ One region group per supported family (`systemSmall`, `systemMedium`, `accessoryCircular`, `accessoryRectangular`, `accessoryInline`), family named in every region title
- ✅ Every SCR-12.Bxx block sits in exactly one region per family, or is marked "not shown" with its reason (B03 and B04 drop before B01)
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the target overrides, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has default, placeholder, empty and error; stale data is stated
- ✅ Widget adaptivity complete: tinted and accented rendering, luminance-reduced Lock Screen, smallest family, largest Dynamic Type, VoiceOver for the whole widget and each tap target
- ✅ Slots sized to real data at the smallest family; `S-placeholder` present; every tap target names its deep-link intent
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
