---
spec: 04-wireframes/WF-SCR-06
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-06-day-page@0.1
updated: 2026-10-18
---

# WF-SCR-06 · Wireframe Day page
Trace: SCR-06, DD-06
Status: active

## References

- Screen: SCR-06 — read or amend one day in full
- Surface: iphone, opened as a page in the single stack
- Governing principles: DD-06 (the page answers one question: what this day held), DD-05 (every value is a labelled word and the day is named in words), DD-01 (grouping by spacing, today marked by the warm tint), DD-08 (no surface without a reason)
- Option chosen in step 3: SCR-06.B01 option A — the day's entries listed as entries; SCR-06.B03 option A — a visible day control with the horizontal gesture only as a shortcut

## Layout regions

### R1 · The day's entries
- Blocks: SCR-06.B01
- Priority: primary — the page answers one question, what this day held, and the entries are that answer
- Surface: L0 none — the entries are text on the page ground (`TOK-01`), grouped by `TOK-14` spacing and by their hours; no container is drawn around an entry (DD-01, DD-08, `TOK-21`)
- Relation: the whole point of the page; R2's amendment attaches to the entry it changes, and R3's day control stays reachable while R1 scrolls
- Principle: DD-06

### R2 · The day's context: energy, tags and the note
- Blocks: SCR-06.B02
- Priority: secondary — the page is read more than written; the amendment is one quiet pass after reading
- Surface: L0 none with one hairline at the note's input boundary (`TOK-17`) and at the selected tag (`TOK-18`); a tag keeps the control corner `TOK-15` (DD-08: a border only for input or selection)
- Relation: follows the entries it amends and is the page's single editing pass — a tap on an entry brings that entry's fields here, so the same energy, tag or note is never edited in two places; the commit is the only accent and appears with a staged change; no edit is ever forced, so the region can be passed entirely
- Principle: DD-05

### R3 · Moving to another day
- Blocks: SCR-06.B03
- Priority: secondary — the day's own label is the page's identity and the control to move, but it never grows louder than the entries
- Surface: L0 none — the day label is the page's single title in `TOK-11`, with its neighbour actions as labelled words in `TOK-12`; a jump to a distant day opens the app's one presented layer (L3, `TOK-20`) (DD-05, DD-08)
- Relation: visible without scrolling while R1 scrolls, so a week is felt by moving; the system Back (a platform convention) returns to the page this day was opened from and belongs to this step's navigation, stated here rather than given a region
- Principle: DD-05

## Content slots

- **entry-block** (repeats per entry) · composed · source: the day's stored entries · per entry: the mood word with its `TOK-24` shape, the energy as a labelled value, the hour ("08:20"), the tag words and the note as up to 60 words · type `TOK-12` for words and values, `TOK-13` for the hour · color `TOK-03` / `TOK-04`, mark `TOK-06` · overflow: the note is shortened in place with the rest reachable on the entry; the mood word and the hour never truncate
- **pending-mark** · mark plus text · source: the sync state of one entry · `TOK-08` with "waiting to sync", one per unsynced entry, each with its own retry · type `TOK-13` · color `TOK-08` · overflow: never truncates
- **entry-remove** · control · source: fixed copy · a labelled destructive action on one entry, away from the entry's reading and confirmed through the system's own destructive convention · type `TOK-12` · color `TOK-04` · overflow: not applicable
- **day-empty-line** · text · source: fixed copy · one plain line that the day holds nothing yet · type `TOK-12` · color `TOK-04` · overflow: never truncates
- **context-energy** · control · source: the day's stored energy · a labelled value with the level words; when the day's entries disagree it reads as the day's value · type `TOK-12` · color `TOK-03` · overflow: the label is always present, never a bare numeral
- **context-tags** · control set · source: the user's own tag list (F-02) · the free words as words with their selected state · type `TOK-12`, shape `TOK-15` · color `TOK-03` / `TOK-04`, selected state `TOK-18` · overflow: words never truncate
- **context-note** · control · source: user input · up to 200 characters · type `TOK-12` · color `TOK-03`, boundary `TOK-17` · overflow: scrolls in place and never pushes the commit away
- **context-line** · text · source: fixed copy (MKT-02) · one line that a tag can be added later and the record stays useful without a note · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **context-save** · control · source: fixed copy · the commit of the amendment, present only with a staged change and labelled while it is unavailable · type `TOK-12` · color `TOK-05` (the screen's only accent) · overflow: the label stays
- **context-failure-line** · text · source: the write state · "not saved · try again" naming the addition that failed · type `TOK-13` · color `TOK-07` · overflow: never truncates
- **day-label** · control · source: the day being shown · "Tuesday 13 October", "today", "yesterday", at most 24 characters; also states the day's position inside its week · type `TOK-11` · color `TOK-03` · overflow: wraps at the largest size, never truncates
- **neighbour-day** (×2) · control · source: the neighbouring days · each a labelled action naming the day it moves to, and how many entries that day holds · type `TOK-12` · color `TOK-04` · overflow: the count drops first; the day word never truncates
- **return-today** · control · source: the state of the page · present only when the day shown is not today · type `TOK-12` · color `TOK-04` · overflow: never truncates
- **days-view** · control · source: fixed copy · "All days" · type `TOK-12` · color `TOK-04` · overflow: not applicable

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| entry-block | tap | brings this entry's labelled fields (energy, tags, note) into R2 — the page's one editing pass, so a value is never editable in two places | `TOK-26` | editing attaches to the entry it changes (DD-01, DD-05) |
| entry-remove | tap | removes one entry after the system's confirmation; the day re-reads without it | system warning haptic, `TOK-07` | removal follows NFR-03 and never silently drops a day |
| pending-mark retry | tap | retries one entry's sync on its own | `TOK-29`, `TOK-26` | a failed sync never blocks reading (NFR-06) |
| context-save | tap | writes the amended energy, tags or note to the entry and clears the change | `TOK-29`, `TOK-25` | one commit, and the accent only with a staged change (DD-02) |
| day-label | tap | opens the presented layer to jump to a distant day | `TOK-26` | the labelled path always exists beside the shortcut (DD-05) |
| neighbour-day | tap | steps to the day before or the day after, keeping the same reading shape | `TOK-28`, `TOK-26` | a week is felt by moving, not by reading a list (DD-06) |
| horizontal gesture over R1 | swipe | a shortcut to the neighbouring day; never the only path, the labelled controls carry it for everyone | `TOK-28`, `TOK-26` | a gesture always has a visible alternative (DD-05) |
| return-today | tap | returns the page to today | `TOK-26` | today is one step from any day (DD-06) |
| days-view | tap | opens the days view (`WF-SCR-07`) for the longer record | `TOK-26` | the longer arc lives one step away (DD-06) |
| Back (system convention) | tap | returns to the page the day was opened from | `TOK-26` | the exit is always known (platform convention) |

## States

### WF-SCR-06.S-default · A day with entries
- R1 lists every entry the day holds — each with its mood word and shape, its energy with its label, its hour, its tags as words and its note — so several entries read as several entries and never as one averaged mark; R2 offers the day's context for amendment, quiet until a change is staged; R3 names the day and offers its neighbours, with today marked by `TOK-02` when the page shows today
- What the user does next: read the day, amend one field, or step to the neighbouring day

### WF-SCR-06.S-empty · A day that holds nothing
- Regions that change: R1 and R2
- Replacement content: R1 shows one plain line that the day holds nothing yet, with the day's label from R3 and no placeholder values, no zero and no prompt to explain anything; for today it offers the way into the check-in question, and for a past day stepping onwards stays one step away; R2 is absent because there is no entry to attach context to
- What the user does next: check in (today), step to another day, or open the days view — the page is never a dead end

### WF-SCR-06.S-offline · Entries waiting to sync
- Regions that change: R1
- Replacement content: each unsynced entry keeps its own `TOK-08` pending mark with one line and its own retry; the day reads exactly as stored on the device and nothing is blocked
- What the user does next: read or amend as normal; retry one entry on its own

### WF-SCR-06.S-error · An amendment could not be written
- Regions that change: R2
- Replacement content: R2 names the addition that failed in `TOK-07` and states that the entry itself is unaffected; the staged values stay, the commit does not claim success, and a retry writes once
- What the user does next: retry, or abandon the edit — the entry keeps what it had

## Adaptivity

- Largest Dynamic Type: R1's entry blocks grow taller without clipping their words and the notes wrap; R3's day label wraps to more lines and never truncates, and the day control stays visible while R1 scrolls; R2's fields reflow and the commit stays reachable above the raised keyboard
- Smallest supported screen: R1 keeps the first entry and its words; R2's context line drops first, then R3's days-view label; the day label, the neighbour actions and the entries stay
- Dark mode: every slot follows its `TOK` pair; the today tint stays on the day the page shows when it is today, because it carries meaning rather than an effect
- VoiceOver: reading order R3's day label → R1's entries (each entry one element reading its word, energy, hour, tags and note) → R2's amendment → R3's neighbour actions; the day label announces which day is shown and offers the neighbours as labelled actions; the entries read in the order they were recorded; the horizontal gesture is never the only path
- Reduce Motion: stepping between days becomes an in-place cross-fade with no directional slide; nothing else moves

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-06 | R1 answers the page's one question — what this day held — with every entry; no trend line, no average and no second metric, and the longer arc stays in the days view. |
| DD-05 | R1 lists the mood word, the energy with its label, the tag words and the hour as labelled values; R3 names the day in words rather than through an unlabelled control. |
| DD-01 | The page groups by `TOK-14` spacing and type; today is marked by the warm tint `TOK-02`; a hairline appears only at an input boundary and at a selected tag. |
| DD-08 | No surface is drawn because a part exists: the entries are text on the page ground and the only presented layer is the day picker (`TOK-20`). |
| DD-07 | An empty day is simply absent — no failure mark, no request to fill it in, and no count of missed days. |
| DD-02 | One accent, on the amendment's commit alone; a selected tag is marked by word, shape and state, not by the accent. |
| DD-03 | The page asks no question — its edits are labelled fields, and the one question lives on `WF-SCR-04`. |
| DD-04 | No sentence and no chart appear here; the serif stays with the weekly sentence and the daily question. |

- Anti-goals respected: no chart without a sentence — the page carries no chart at all · at most 1 question per screen — none is asked here · at most 2 type families — the neutral system family only, because the serif is not used on this page · at most 1 accent per view — `TOK-05` on the amendment's commit alone · no numeral without a label — the energy, the hours and the entry counts each stand beside their words · no gradient anywhere · mood never carried by colour alone — every entry pairs its word with its `TOK-24` shape
- Signature motifs used: the page-shaped day (the whole screen) · the today tint (the day the page shows when it is today) · a hairline only at an input boundary and a selected state
- Anti-slop scan (style vocabulary section 5): no card stack — the entries are text on the ground (DD-01); no equal-weight containers; no decorative icon; no badge; no gradient — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — 1 HIGH fixed (an entry's tap and the day's context region could both edit the same energy, tag or note with no stated relationship, so R2 is now the page's single editing pass and R1 feeds it); no BLOCKER
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-06 and to DD-06, DD-05, DD-01, DD-08
- ✅ (Splash/onboarding/first screen) not applicable — Kind is main; this screen carries no R0
- ✅ Every SCR-06.Bxx block sits in exactly one region (B01 in R1, B02 in R2, B03 in R3); no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict "on direction"
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has `S-default` and the states its edge cases require (empty day, offline sync, error on a failed amendment)
- ✅ Adaptivity complete for iPhone (Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion)
- ✅ (Widget) not applicable — this screen is on the iPhone surface
- ✅ (Watch) not applicable — this screen is on the iPhone surface
- ✅ (Extension) not applicable — this screen is on the iPhone surface
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
