# ANALYSIS · b4-pattern-checkin

Functional cards read from `images/contact_sheet.png` on 2026-10-18. These study **how a screen does its job**, not its style; no layout, value or colour is taken from them.

## KEEP 03 — b4_03_Mood_Check_Healthcare_Mental_Health_Mobi.jpg — https://www.pinterest.com/pin/1130685050222534526/ — collected 2026-10-18
Serves: SCR-04 check-in question
Job pattern: one question, one row of answers, one commit
Blocks: question; answer row; commit
Interaction: tap an answer, then commit
States shown: default, selected
Steal: the answer row carries the whole decision; commit is the only accent
Avoid: a second question on the same view
Fits direction: yes — DD-03, DD-02

## KEEP 07 — b4_07_Mood_Tracking_App_UI_Design_Playful_Mobi.jpg — https://www.pinterest.com/pin/375417318960459170/ — collected 2026-10-18
Serves: SCR-04
Job pattern: the question is the title and the answers are the only controls
Blocks: question; answer row; commit
Interaction: tap answer then commit; a skipped commit keeps the answer selectable
States shown: default, selected
Steal: a single answer row with no labels needed once the question is explicit
Avoid: colour-only selected state
Fits direction: yes — DD-03, DD-05

## KEEP 09 — b4_09_Tiimo_iOS_Screen_Mobbin_UI_UX_design_ins.jpg — https://www.pinterest.com/pin/886646245407121110/ — collected 2026-10-18
Serves: SCR-04
Job pattern: one shape, one word as the answer, one Next
Blocks: question; single answer shape with its word; commit
Interaction: tap the shape to accept the word, then Next
States shown: default, selected
Steal: the answer is a word, not a number
Avoid: a numeric scale
Fits direction: yes — DD-05, DD-03

## KEEP 11 — b4_11_How_are_you_really_feeling_today.jpg — https://www.pinterest.com/pin/1107604102128210928/ — collected 2026-10-18
Serves: SCR-04
Job pattern: an explicit time promise sets the expectation before the answer
Blocks: promise line; answer row; commit
Interaction: tap answer, commit
States shown: default, selected
Steal: state the time cost in words
Avoid: a promise the app cannot keep
Fits direction: yes — DD-03; supports KPI-02

## KEEP 12 — b4_12_Personal_project.jpg — https://www.pinterest.com/pin/1059260774906100048/ — collected 2026-10-18
Serves: SCR-05 check-in context
Job pattern: factors edited in place with inline plus/minus, after the answer
Blocks: mood summary; factor rows with inline adjust; note
Interaction: inline plus/minus per factor; no editor screen
States shown: default, adjusted
Steal: inline adjustment instead of a settings trip
Avoid: six or more factor rows at once
Fits direction: yes — DD-06, DD-01

## MAYBE 15 — b4_15_Emotion_regulation_app_design_trends.jpg — https://www.pinterest.com/pin/932315560350872635/ — collected 2026-10-18
Serves: SCR-05
Job pattern: a rating row followed by chips, so context comes after intensity
Blocks: rating row; chip row; commit
Interaction: tap rating, tap chips
States shown: default, selected
Steal: chips arrive only after the rating
Avoid: two answer layers before the mood is logged
Fits direction: partly — DD-03 allows one question per screen

## KEEP 16 — b4_16_802203752418191024.jpg — https://www.pinterest.com/pin/802203752418191024/ — collected 2026-10-18
Serves: SCR-04
Job pattern: the chosen answer is marked by scale and position, so colour is not the only carrier
Blocks: answer row with one selection; commit
Interaction: tap to select; selection shown by shape and fill
States shown: default, selected
Steal: selection shown twice (shape plus fill)
Avoid: selection marked by hue only
Fits direction: yes — DD-05; honours 'mood never carried by colour alone'

## KEEP 19 — b4_19_788130003556509842.jpg — https://www.pinterest.com/pin/788130003556509842/ — collected 2026-10-18
Serves: SCR-04
Job pattern: four labelled answers as the whole choice set
Blocks: answer options; commit
Interaction: tap one label; commit
States shown: default, selected
Steal: a small labelled choice set instead of a long palette
Avoid: more than five options on one view
Fits direction: yes — DD-03, DD-05

## MAYBE 23 — b4_23_Volume_control.jpg — https://www.pinterest.com/pin/1133147956255420581/ — collected 2026-10-18
Serves: SCR-04
Job pattern: a segmented control as the answer to a level question
Blocks: level segment; commit
Interaction: drag or tap the segment
States shown: default, adjusted
Steal: a level control for energy
Avoid: a segment with no visible value label
Fits direction: yes — for the energy question in SCR-05

## MAYBE 25 — b4_25_Energy_App.jpg — https://www.pinterest.com/pin/778137641868165693/ — collected 2026-10-18
Serves: SCR-04
Job pattern: an illustrated check-in on a soft ground
Blocks: illustration; answer row; commit
Interaction: tap answer
States shown: default
Steal: the answer row placement
Avoid: illustration competing with the answer
Fits direction: no — the illustration outranks the question, which breaks DD-03; recorded as a rejected shape

## KEEP 27 — b4_27_112097478221225231.jpg — https://www.pinterest.com/pin/112097478221225231/ — collected 2026-10-18
Serves: SCR-04 vocabulary
Job pattern: a wheel arranges emotion words spatially so a user can find one they recognise
Blocks: vocabulary wheel; chosen word; commit
Interaction: tap a word on the wheel
States shown: default, chosen
Steal: spatial vocabulary instead of a flat list
Avoid: requiring drag to answer
Fits direction: partly — DD-05 yes; the drag has no visible alternative, so SCR-04 takes the vocabulary and not the gesture

## KEEP 32 — b4_32_379076493659193243.jpg — https://www.pinterest.com/pin/379076493659193243/ — collected 2026-10-18
Serves: SCR-04 vocabulary
Job pattern: a grid of emotion words, each with a face, grouped by intensity
Blocks: word grid; selection; commit
Interaction: tap a word
States shown: default, selected
Steal: the option carries the word plus a plain description
Avoid: an unlabelled emoji grid
Fits direction: yes — DD-05, and MKT-07 directly

## GROUPING — 3 groups
- **Group A "One question, one row, one commit"** (members 03, 07, 09, 11, 16, 19) — thesis: the check-in is a single question answered in one interaction, with the commit as the only accented control.
- **Group B "Vocabulary first"** (members 32, 27, 09) — thesis: every option carries a word and a plain description, so a user who cannot name the feeling still finds it.
- **Group C "Context right after the answer"** (members 12, 15, 23) — thesis: energy, factors and intensity are edited in place after the mood is chosen, never before it.
Verdict: take **Group A** for SCR-04 (question, one answer row, one commit), **Group B** for the option content of SCR-04 (a word plus a one-line description per option), and **Group C** for SCR-05 (energy and tags after the answer, inline, no separate editor). Nothing archived; 25 is recorded as a rejected shape.
