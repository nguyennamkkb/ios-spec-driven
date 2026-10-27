---
spec: 04-wireframes/WF-SCR-27-share-to-journal
version: 0.4
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-27-share-to-journal@0.5
updated: 2026-10-23
---

# WF-SCR-27 · Wireframe Share to journal
Trace: SCR-27, DD-02, DD-03, DD-05, DD-06, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-27` wins (Figma is the source of truth).

## References

- Screen: SCR-27 — let the user send a text or an image from another app into today's entry, without leaving the host app for long
- Surface: extension:share (from the screen file)
- Host chrome (drawn by the host, never redrawn here): the share sheet's header with the host app's icon and name, the host's Cancel and Close actions, and the row of destination icons above the extension's own area
- Governing principles: DD-02 (one job: park this content in today's entry) · DD-03 (the preview states what was received and what will be saved) · DD-05 (the preview, the note line and the save are three groups, none nested) · DD-06 (the content joins the day's own record and colour) · DD-07 (nothing leaves the device)
- Target overrides in §7 of the direction: DD-01 is overridden — the host share sheet owns the accent and our surface adds none
- Option chosen in step 3: A — save into today's entry and close the sheet, instead of opening the app to place the content

## Layout regions

### R1 · The preview
- Blocks: SCR-27.B01
- Priority: primary — the first glance is the consent surface: the user is sharing something private from another app and must recognise what was received before anything is written
- Surface: L0 none — the preview is the user's own content on the host's ground; we add no container of our own (DD-05)
- Relation: R1 sits above R2 and R3, and the destination line inside it names where the content will go, so the user reads what will happen before the control that does it
- Principle: DD-03

### R2 · The note line
- Blocks: SCR-27.B02
- Priority: secondary — it is the one editable field, and the shared text is already in it, so nothing is typed by default
- Surface: L1 tonal — the field carries the hairline input boundary (TOK-11) so the editable area is obvious; it is not a card and nothing is nested inside it (DD-05)
- Relation: R2 repeats the shared text from R1 in an editable form; it never grows into R1's space and R1 never duplicates what the user typed
- Principle: DD-05

### R3 · The save
- Blocks: SCR-27.B03
- Priority: primary — it is the one verb that ends the job, and it is the action the user reaches for after reading R1
- Surface: L0 none — the host owns the accent and the action's styling on this surface; we add no fill of our own (DD-01 is overridden here)
- Relation: R3 sits under R2 and dismisses the sheet the moment the write succeeds; the second choice, saving to yesterday, sits beside it and is never the default
- Principle: DD-02

### R4 · The privacy line
- Blocks: SCR-27.B04
- Priority: tertiary — it is one line of reassurance and it must not compete with the save
- Surface: L0 none — a line on the host's ground, below the action
- Relation: R4 comes last; it states what happens to the content and never competes with R3
- Principle: DD-07

## Content slots

- **shared-text** · text · source: the payload the host passed · 0 to 2000 characters, usually under 200 · type TOK-61 · color TOK-04 · overflow: the preview scrolls inside its own area and never pushes the save out of reach
- **shared-thumbnail** · photo thumbnail · source: the picture the host passed · one picture, scaled to fit the preview's area · overflow: scaled down, never cropped; a very large picture is stored as a scaled version and the size is stated
- **destination-line** · text · source: where the content will go · one line, "Saves to today's entry · Thu 22 Oct" · type TOK-31 · color TOK-05 · overflow: never truncated
- **note-field** · editable field · source: the shared text, prefilled and editable · the same text as the preview, plus whatever the user adds · type TOK-61 · color TOK-04 · overflow: the field grows within the host's height and then scrolls
- **save-label** · control label · source: the one verb · one phrase, "Save to today's entry" · type TOK-30 · overflow: never truncated
- **yesterday-label** · control label · source: the second choice, when the user asks for it · one phrase, "Save to yesterday instead" · type TOK-30 · overflow: never truncated
- **error-copy** · text · source: a failure of the read, in the error state · one headline "COULDN'T READ IT" with "This item couldn't be read. Copy it, then paste it into today's note." · type TOK-31 · color TOK-12 · overflow: the body wraps to as many lines as the host's height allows; the headline is never truncated
- **privacy-line** · text · source: what happens to the content · one line, "Saved on this device. Nothing is uploaded." · type TOK-31 · color TOK-05 · overflow: never truncated
- **refusal-note** · text · source: a payload the extension cannot take, in a spec-only state the board does not draw · one line naming the content type that was refused and why · type TOK-31 · color TOK-12 · overflow: never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| save-label (R3) | tap | writes the content into today's entry in the shared store and dismisses the sheet; the app picks the entry up on its next activation and opens SCR-17 | haptic.success TOK-52 | the extension's job is to park the content and get the user back to where they were (DD-02) |
| yesterday-label (R3) | tap | the same write, dated to the previous day, then the sheet dismisses | haptic.success TOK-52 | the day can be corrected without leaving the host app |
| note-field (R2) | edit | changes the text that will be saved; nothing is typed by default | none | the shared text stays the user's own and is editable before it is stored (DD-03) |
| host close | tap | dismisses without writing; nothing is saved | none | the user may refuse without a penalty (DD-07) |

- Hand-off to the app: the extension never opens the app to place the content. The saved entry is shown in the app the next time it opens, on SCR-17, where the day's own colour is already waiting for it (DD-06).

## States

### WF-SCR-27.S-default · The content is in hand
- R1 shows exactly what was received and where it will go; R2 holds the same text in an editable field; R3 offers the save and, beside it, the choice of yesterday
- R4 states that nothing is uploaded
- Nothing is read from the host beyond the payload that was passed, and no scale is used anywhere in the sheet

### WF-SCR-27.S-loading · The text is being read
- R1 keeps the kind label ("SHARED TEXT", "SHARED LINK" or "SHARED PHOTO"; never the source app, which an extension cannot know — CR-15) and states "Reading what you shared…" in place of the text; the note field holds only "…" and the destination line still reads "Saves to today's entry · Thu 22 Oct"
- Both actions stay present — "Save to today's entry" beside "Save to yesterday instead" — so the sheet's shape does not change while the text is read, and nothing can be half-written
- The host's own progress is not replaced by anything of ours

### WF-SCR-27.S-error · The text could not be read
- The sheet replaces the kind label with "COULDN'T READ IT" and states "This item couldn't be read. Copy it, then paste it into today's note.", so nothing is silently dropped
- The offered action copies the content instead; the sheet never claims the content was saved
- An unsupported content type is a spec-only state, named and refused with a reason in the refusal note, and is not a drawn column

### WF-SCR-27.S-success · The content is parked
- The write completes, the sheet dismisses in one action, and the app shows the saved entry the next time it opens
- Several shares in one day append to today's entry; earlier entries are never rewritten

- There is no empty state: the host always passes content, and with nothing passed the host does not open the extension at all

## Adaptivity

- Host size limits: the share sheet is shorter than a full screen and the extension may get less height than it asks for; the preview scrolls inside its own area, the note field gives up its space first, and the save stays reachable
- Dark mode: our lines follow the host's label colours and nothing of ours carries a fill, so the sheet stays the host's own surface in both appearances
- Dynamic Type: the note field inherits the host's type; the preview wraps to more lines instead of truncating, and the save label stays whole
- VoiceOver: reading order R1 → R2 → R3 → R4; the preview is announced as the shared content, the destination line states where it goes, the picture carries a description of what was shared, and the save reads its full label

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | Overridden on this target — the host share sheet owns the accent and our surface adds none; R3 therefore carries no fill of our own |
| DD-02 | One job: park the content in today's entry, then dismiss; the app is opened only later, to show the entry |
| DD-03 | R1 states what was received and what will be saved before anything is written, and R2 shows the exact text that will be stored |
| DD-05 | Three groups — the preview, the note line and the save — with nothing nested inside another and no card added |
| DD-06 | The content joins the day's own record and colour in the app; the sheet invents no level and shows no scale |
| DD-07 | The privacy line says nothing leaves the device, and the content stays editable in the app after it is saved |

- Anti-goals respected: the host owns the accent, so our surface adds no fill — no second filled block · no gradient and no glow · no nested cards and no card holding a single label · the host's chrome is not redrawn · no chart · no orange text below large size · no artwork of our own, since the picture in the preview is the user's own content.
- Signature motifs used: none of the data motifs — the content is the subject, and the day's colour arrives in the app rather than in the sheet.
- Vocabulary: PRD §8 words only — no scale is used in this extension.
- Anti-slop scan (style vocabulary section 5): none found — no card soup, no decorative icon, no gradient, no centred-everything, no token explosion; the extension adds a preview, one field, one verb and one line of reassurance.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the host chrome is left alone, what will be saved is always visible, and the sheet closes in one action.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-27 and to DD-02, DD-03, DD-05, DD-06, DD-07, with DD-01 recorded as overridden on this target
- ✅ Every SCR-27.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3, B04 in R4; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ The host chrome is named as context in References and is not redrawn as one of our regions
- ✅ The extension's own regions are minimal: the preview, one field, the action and one line of reassurance, with nothing nested
- ✅ The hand-off is described: what the extension returns to the host, what the app shows later, and what happens on cancel
- ✅ Adaptivity covers the host's size limits, dark mode, the largest Dynamic Type and VoiceOver
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Share to journal · board (Retro Dark) | — (board of sub-states) | one board; reading and saved previews, the wireframe keeps R1 to R4 |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-27, SCR-27.B01…B04 |
| 0.2 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-27 supersede conflicting slots | WF-SCR-27 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-27 |
| 0.3 | 2026-10-23 | CR-13 review pass 2: the destination keeps "· Thu 22 Oct", the second action reads "Save to yesterday instead", the loading state is the text share with both actions, and the error is a read failure | WF-SCR-27, SCR-27.B01, SCR-27.B03 |
| 0.4 | 2026-10-23 | CR-15: kind label instead of the source app; generic read error | WF-SCR-27 |
