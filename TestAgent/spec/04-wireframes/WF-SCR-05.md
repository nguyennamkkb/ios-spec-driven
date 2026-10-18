---
spec: 04-wireframes/WF-SCR-05
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-05-checkin-context@0.1
updated: 2026-10-18
---

# WF-SCR-05 · Wireframe Check-in context
Trace: SCR-05, DD-06
Status: active

## References

- Screen: SCR-05 — add energy, context tags and an optional note to the entry just made
- Surface: iphone, the second step inside the same presented sheet as `WF-SCR-04`
- Governing principles: DD-06 (one reading: the entry as it stands), DD-01 (spacing, no new surface for editing), DD-05 (every addition is a labelled word), DD-07 (the note is never required)
- Option chosen in step 3: SCR-05.B01 option A — additions edited on the entry itself, no separate editor screen

## Layout regions

### R1 · The entry and the energy it still lacks
- Blocks: SCR-05.B01
- Priority: primary — the screen's first glance is the entry as it stands and the one value still missing
- Surface: L1 tonal — the entry line sits on a tonal ground `TOK-19` with the soft container corner `TOK-16` and the today tint `TOK-02`, because it is the object every addition attaches to (DD-08: a surface with an object reason); the energy words group at L0 by `TOK-14` spacing (`TOK-21`)
- Relation: read before anything else; the energy choice follows the entry directly; R2, R3 and R4 stay quieter than the entry
- Principle: DD-06

### R2 · What the day held
- Blocks: SCR-05.B02
- Priority: secondary — context that feeds the week's sentence, never competing with the energy choice
- Surface: L0 none — the ten tag words group by `TOK-14` spacing in the control corner `TOK-15`; a tag carries `TOK-18` only for its selected state (DD-01, DD-08: a border only for selection)
- Relation: after the energy choice and before the note; any number of tags may be chosen, including none, and choosing one again removes it
- Principle: DD-05

### R3 · An optional note
- Blocks: SCR-05.B03
- Priority: tertiary — the last and most optional addition
- Surface: L0 none with one hairline — the note's input boundary is the one place a border is allowed (`TOK-17`, DD-08)
- Relation: after the tags; never required and never prompts on a hard day; the line about its being optional is part of this region
- Principle: DD-07

### R4 · Finish the entry
- Blocks: SCR-05.B04
- Priority: primary as the screen's single action — the commit, the only accented control, with the plain "Keep as it is" alternative beside it
- Surface: L0 none — the summary line groups by type and `TOK-14` spacing; only the commit carries `TOK-05` (DD-02)
- Relation: persistent at the foot of the sheet within one-handed reach (a platform convention); it reads after R1's summary and never scrolls away while R1–R3 scroll
- Principle: DD-02

## Content slots

- **entry-line** · composed text · source: the entry just saved · "Today · Low — heavy and flat; today cost more than it gave · saved 22:04", at most 110 characters; the mood word is always beside its `TOK-24` shape · type `TOK-12`, hour `TOK-13` · color `TOK-03` on `TOK-19` · overflow: wraps with the mood word kept; its plain line drops last
- **energy-prompt** · text · source: fixed copy · "How much did today take?", at most 6 words · type `TOK-11` · color `TOK-03` · overflow: never truncates
- **energy-level** (×3) · control · source: the energy vocabulary · one word of at most 8 characters plus a plain line of at most 50 characters (Spent, Enough, Full), none preselected · type `TOK-12`, mark `TOK-24` · color `TOK-03` value / `TOK-04` plain line, selected state `TOK-18` · overflow: the plain line drops first; the word never truncates
- **tag-hint** · text · source: fixed copy · one line that a tag can be chosen and removed with the same touch · type `TOK-13` · color `TOK-04` · overflow: drops first when the list is tight
- **tag-word** (up to 10) · control · source: the user's own tag list (F-02) · the free words: sleep, work, exercise, people, food, travel, deadline, time alone, outdoors, family · type `TOK-12`, shape `TOK-15` · color `TOK-03` / `TOK-04`, selected state `TOK-18` · overflow: the word never truncates; as many as ten may be selected at once
- **note-field** · control · source: user input · 0–200 characters, usually 0–80 — a sentence, or a paragraph on a hard day · type `TOK-12` · color `TOK-03`, boundary `TOK-17` · overflow: scrolls inside the field; the field grows with its content and never pushes R4 off the sheet
- **note-optional-line** · text · source: fixed copy (UI copy) · "A note is never required, least of all on a hard day.", at most 70 characters · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **summary-line** · text · source: the staged additions on top of the entry · "Today · Low · spent · sleep, work", at most 70 characters; it rewrites as the entry becomes finished · type `TOK-12` · color `TOK-03` · overflow: wraps; the tags part drops first
- **done** · control · source: fixed copy · "Done" · type `TOK-12` · color `TOK-05` (the screen's only accent) · overflow: the label stays
- **keep-as-is** · control · source: fixed copy · "Keep as it is" · type `TOK-12` · color `TOK-04` · overflow: the label stays
- **week-line** · text · source: fixed copy · one line that the week will use these entries once there are enough of them (F-03) · type `TOK-13` · color `TOK-04` · overflow: drops first

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| energy-level | tap | attaches one level to the entry that already exists; choosing a level again changes it | `TOK-28`, `TOK-25` | one choice per addition with no editor (DD-01) |
| tag-word | tap | stages the tag on the entry; choosing it again removes it before Done | `TOK-28`, `TOK-25` | a day is marked, not scored (DD-07) |
| note-field | tap | raises the keyboard; the note stays optional and never blocks the commit | none (system keyboard) | the day can be kept in the user's own words (DD-05) |
| done | tap | writes energy, tags and the note to the entry that exists and returns to `WF-SCR-03` | `TOK-29`, `TOK-26` | one commit finishes the entry (DD-02) |
| keep-as-is | tap | leaves with the mood entry intact and writes none of the staged additions | `TOK-26` | skipping costs nothing and implies no failure (DD-07) |
| sheet close (system convention) | tap or drag | the same outcome as "Keep as it is" — the mood entry is kept and staged additions are discarded | none | leaving is free, and the labelled control states the outcome before it is used (DD-07) |

## States

### WF-SCR-05.S-default · The entry, with nothing added yet
- R1 reads the entry as saved (today, its mood word with its shape, the time) and asks the energy question with three labelled levels, none preselected; R2 offers the ten tag words with none selected; R3 offers the empty note with its optional line; R4 shows the summary as the entry stands now, with "Done" accented and "Keep as it is" plain
- What the user does next: add any one addition or finish — every addition may be omitted

### WF-SCR-05.S-empty · There is no entry to add to
- Regions that change: all of them are replaced by one line
- Replacement content: one line saying that the mood has not been answered yet and that this step needs that answer first, with the way into the check-in question (`WF-SCR-04`); no empty energy control, no tag set and no note are drawn for an entry that does not exist
- What the user does next: open the check-in question — the step is never a dead end

### WF-SCR-05.S-error · An addition could not be written
- Regions that change: R4
- Replacement content: R4 names the addition that failed in `TOK-07` and states that the mood entry is unaffected; Done does not claim success and stays available, the staged values stay on screen, and a retry writes once
- What the user does next: retry the addition, or "Keep as it is" to leave with the mood entry intact

## Adaptivity

- Largest Dynamic Type: R1's entry line wraps and keeps the mood word, and the three energy levels stack vertically; R2's ten tags become a longer labelled reading instead of squeezed words; R3's note field grows with its content; R4 stays reachable while R1–R3 scroll, and the commit stays above the raised keyboard
- Smallest supported screen: R1's entry plain line drops first, then R2's hint, then R4's week line; the mood word, the energy question and the commit stay
- Dark mode: every slot follows its `TOK` pair; the tonal entry line uses the derived dark `TOK-19` and the today tint stays, because it carries meaning rather than an effect
- VoiceOver: reading order R1 → R2 → R3 → R4; the entry line is one element (mood word, its plain line, the saved time); each energy level reads its word, its plain line and whether it is selected; each tag reads its word and "selected" or "not selected"; the note field reads its label and that it is optional; Done reads "Done, finishes the entry"
- Reduce Motion: no motion here except the single acknowledgement (`TOK-25`), which becomes an opacity change; the summary line rewrites in place with no directional move

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-06 | R1 is the one reading — the entry as it stands with the energy it lacks; R2 and R3 are additions to that same object, and no week, count or history appears. |
| DD-01 | The additions group by `TOK-14` spacing around the entry; no editor surface is introduced and no container is added merely to group them. |
| DD-05 | Every energy level and every tag is a labelled word with a plain line; no icon set and no emoji carries a tag. |
| DD-02 | `TOK-05` sits on Done alone; a chosen level and a chosen tag are marked by word, shape and `TOK-18`, not by a second accent. |
| DD-07 | The note is never required, a low day asks for no explanation, and nothing counts days or warns about a gap; the two ways out are clearly named. |
| DD-08 | One hairline, at the note's input boundary (`TOK-17`); one tonal surface, the entry line; everything else stays at L0. |
| DD-03 | The screen asks at most one thing — the energy level, the check-in's own second half; no second question is added. |
| DD-04 | No sentence and no chart appear; the only summary is a line of words. |

- Anti-goals respected: no chart without a sentence — no chart and no sentence appear here · at most 1 question per screen — only the energy level, the check-in's own second half · at most 2 type families — the neutral system family alone; `TOK-10` stays with the question already asked on `WF-SCR-04` and the weekly sentence · at most 1 accent per view — `TOK-05` on Done alone · no numeral without a label — the saved time and the summary line each carry their words · no gradient anywhere · mood and tags carried by words and shapes, never by colour alone
- Signature motifs used: the today tint on the entry being completed (`TOK-02`) · a hairline only at an input boundary (`TOK-17`); no dot row and no serif, because the question was already asked on `WF-SCR-04` and the week is not read here
- Anti-slop scan (style vocabulary section 5): no card stack; no chip soup — the tags group by spacing with one selected state and one control corner, so ten words are a list rather than ten pills; no decorative icon; no gradient — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — 1 HIGH fixed (the no-entry edge case had no state, so a screen reached without an entry had no stated behaviour; `S-empty` now sends the user to `WF-SCR-04` with its reason); no BLOCKER
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-05 and to DD-06, DD-01, DD-05, DD-07
- ✅ (Splash/onboarding/first screen) not applicable — Kind is main; this screen carries no R0
- ✅ Every SCR-05.Bxx block sits in exactly one region (B01 in R1, B02 in R2, B03 in R3, B04 in R4); no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict "on direction"
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has `S-default` and the states its edge cases require (empty — no entry to add to, with the way into `WF-SCR-04`; error on a failed addition)
- ✅ Adaptivity complete for iPhone (Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion)
- ✅ (Widget) not applicable — this screen is on the iPhone surface
- ✅ (Watch) not applicable — this screen is on the iPhone surface
- ✅ (Extension) not applicable — this screen is on the iPhone surface
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
