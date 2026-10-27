---
spec: 04-wireframes/WF-SCR-11-journal-editor
version: 0.5
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-11-journal-editor@0.5
updated: 2026-10-23
---

# WF-SCR-11 · Wireframe Journal editor
Trace: SCR-11, DD-01, DD-02, DD-07
Status: active

## References

- Screen: SCR-11 — let the user write a longer entry, starting from a prompt or from their own first line, in one continuous page
- Surface: iphone · Kind: main · presented as a full-height sheet with the keyboard open
- Governing principles: DD-01 (one filled block, the save) · DD-02 (one idea — write; dictation and photo are alternates to the same act) · DD-07 (writing is free and never locked behind the plan) — the screen also has to live by DD-03 and DD-05, checked below
- Option chosen in step 3: A — a prompt above a ready page, not a prompt gallery to choose from first
- Screen chrome: the editor's close control is an iOS convention, named here and not drawn as a region; the keyboard's own accessory bar carries the save action

## Layout regions

### R1 · The page and its prompt
- Blocks: SCR-11.B01
- Priority: primary — the entry is the writing, and the caret is already in it when the editor opens
- Surface: L0 none — the page is the sheet ground itself (TOK-03, material.overlay TOK-43); the prompt is a line of type above it, and wrapping the page in a card would put a container inside a container (DD-05)
- Relation: reads before the page but never covers it; the page holds the focus on open, so the first word costs no tap; the date is written with the page and is never asked for; the prompt can be swapped for another one or dismissed, and the text that is already written stays; the text scrolls as one continuous passage and is never paginated
- Principle: DD-02

Inside this region, in reading order:
- the prompt, one line of type above the page, which the user's own first line may replace
- the page itself — the caret in it, the date written with it, and the text scrolling as one passage

### R2 · Dictation
- Blocks: SCR-11.B02
- Priority: secondary — the same act of writing, done by voice, not a second subject
- Surface: L0 none — one control on the ground beside the field, with no panel of its own
- Relation: belongs to R1 and acts on it: the transcript lands in the page as text, and the audio is always discarded (CR-07 · L)
- Principle: DD-02

### R3 · The photo
- Blocks: SCR-11.B03
- Priority: secondary — one picture when a picture says more than the sentence, and only one
- Surface: L0 none — the picture and its caption sit on the ground under the text; a frame around a user's own photo would be decoration
- Relation: below R1 and never over it, so the text is never covered; it is absent until a photo is added, and removing the photo leaves the text untouched
- Principle: DD-05

### R4 · Save
- Blocks: SCR-11.B04
- Priority: primary — the one commit, in the keyboard's accessory bar so it is always within reach of the thumb
- Surface: L2 primary — the deep-orange pill (TOK-62 fill, TOK-64 label, shape.pill TOK-41), the only filled block on the screen (DD-01)
- Relation: the last thing on the screen; closing with text present asks once whether to keep the draft, so no ceremony stands between writing and saving
- Principle: DD-01

## Content slots

- **prompt-line** · text · source: a prompt drawn from the user's own context and recent entries, or a neutral question when there is no history · one question, at most 14 words, "What made today feel Steady?" · type TOK-28 · color TOK-04 · overflow: wraps to two lines above the page, never over the text
- **prompt-quote** · text · source: the user's own words when the prompt quotes them · one line, at most 16 words · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **page-text** · text · source: the user's entry · one continuous text, 0–2000 characters, typically 120–600 · type TOK-29 · color TOK-04 · overflow: the page scrolls; the text is never truncated and never paginated
- **page-field** · input · source: the writing surface itself · one field, its boundary in TOK-11 and its corner in shape.control TOK-39, its padding in space.m (TOK-35), its related lines spaced by space.s (TOK-34) · overflow: the field takes the whole page and scrolls with the text
- **page-date** · text · source: the date the entry belongs to, written with the page · one line, "Tuesday 20 October" · type TOK-31 · color TOK-05 · overflow: never truncates
- **dictation-control** · control · source: on-device dictation · one control that starts and stops the dictation · type TOK-30 · color TOK-04 · overflow: not applicable
- **transcript** · text · source: the transcript, which replaces the speech as text · the spoken words as text, inside the same page · type TOK-29 · color TOK-04 · overflow: scrolls with the written text
- **photo** · photo · source: the user's own picture, chosen in the system picker · one per entry, in the proportions the user shot it · overflow: the picture scales down to fit the width and keeps its own proportions; it never covers the text and never carries a number
- **photo-caption** · text · source: the user's short caption for the picture · one line, at most 12 words · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **save-label** · control label · source: the verb of the commit · "Save" · type TOK-28 · color TOK-64 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| prompt-line | tap | focuses the page with the caret ready, without changing the text | none | the first word costs no tap, because the page is ready (DD-02) |
| prompt-line | swipe or tap on its own control | replaces the prompt with another one drawn from the user's own context | haptic.select TOK-51 | the prompt is a help the user can change, never a requirement (DD-02) |
| prompt-line | dismiss | removes the prompt; the text already written stays | none | a user who does not want a prompt is not stuck with one (DD-02) |
| page-text | type | writes into the page | none | one continuous page, no formatting toolbar and no formatting choices (DD-05) |
| dictation-control | tap | starts or stops the dictation; the transcript lands in the page as text | haptic.select TOK-51 | speaking is the same act as typing, on the user's own device (F-23) |
| photo | tap | opens the system photo picker | none | the picture is the user's own; the app draws no imagery of its own here (F-10) |
| photo | remove | removes the picture and its caption; the text stays | none | one picture is optional, and removing it never costs the entry (DD-07) |
| save-label | tap | saves the entry to the shared store and closes the editor | haptic.success TOK-52 | one commit, no ceremony, and the entry becomes part of the day's record on SCR-17 (DD-01) |
| close control (convention) | tap | asks once whether to keep the draft when text is present; discarding is the one destructive answer here | haptic.warning TOK-53 | leaving halfway costs one question, never the writing (DD-07) |

## States

### WF-SCR-11.S-default · An entry in progress
- R1 holds the focus on open, with the caret already placed in the page
- The prompt of R1 is drawn from the user's own context, and the date is written with the page
- R3 is absent until a photo is added
- R4 is available from the first word, because an entry of any length is worth saving

### WF-SCR-11.S-empty · Nothing written yet
- The page is empty with a neutral prompt, and nothing is quoted, because there is no history to quote
- Saving needs at least one character; the save action says so rather than accepting an empty entry
- The user does one thing: writes or dictates

### WF-SCR-11.S-loading · Opening the saved draft
Deprecated on 2026-10-23 (CR-13): the build has no loading column — a draft is read from the device instantly, so the editor opens straight into S-default or S-empty.

### WF-SCR-11.S-error · The entry could not be saved
- The text stays on the page and the screen states in the failure colour (TOK-12) that the entry was not saved, with "Couldn’t save the note" and "Kept as a draft on this iPhone"
- A dictation failure shows the banner "Couldn’t transcribe that" · "Your words are safe — keep typing or try again." with a "Retry" action, and leaves typing available
- The user does one thing: tries again, or keeps the draft and closes
- No loading state exists: the draft is read from the device instantly, so the editor opens on the page rather than on a spinner

### WF-SCR-11.S-permission · Photos are not allowed
- Shown only when the system photo picker is unavailable or restricted: the picker itself asks for no permission (FR-059, CR-15)
- R3 states that photo access is off and how to allow it, and offers the user's own route to the system setting
- The page, the dictation and the save stay fully available, so the entry is never blocked by a picture
- Declining costs the picture and nothing else (DD-07)

## Adaptivity

- Largest Dynamic Type: R1's prompt wraps above the page and the caret stays visible; the photo caption wraps under the picture; R4 stays in the keyboard's accessory bar
- Smallest supported screen: the page and R4 are kept first; the photo is the first thing to give way, moving under the text and keeping its caption
- Dark mode: the page is the sheet ground (TOK-03) and not a white card, so the writing sits in the ground colour in both appearances; the save pill uses the dark action fill with the dark action label
- VoiceOver: reading order R1 → R2 → R3 → R4; the page is one field and holds the focus on open, and it announces the date written with it; the photo is announced with its caption
- Reduce Motion: nothing of ours moves — the dictation state changes instantly and the picture appears without an animation

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | R4 is the only filled block; nothing else on the page is accent-filled and no type is set in orange |
| DD-02 | One idea — write; the prompt, the dictation and the photo are alternates to the same act, and none of them is a step the user must pass |
| DD-03 | The page is type and the prompt, the date and the caption are words; no number, bar or chart appears on this screen |
| DD-05 | The page is one group on the sheet ground; there is no card inside the sheet and no card around the picture |
| DD-07 | Writing is free, the audio is always discarded, a declined photo costs only the photo, and the draft is kept when the user leaves |

- Anti-goals respected: one accent family; one filled block (R4); no gradient and no glow; no nested card; no chart; no orange text below large size; two type families; no decorative icon.
- Signature motifs used: the deep-orange pill as the one verb button (R4); the prompt quoted from the user's own words above the answer (R1).
- Vocabulary: PRD §8 words only — the prompt may quote a mood word the user recorded (Heavy · Unsettled · Steady · Light); no new scale is introduced on this screen.
- Anti-slop scan (style vocabulary section 5): none found — the screen is a page and one pill; no decorative paper texture, no formatting toolbar, no decorative icons, no badges and no second shadow layer.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER and no HIGH finding; the caret-first page, the keyboard-bar commit and the honest draft question keep the writing path short.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-11 and DD-01, DD-02, DD-07
- ✅ Every SCR-11.Bxx block sits in exactly one region — B01 in R1, where the prompt and the page it belongs to are one block, B02 in R2, B03 in R3, B04 in R4; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, error, permission); no loading state, because the draft is read instantly
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No image slot — the screen has no Image need, and the one picture is the user's own
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Journal editor (Retro Dark) | WF-SCR-11.S-default | baseline: R1 prompt and page, R4 save |
| 2 | Journal editor · Empty (Retro Dark) | WF-SCR-11.S-empty | R1 drops the prompt source line; the page shows a placeholder |
| 3 | Journal editor · With photo · keyboard down (Retro Dark) | — (not drawn) | R3 photo sits inside R1 above the counter, not as its own region |
| 4 | Journal · Photo access off (Retro Dark) | WF-SCR-11.S-permission | R3 swaps to a permission line with Allow; the photo stays |
| 5 | Journal · Save failed (draft kept) (Retro Dark) | WF-SCR-11.S-error | R4 swaps to an error line with Retry, the draft note under it |
| 6 | Journal editor · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | prompt, page and counter stack; R4 below the fold |
| 7 | Journal editor (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-11, SCR-11.B01…B04 |
| 0.2 | 2026-10-20 | SCR-11.B01 merged into one region (R1, the page and its prompt); the regions after it are renumbered and every cross-reference updated | WF-SCR-11, SCR-11.B01 |
| 0.3 | 2026-10-23 | CR-07 · L: the "Keep audio" control is removed; audio is always discarded | WF-SCR-11 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-11, WF-SCR-11.S-default, WF-SCR-11.S-empty, WF-SCR-11.S-permission, WF-SCR-11.S-error |
| 0.4 | 2026-10-23 | CR-13 review pass 2: draft-restore loading state removed (no such column; else a restored draft) and FBK-08 dictation banner quoted | WF-SCR-11, WF-SCR-11.S-error |
| 0.5 | 2026-10-23 | CR-15: the permission state is the fallback for an unavailable or restricted picker | WF-SCR-11.S-permission |
