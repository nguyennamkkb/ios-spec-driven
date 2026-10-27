---
spec: 03-screens/SCR-11-journal-editor
version: 0.7
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-11 · Journal editor

Trace: F-10
Kind: main
Surface: iphone
Status: active

## Goal

Let the user write a longer entry, starting from a prompt or from their own first line, in one continuous page.
Success metric: a saved entry in ≤ 3 taps from the prompt; ≥ 50 % of opened editors save; a first word typed in ≤ 1.5 s of opening.
First Glance: the prompt, with the page already waiting under it — a caret, not a form.
Value contract: writing is optional and never blocks the check-in; the prompt is a help, not a requirement.

## Usage context

- Persona: PER-01 (the tired student who sometimes wants to say more) and PER-03 (a returning writer who kept a diary before)
- Moment and mood: reflective, sometimes heavier than the quick check-in allows; may be lying down
- Comes from: `SCR-17` (add to an entry), `SCR-09` (a longer note), the share sheet (`SCR-27`)
- Surface context: iPhone in hand, portrait; presented as a full-height sheet with the keyboard open

## Functional blocks

### SCR-11.B01 · The page and its prompt
Trace: F-10
Status: active

- Function: open a page with the caret ready, a prompt above it, and nothing else demanding an answer.
- Data: one prompt drawn from the user's own context and recent entries ("What made today feel Steady?"); the prompt can be replaced or removed; the date is written with the page, not asked for.
- Actions: type immediately; swap the prompt; dismiss the prompt; write nothing and close.
- Drawn: the date and time head the page ("Thu 22 Oct · 21:10"); the prompt carries an eyebrow naming where it came from ("Prompt · From today’s steady check-in") and falls back to a bare "Prompt" with "What's on your mind today?" when the day has no check-in behind it.
- Drawn: two quiet actions sit beside the prompt ("Another", "No prompt"); the page counts what it holds under the text ("129 / 2000") and opens on a placeholder line ("Start with one word…") when empty; a row of word chips taken from earlier writing ("Monday" · level · again) sits under the page and inserts that word.

### SCR-11.B02 · Dictate instead of typing
Trace: F-23
Status: active

- Function: add words by speaking, with the transcript landing in the page on device.
- Data: a dictation control; the transcript replaces the speech as text; the audio is always discarded (CR-07 · L).
- Actions: start and stop dictation; there is no option to keep the audio.
- Drawn: a failed transcription leaves a banner above the page — "Couldn’t transcribe that", "Your words are safe — keep typing or try again.", one "Retry" action — while the page keeps the text it already holds.

### SCR-11.B03 · One photo
Trace: F-10
Status: active

- Function: attach one photo when a picture says more than the sentence.
- Data: one image per entry, with a short caption line; the photo is stored on device with the entry.
- Actions: add, replace, remove.
- Drawn: with a photo attached the counter line reads "1 photo · 129 / 2000", the photo sits above a caption line ("Riverside, after work") and a "Replace" action.
- Drawn: when the system photo picker is unavailable or restricted an inline banner replaces the add action. The picker asks for no photo-library permission, so this state is only that fallback (FR-059, CR-15) — "Photo access is off", "Allow photos for DUOMOOD to add one to this entry.", one "Allow" action — while the caption and "Replace" stay.

### SCR-11.B04 · Save and close
Trace: F-10
Status: active

- Function: keep the entry without a save ceremony, and let the user leave safely.
- Data: one primary action "Save"; closing with text present asks once whether to keep the draft — sheet title "Keep this draft?", body "You wrote 129 characters. Keep them for later, or let them go.", actions "Keep draft" and "Discard".
- Actions: save to the shared store; discard on explicit confirm; the entry becomes part of the day's record on `SCR-17`.
- Drawn: a failed save leaves the page intact with an inline line ("Couldn't save the note", "Kept as a draft on this iPhone") and one "Retry" action.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b8_07 Quick Journal | An empty page with the caret in it, one commit in the keyboard bar, a prompt offered as an insert | The page is ready rather than a form; one commit inside the keyboard bar | A toolbar of formatting options | Yes — DD-02 |
| b8_08 Ritüel journal | The prompt stays above the text it answered, the date sits with the text | The prompt stays above its answer; the date belongs to the page | Decorative paper texture as the only identity | Yes — DD-03 |
| b4_06 Freud | A free-text field with a dictation alternative | Dictation beside the field | Seven steps before value | Yes for the device only |

### Block SCR-11.B01

| Criterion | Option A: a prompt above a ready page | Option B: a prompt gallery the user must choose from first |
|---|---|---|
| Steps to the first word | 0 — the caret is already there | 1 tap on a prompt, then typing |
| Fit with DD-01 | The page is the surface; the save is the only filled block | The gallery becomes a second screen with its own accent |
| Informed by | b8 G1 (07, 08) | none — no reference shows a required gallery |
| Risk / build cost | One page plus a prompt line | A prompt library, a chooser and a second navigation step |
| Accessibility | The field holds focus on open; VoiceOver starts in the page | The chooser must be traversed before any writing |

**Choice:** A — because the entry is the writing, not the choosing; DD-02 keeps one idea on the screen, and a gallery would insert a decision before the user has said anything.

## Delight moments

- The prompt quotes the user's own recent words when it can ("You wrote "a long day" on Tuesday — what made today different?"), so the page feels addressed to them rather than templated (DD-03).

## Image need

- none — the page is the content; a decorative illustration would compete with writing.

## Edge cases

- First launch: reachable only after onboarding; the prompt falls back to a neutral question when no history exists.
- No data: an empty page with a neutral prompt; saving requires at least one character.
- A lot of data: the page scrolls; a long entry is one continuous text, not paginated.
- Error / lost permission: photo access denied → the photo action states that access is off and how to allow it; a dictation failure shows the banner "Couldn’t transcribe that" · "Your words are safe — keep typing or try again." with a "Retry" action, so typing stays available; a store failure keeps the text and states it was not saved.
- Leaving halfway: closing with text asks once to keep or discard; keeping stores a draft in the shared store.
- Largest text size: the prompt wraps above the page; the save action stays in the keyboard bar.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | The save action is the only filled block; nothing else on the page is accent-filled |
| DD-02 | One idea — write; dictation and photo are alternates to the same act, not extra questions |
| DD-03 | The page is type; the date and the prompt are stated in words, not in chrome |
| DD-05 | The page is one meaningful group and is not wrapped in a second container |
| DD-07 | Nothing is locked behind the plan on this screen; writing is free |

- Anti-goals respected: one accent family; one filled block; no gradients; no nested cards; no chart; no orange text at body size.
- Signature motifs used: none of the data motifs appear — this screen has no numbers to compare, so the ink pill and the page carry it.
- Vocabulary: PRD §8 words only — the prompt may quote mood words the user recorded; no new scale is introduced.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); any mood word quoted comes from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-05, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to F-10 or F-23
- ✅ Blocks ordered by value: the page, the voice, the photo, the exit
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error, leaving halfway
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## States drawn or dropped (CR-09, 2026-10-23)

- Dropped: draft-restore loading — the draft is read from the device instantly.

## Copy as built (CR-10, 2026-10-23)

Quoted verbatim from the editor frames as drawn on the 📱 Screens page.

- Date line "Thu 22 Oct · 21:10" · commit "Save"
- Prompt with a source: eyebrow "Prompt · From today’s steady check-in", question "What made today feel Steady?"
- Prompt without a source: eyebrow "Prompt", question "What's on your mind today?"
- Prompt actions "Another" · "No prompt" · empty field placeholder "Start with one word…"
- Word chips '"Monday"' · "level" · "again"
- With a photo: counter "1 photo · 129 / 2000" · caption "Riverside, after work" · action "Replace"
- Photo access off: "Photo access is off" · "Allow photos for DUOMOOD to add one to this entry." · action "Allow"
- Save failed: "Couldn’t save the note" · "Kept as a draft on this iPhone" · action "Retry"
- Close with text (`FBK-07`): title "Keep this draft?" · "You wrote 129 characters. Keep them for later, or let them go." · actions "Keep draft" · "Discard"
- Dictation failed (`FBK-08`): "Couldn’t transcribe that" · "Your words are safe — keep typing or try again." · action "Retry"
- Counter without a photo "129 / 2000", and "0 / 2000" on an empty page

## States drawn (columns, left→right)

CR-13 (2026-10-23): every state below is a column on the 📱 Screens page, in the order the file draws them left to right; the frame name in the table is the reference. The Retro Dark editor is the default, and the Retro Light frame changes appearance only. No loading frame exists for this screen, because nothing is fetched before the page opens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | Journal editor (Retro Dark) | Default | Prompt sourced from today's check-in, text in the page, counter "129 / 2000", word chips under the page |
| 2 | Journal editor · Empty (Retro Dark) | Empty page | Prompt falls back to "Prompt" and "What’s on your mind today?"; placeholder "Start with one word…"; counter "0 / 2000" |
| 3 | Journal editor · With photo · keyboard down (Retro Dark) | Photo attached, keyboard dismissed | The keyboard is down and the whole page is visible; counter reads "1 photo · 129 / 2000" with the photo's caption and "Replace" |
| 4 | Journal · Photo access off (Retro Dark) | Photo access denied | An inline banner states "Photo access is off" with one "Allow" action; the caption and "Replace" stay |
| 5 | Journal · Save failed (draft kept) (Retro Dark) | Save failed | The page is unchanged; an inline line states "Couldn’t save the note" and "Kept as a draft on this iPhone" with "Retry" |
| 6 | Journal editor · Largest text (AX adapted) · full scroll (Retro Dark) | Largest text size | The content scrolls inside the screen height; the prompt, the page and the counter stack and the whole page is reached by scrolling |
| 7 | Journal editor (Retro Light) | Light appearance | Same content as column 1 in the light appearance |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-11, SCR-11.B01…B04 |
| 0.2 | 2026-10-23 | CR-07 · L: dictation only, audio always discarded | SCR-11.B02 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-11 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-11, SCR-11.B01…B04 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: FBK-07 keep-draft sheet and FBK-08 dictation banner quoted, largest-text scrolls inside the screen height, draft-restore loading confirmed dropped | SCR-11, SCR-11.B02, SCR-11.B04 |
| 0.6 | 2026-10-23 | CR-15: "Photo access is off" kept only as the fallback when the system picker is unavailable or restricted | SCR-11.B03 |
| 0.7 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
