---
spec: 03-screens/SCR-27-share-to-journal
version: 0.7
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-27 · Share to journal

Trace: F-14
Kind: main
Surface: extension:share
Status: active

## Goal

Let the user send a text or an image from another app into today's entry, without leaving the host app for long.
Success metric: a share completes in ≤ 2 taps after opening the sheet; the saved content is visible in the app; the share sheet closes in one action.
First Glance: the content preview and what will happen to it, because the user is sharing something private from another app.
Value contract: what is saved is shown before it is saved, and the share sheet closes immediately after.

## Usage context

- Persona: PER-01 (screenshots a message and wants it in the journal) and PER-02 (shares a photo of a whiteboard)
- Moment and mood: mid-task in another app, wants to park the content and get back
- Comes from: the share sheet of another app
- Surface context: inside the host's share sheet; the app's UI is not available, memory and time are limited, and the extension can only read what the host passes

## Functional blocks

### SCR-27.B01 · The preview
Trace: F-14
Status: active

- Function: show exactly what was received and what will be kept.
- Data: the shared text, or a thumbnail of the shared image; one line naming where it will go ("Saves to today's entry").
- Actions: none; the preview is the consent surface.

### SCR-27.B02 · The note line
Trace: F-14
Status: active

- Function: let the user add a sentence of their own to what they shared.
- Data: one short field, prefilled with the shared text so it can be edited, and the date it will carry.
- Actions: edit the text; nothing is typed by default.

### SCR-27.B03 · The save
Trace: F-14
Status: active

- Function: write the content into today's entry in the shared store and close the sheet.
- Data: one primary action "Save to today's entry"; a second action "Save to yesterday instead" when the user asks.
- Actions: write to the shared App Group store, then dismiss the sheet; the app picks the entry up on next activation and opens `SCR-17`.

### SCR-27.B04 · The privacy line
Trace: F-14
Status: active

- Function: state that nothing is uploaded and that the shared content stays on the device.
- Data: one line: "Saved on this device. Nothing is uploaded."
- Actions: none.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b9_18 (G3) | The share sheet with a content preview at the top, one row of destinations and the options below | The preview shows exactly what will be sent; the sheet dismisses in one tap | A confirm step that repeats the preview | Yes — DD-03 and DD-02 |
| b9_19 (G3) | Who receives the content, what they may do, and a way out, stated in rows | The permission is stated in words next to the content | A permission implied by an icon | Yes — DD-07 |

### Block SCR-27.B03

| Criterion | Option A: save into today's entry and close the sheet | Option B: open the app and let the user place the content |
|---|---|---|
| Steps to park the content | 1 tap on the save action | Open the app, then choose the day, then save |
| Fit with DD-01 | One accent on the save action; the preview stays quiet | The app's own hierarchy applies, but the flow leaves the host app |
| Informed by | b9 G3 (18) | none — no reference shows an extension that opens its app to place content |
| Risk / build cost | One store write into the shared container, one dismissal | A launch, a navigation and a picker |
| Accessibility | The host reads the preview and the result | Same, but with a longer path and a screen change |

**Choice:** A — because the extension's job is to park the content; the host app is where the user was working, and leaving it costs the user's context. The app still shows the saved entry afterwards through `SCR-17`, so nothing is hidden.

## Delight moments

- The shared text lands in today's entry with the day's own colour already waiting for it, so the content joins the record instead of starting a new list (DD-06).

## Image need

- none — the preview is the user's own content, and any artwork would be the shared image itself.

## Edge cases

- First launch: the extension can be used before the app has been opened; the first entry it creates is today's.
- No data: with no entry for today, the share creates the day's first entry.
- A lot of data: several shares in one day append to today's entry; the extension never rewrites earlier entries.
- Error / lost permission: the host does not hand over the text → the sheet reads "COULDN'T READ IT" with "This item couldn't be read. Copy it, then paste it into today's note.", offers a copy action, and never claims the content was saved; nothing is silently dropped.
- Host limits: a very large image is stored as a scaled version and the size is stated; unsupported content types are named and refused with a reason.
- Privacy: the extension reads only what the host passed; nothing is uploaded (NFR-03, NFR-07).

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent on the save action; the preview and the note line stay quiet |
| DD-02 | One job: park this content in today's entry |
| DD-03 | The preview states what was received and what will be saved |
| DD-05 | The preview, the note line and the save are three groups, none nested |
| DD-06 | The content joins the day's own record and colour; nothing new is invented |
| DD-07 | The privacy line says nothing leaves the device; the saved content stays editable in the app |

- Anti-goals respected: one accent family; one filled block; no gradient or glow; no nested cards; no chart; no orange text at body size.
- Signature motifs used: none of the data motifs — the content is the subject; the day's colour arrives in the app, not in the sheet.
- Vocabulary: PRD §8 words only — no scale is used in the extension.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); no scale is used
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-05, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` extension:share, a declared target, matching `_inventory.md`
- ✅ The served F (F-14) has `Target: iphone, extension:share`; the host, the hand-off to `SCR-17` and the shared-store write are named
- ✅ Every block traces to F-14
- ✅ Blocks ordered by value: the preview, the note, the save, the privacy line
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-06
- ✅ Edge cases cover first launch, empty, error, host limits, privacy
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- The extension writes to the App Group store and never opens the app; `SCR-17` shows the note the next time the app opens.

## States drawn or dropped (CR-09, 2026-10-23)

- Drawn: the default share sheet over Notes ("FROM NOTES", to read "SHARED TEXT" by CR-15 · the quoted text · "Saves to today's entry · Thu 22 Oct" · "Note" prefilled · "Saved on this device. Nothing is uploaded." · "Save to today's entry" · "Save to yesterday instead"), Loading ("Reading what you shared…" with the note field empty and both save actions still present) and Error ("COULDN'T READ IT" · "Notes didn't hand over the text. Copy it, then paste it into today's note.").
- Spec-only, not drawn: an unsupported type (a PDF, named and refused with its reason) and a photo share (one picture, scaled on device, with its size stated). Both are covered by the edge cases below and by `SCR-27.B01`; the board draws neither column.
- Nothing is dropped from the drawn states: every one of them is described here or in `SCR-27.B01`…`B04`.

## Copy as built (CR-13, 2026-10-23)

- Kind label (CR-15): "SHARED TEXT", "SHARED LINK" or "SHARED PHOTO" over the quoted content. An extension cannot know which app shared it, so the drawn "FROM NOTES" is replaced and the frame needs the text updated.
- Destination: "Saves to today's entry · Thu 22 Oct".
- Note field label: "Note", prefilled with the shared text.
- Privacy line: "Saved on this device. Nothing is uploaded."
- Actions: "Save to today's entry" · "Save to yesterday instead"; the host supplies "Cancel".
- Loading: "Reading what you shared…" with the note field empty.
- Error: "COULDN'T READ IT" · "This item couldn't be read. Copy it, then paste it into today's note.", with the copy action (CR-15: replaces the drawn "Notes didn't hand over the text…").
- Spec-only states, drawn nowhere: an unsupported type (a PDF) is named and refused, and a photo is stored scaled with its size stated. Neither has a line in the dump, so neither is quoted here.

## States drawn (columns, left→right)

CR-13 (2026-10-23): the board draws every state of the extension side by side; the column below is the one board frame for `SCR-27`, its items left→right, and the build wins on every conflict.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | SCR-27 · Share to journal · board (Retro Dark) | Board of extension states | The board reads left→right as: three columns only, each with the host's "Thursday" line, the "Cancel" action and the app name "DUOMOOD" over the sheet. 1 default, share extension over Notes ("FROM NOTES" · the quoted text · "Saves to today's entry · Thu 22 Oct" · "Note" prefilled · "Saved on this device. Nothing is uploaded." · "Save to today's entry" · "Save to yesterday instead") · 2 Loading ("FROM NOTES" · "Reading what you shared…" · "Saves to today's entry · Thu 22 Oct" · "Note" with "…" · "Save to today's entry" · "Save to yesterday instead") · 3 Error ("COULDN'T READ IT" · "Notes didn't hand over the text. Copy it, then paste it into today's note.", with the destination, the note field and both save actions still present). The board stops there: an unsupported type and a photo share are spec-only states, not drawn columns. |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-27, SCR-27.B01…B04 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-27 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-27 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-27, SCR-27.B01…B04 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: the error is a read failure ("COULDN'T READ IT") quoted in the copy block, and the unsupported type and the photo share are marked spec-only | SCR-27, SCR-27.B01 |
| 0.6 | 2026-10-23 | CR-15: labels name the content's kind ("SHARED TEXT" / "SHARED LINK" / "SHARED PHOTO") and the error reads "This item couldn't be read", never the source app | SCR-27.B01 |
| 0.7 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
