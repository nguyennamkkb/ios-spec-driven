---
spec: 04-wireframes/WF-SCR-09
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-09-export-summary@0.1
updated: 2026-10-18
---

# WF-SCR-09 · Wireframe Export summary
Trace: SCR-09, DD-04
Status: active

## References

- Screen: SCR-09 — produce a summary to hand to a therapist
- Surface: iphone
- Governing principles: DD-04 (the summary is the same sentence set the user already reads), DD-05 (the period, the format and the limits are words), DD-06 (one reading per view: the period, then its sentences), DD-07 (days with and without an entry stated as a record)
- Option chosen in step 3: one reading, the period chosen once (option A) — the single inclusion decision kept is the notes, which is a consent question under NFR-03

## Layout regions

### R1 · The summary for the chosen period

- Blocks: SCR-09.B01
- Priority: primary — the reading the therapist will receive must win before any format or action is offered
- Surface: L0 none — the sentences, the counts and the notes sit on the page ground grouped by spacing; the period is the screen's one input and the only thing that takes the input hairline `TOK-17` (DD-01, DD-08)
- Relation: visible without scrolling at the default size; the notes consent sits with the notes it governs, inside R1, so the decision is taken where its effect is read
- Principle: DD-04

### R2 · Produce the document

- Blocks: SCR-09.B02
- Priority: secondary — the one commit of the screen, reached after the reading, never before it
- Surface: L0 none — one accented control `TOK-05` with plain lines beside it; no container and no second floating layer
- Relation: the produce control holds its place at the foot of the screen while R1 scrolls, with `document-length` and `leaves-the-phone-line` sitting directly above it, so the commit is reachable at the moment the reading ends however many notes the period holds (the content above scrolls, R2 holds its place)
- Principle: DD-05

### R3 · The plain CSV

- Blocks: SCR-09.B03
- Priority: tertiary — the raw rows for whoever wants them, kept beside the document rather than competing with it
- Surface: L0 none — a line of words and one plain control at full target size; the row count is stated before the control that shares it (DD-05)
- Relation: read after the document is offered; it never becomes the primary action and never carries the accent
- Principle: DD-06

### R4 · What this document is not

- Blocks: SCR-09.B04
- Priority: tertiary — read once, standing at the end of the reading so it can be quoted when the document is handed over
- Surface: L0 none — flat words at `TOK-12` and `TOK-13`; no tonal block and no badge, because a limit stated as chrome reads as a warning
- Relation: always the last region, never scrolled away before the produce control has been read
- Principle: DD-05

## Content slots

- **period-range** · control · source: the period choice, with the previous export's range remembered · "21 Sep – 18 Oct", with "since your last session" offered in words · type `TOK-12` · color `TOK-03` · input boundary `TOK-17` · overflow: the range never truncates; the offered shortcut drops first
- **summary-sentence** · text · source: the same reading as `SCR-08` for the chosen period · three to four sentences, each at most 14 words ("4 of the 7 low days had work after 20:00") · type `TOK-10` in its sentence role · color `TOK-03` · overflow: at most three lines each, never truncated
- **sentence-count** · text · source: the entries behind each sentence · "4 of 7" · type `TOK-13` · color `TOK-04` · overflow: never truncates; read as part of its sentence's element
- **driver-line** · text · source: the period's drivers · "sleep over 7h · 6 of 7 better days" — tag name up to 22 characters · type `TOK-12` for the tag name, `TOK-13` for the count · color `TOK-03` / `TOK-04` · overflow: the count drops to a second line before the tag name truncates
- **note-quote** · text · source: the user's own notes, up to six · a 40-word note is shown whole and never cut mid-sentence · type `TOK-12` · color `TOK-03` · overflow: beyond the six, a line states how many more the period holds rather than shortening one that is shown
- **days-covered** · text · source: the record · "21 of 28 days have an entry" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **notes-consent** · control · source: the consent decision under NFR-03 · "include my notes" with its consequence in words ("notes leave the phone only in the document you share") · type `TOK-12` · color `TOK-03`, selection `TOK-18` · overflow: the consequence line never drops
- **document-name** · text · source: the period · "MoodTracker summary · 21 Sep – 18 Oct" · type `TOK-12` · color `TOK-03` · overflow: wraps to two lines, never truncated
- **document-length** · text · source: the produced document · "two pages" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **leaves-the-phone-line** · text · source: what the document carries · "notes included, tags in words, no raw timestamps beyond each entry" — at most 90 characters · type `TOK-13` · color `TOK-04` · overflow: two lines maximum
- **produce** · control · source: the summary already read in R1 · "Produce the summary" · type `TOK-12` · colour `TOK-05` (the only accent on the screen) · shape `TOK-15` for the control's corner family · overflow: not applicable
- **preview** · control · source: the produced document · "Preview the document" and the system share surface (including print and saving to Files) · type `TOK-12` · color `TOK-04` with a full-size target · overflow: not applicable
- **csv-action** · control · source: the raw rows · "Share the plain CSV" · type `TOK-12` · color `TOK-04` with a full-size target · overflow: not applicable
- **csv-rows** · text · source: the chosen period · "270 rows · one row per entry", "1,140 rows" for the full history · type `TOK-13` · color `TOK-04` · overflow: never truncates; it stands before the control that shares it
- **csv-columns** · text · source: the first line of the file · "date and time · mood · energy · tags · note · source" · type `TOK-13` · color `TOK-04` · overflow: wraps to two lines, never truncated
- **not-claims** · text · source: fixed copy · "a record of what you logged, with the counts — not a diagnosis, not a clinical scale, not a prediction" — at most 110 characters · type `TOK-12` · color `TOK-03` · overflow: three lines maximum, never truncated
- **not-privacy** · text · source: fixed copy under NFR-02 · "the file is produced on this phone and leaves it only when you share it" · type `TOK-13` · color `TOK-04` · overflow: two lines maximum
- **free-tier-line** · text · source: the plan state (`SCR-10.B01`) · when the export is not owned: "the export is premium — the reading above stays yours" with the way to `SCR-10` · type `TOK-13` · color `TOK-04` · overflow: two lines; it replaces the produce control in place rather than disabling it without a reason

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| period-range | tap | chooses among the last 30 days, the last 90 days, a named range and "since your last session"; R1 re-reads for that period before anything is produced | `TOK-28` haptic.select | the period is the first decision and the only control (DD-06) |
| summary-sentence | tap | opens the entries behind that sentence, the same disclosure as `SCR-08`; the sentence carries the affordance as a spoken hint | `TOK-25` motion.feedback, `TOK-26` motion.transition | the claim can be checked before it is handed over (DD-04) |
| notes-consent | tap | includes or leaves out every note — one consent decision, never a per-note choice — and the document name and `leaves-the-phone-line` restate the effect; a note the user wants out of the record is edited on its day page (`WF-SCR-06`) | `TOK-28` | consent is taken where its effect is read and the summary is never assembled (DD-05, option A of step 3) |
| produce | tap | produces the document from the words already read, then offers preview and share | `TOK-29` haptic.success | the document adds no new claim at export time (DD-04) |
| preview | tap | opens the document as it will read, and the system share surface for print and Files | `TOK-26` | the outcome is read before it leaves the phone (DD-05) |
| csv-action | tap | shares the raw rows, after `csv-rows` has stated the count and `csv-columns` what the first line names | none | the raw rows are an alternative, never the default (DD-06) |
| free-tier-line | tap | opens `SCR-10` with the standing and the prices in words | `TOK-26` | a boundary is stated, never shown as a locked control (DD-05, DD-07) |

## States

### WF-SCR-09.S-default · A period chosen and its reading on screen

- R1 holds the period, the sentences with their counts, the drivers, the notes with their consent, and the days-with-an-entry line
- R2 holds the document's name, its length, what leaves the phone and the one accented produce control; when the export is not owned, the produce control is replaced in place by `free-tier-line`
- R3 states the row count and the column names before the CSV control; R4 reads the limits

### WF-SCR-09.S-empty · No entries in the chosen period

- Regions that change: R1 and R2
- Replacement content: R1's period line states the outcome in words ("no entries between 12 Sep and 18 Oct") and offers the last 90 days; no sentence, no driver and no note is drawn, and no empty document is produced; R2 states that nothing will be produced for a period with no entries
- What the user does next: choose another period, or open the check-in question (`WF-SCR-04`); the CSV of any earlier period is untouched

### WF-SCR-09.S-error · The document could not be produced

- Regions that change: R1 stays intact; R2 carries the failure
- Replacement content: one line in words with the reason ("the summary could not be produced — there is no room on this phone"), a retry, and the statement that nothing was charged or removed; R3's CSV stays offered because it is produced by a separate path
- What the user does next: retry, or share the CSV instead; the reading in R1 is never lost with the failure

### WF-SCR-09.S-offline · The document is ready and the hand-off is waiting

- Regions that change: R2
- Replacement content: the document is produced on the phone and R2 states where it is waiting ("the summary is ready on this phone and will upload when the network is back"), while saving to the device and printing remain available
- What the user does next: share to a local destination, or wait; the production itself never needed the network (NFR-02)

## Adaptivity

- Largest Dynamic Type: each sentence wraps to at most three lines inside R1 and never truncates; the document name and `leaves-the-phone-line` stack above the pinned produce control, whose label wraps rather than shortening; the note quotes and the CSV column line grow line by line without a horizontal scroll anywhere; the produce control keeps its place at the foot while R1 scrolls
- Smallest supported screen: the driver lines drop first, then the second line of `leaves-the-phone-line`, then `csv-columns`; the period, the sentences with their counts, the days-covered line, the keep-out-free produce control and the limits stay
- Dark mode: every slot follows its `TOK` pair; nothing on the screen draws its own ground, and the hairline at the period keeps its contrast against the page; the document preview follows the same appearance as the screen
- VoiceOver: reading order R1 → R2 → R3 → R4; the period reads as a control with its current range and the offered shortcut; each sentence reads as one element with its count, its expansion offered as a hint; the notes consent reads its consequence before its state; the produce control reads its label and what it will include, and stays reachable at the end of the reading order regardless of scroll; the limits read as statements, not as errors
- Reduce Motion: expanding a sentence into its entries becomes an opacity change instead of `TOK-25`; the arrival of a produced document fades in place rather than sliding

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-04 | R1 is the sentence set with its counts and R2 carries the same words into the document, so no chart is needed for the finding to exist; opening a sentence shows entries, never a shape |
| DD-05 | The period, the notes consent, the document name, the row count and what leaves the phone are all words; R4 states the limits in words and no value is carried by a badge or an icon |
| DD-06 | One reading per view — the period, then its sentences; the entries behind a sentence appear only when opened, and the CSV is a separate reading of the same record rather than a second summary |
| DD-07 | `days-covered` and R4 report days with and without an entry as a record; nothing counts a missed day and no lapsed subscription removes a produced file |
| DD-01 | `TOK-14` separates the period, the sentences, the notes, the document and the limits; no container is drawn anywhere on the screen, and the notes consent is grouped with the notes by spacing rather than by a card |
| DD-08 | The only border on the screen is `TOK-17` at the period input, which is an input boundary; nothing else is bordered and only one floating layer (a share surface) is ever present |

- Anti-goals respected: no chart without a sentence — the screen carries no chart at all · at most 1 question per screen — the only decision is the period, which is a choice of range rather than a question about the user, and the notes consent is a consent decision with its consequence in words · at most 2 type families — `TOK-10` carries the summary sentences and everything else stays in neutral system type · at most 1 accent colour per view — the produce control is the only accent, and the CSV and the share path stay plain · no numeral without a label — every count sits inside a sentence or beside its label ("21 of 28 days", "270 rows", "two pages") · no gradient anywhere — flat type on the page ground, and the document carries the same · mood never carried by colour alone — every mood in the summary is a word, and a mark appears only beside its word
- Signature motifs used: the serif sentence (the summary and the document are both `TOK-10`) · the hairline only at the period boundary, because the period is the one input here · the today tint is not used — nothing on this screen is today, and tinting a period would claim it is
- Anti-slop scan (style vocabulary section 5): no card stack, no equal-weight blocks, no badge, no gradient, no decorative icon — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — 2 HIGH fixed: a long press on a note offered a per-note exclusion, which is a gesture-only path and the document builder the chosen option A rejects, so the notes are now one consent decision and a note is edited on its day page; with six full-length notes the commit could sit several screens below the sentences, so R2's produce control now holds its place at the foot while R1 scrolls, with `document-length` and `leaves-the-phone-line` directly above it. Also fixed: the sentence's expansion is offered as a spoken hint
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-09 and to DD-04, DD-05, DD-06, DD-07, DD-01
- ✅ Meets section 6 of onboarding-wireframes.md: not applicable — this is a main iPhone screen, and R0 belongs to `WF-SCR-01` alone
- ✅ Every SCR-09.Bxx block sits in exactly one region (B01 in R1, B02 in R2, B03 in R3, B04 in R4); no element outside a block
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states its edge cases require (no entries in the period, a failed production with the CSV still offered, a produced document waiting to upload)
- ✅ Adaptivity complete for iPhone (Dynamic Type, smallest screen, dark mode, VoiceOver, Reduce Motion)
- ✅ Slots are sized to real data (a 40-word note shown whole, four 14-word sentences, a 90-day row count, a document name carrying its period)
- ✅ No ASCII, no coordinates, no pixel or point sizes, no colour codes, no "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
