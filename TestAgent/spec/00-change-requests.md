# Change Requests

Proposals to change an upstream layer, written by the skills when they find something missing or wrong. Only the user changes `Status` (open → accepted / rejected). Never delete an item; handled CRs stay as history.

## Change requests

### CR-01 · F-01 describes the whole day on one screen with one save, while DD-03 puts one question first and moves the rest behind it
Raised-by: ios-screens
Affects: F-01, DD-03
Status: open

- Found while: writing the check-in screen, which must follow DD-03's arbitration ("when a screen could show both the question and the data that will result from it, the question wins and the data moves to the next view") while F-01's user value still reads that the whole day is recorded on one screen — pick a mood, pick an energy level, save.
- Proposal: restate F-01's user value as one flow rather than one screen — the question first, energy and context after the answer, and one save at the end of the flow — so F-01 and DD-03 state the same check-in.
- Impact if accepted: `01-prd` F-01 user value re-read; `SCR-01`, `SCR-04` and `SCR-05` re-checked against the new wording; no screen added and no roadmap change.

### CR-02 · The trial's length is a store setting, so neither the PRD nor the metric fixes how it is stated or measured
Raised-by: ios-screens
Affects: F-07, KPI-04
Status: open

- Found while: writing `SCR-10`, which must state the trial without promising a length the app does not own: the store configures it, so the screen names an end date ("free until 25 Oct") and never a countdown.
- Proposal: state in `01-prd` F-07 that the trial's duration comes from the store configuration and is always expressed as an end date, and state in `00-market` KPI-04 how that end date enters the metric's measurement, so a pricing or policy change cannot contradict the copy.
- Impact if accepted: `01-prd` F-07 wording re-read; `00-market` KPI-04 definition re-read; `SCR-10` re-checked; no screen added.

### CR-03 · The intent set in 01-prd §2 differs from the fixed set in 02-design-direction §7
Raised-by: ios-screens
Affects: F-06, NFR-08, SCR-16
Status: open

- Found while: writing `spec/03-screens/SCR-16-intents-log-and-answer.md`, which must name one fixed intent set for Siri, Shortcuts and the Control Center control.
- Proposal: change `01-prd` §2 (App extension — intents) from "log mood, log energy, read the last entry" to "log a mood, log an energy level, answer with the short form of this week's sentence", matching `02-design-direction` §7 and SCR-16. Reason: the short form is the only reading the sentence layer can return inside a host's display budget, and a "read the last entry" intent would return a mood value that `NFR-03` keeps off a locked device.
- Impact if accepted: `01-prd` §2 and the F-06 difference line; SCR-16 is already written against the direction's set, so no screen change and no roadmap change.

### CR-04 · The rough-day entry has no defined value in the record, so its effect on the trend and the weekly driver is undefined
Raised-by: ios-screens
Affects: F-05, F-01, F-03, F-04
Status: open

- Found while: writing `SCR-03.B01` and `SCR-06.B01` — the rough-day answer records a day with "no mood decision and no note at all" (F-05), while the day page lists every entry with its mood word and energy (F-04, F-02), the days view draws the period's movement (F-04) and the weekly insight names one driver out of the user's check-ins (F-03).
- Proposal: state in `01-prd` F-05 how that entry is represented — whether it carries no mood value (counted in the continuity record, excluded from the trend and from the driver computation) or is recorded as the lowest mood level with its own word — and how it reads on the day page and in the reminder's actions.
- Impact if accepted: `01-prd` F-05 re-read (and its wording with F-03/F-04); the screens that read the same store re-checked (`SCR-03`, `SCR-06`, `SCR-07`, `SCR-08`); the entry state defined in step 6's data model. No new screen.

### CR-07 · The energy check-in is defined as three words in two screens and as "3 of 5" in two others
Raised-by: ios-wireframe
Affects: SCR-01.B01, SCR-05.B01, SCR-03.B01, SCR-06.B01, TOK-09
Status: open

- Found while: wiring `WF-SCR-03`, `WF-SCR-05` and `WF-SCR-06`. `SCR-05.B01` defines three energy levels, each a word with one plain line (Spent, Enough, Full), and `SCR-01.B01` uses the same three; `SCR-03.B01` and `SCR-06.B01` instead give today's energy as a labelled value "energy 3 of 5", and `TOK-09` names today's energy as the reading's one large value. A three-word scale and a five-step numeral scale cannot both be the same control, and the wireframes cannot tell whether the reading is a word ("Enough") or a numeral with a denominator.
- Proposal: state the energy scale once in `02-design-direction` §7/`01-prd` F-01: either the three-word scale (in which case `SCR-03.B01` and `SCR-06.B01` read the word, and `TOK-09` shows that word as the reading's one large value) or a five-step scale the three words map onto (in which case the words stay the answer labels and the numeral is the stored value). Whichever is chosen, `SCR-03`, `SCR-05` and `SCR-06` read one representation.
- Impact if accepted: the energy data of `SCR-01`, `SCR-03`, `SCR-05` and `SCR-06` re-checked against one representation; `TOK-09`'s role re-read; the entry shape defined in step 6's data model. No screen added, no flow change.

### CR-05 · The answer vocabulary on the widget, the watch and the intents differs from the check-in's own answers
Raised-by: ios-wireframe
Affects: F-06, F-09, TOK-24, SCR-04, SCR-12, SCR-14, SCR-16
Status: open

- Found while: writing the non-iPhone wireframes, whose answer slots must be sized to real data — the mood vocabulary of SCR-12, SCR-13, SCR-14 and SCR-16 is four words ("rough", "low", "steady", "good") and SCR-16's energy answer reads "Energy: some", while the check-in (SCR-01, SCR-04, SCR-05) offers five mood answers (Low, Down, Even, Good, High) and three energy levels (Spent, Enough, Full); `TOK-24` states "at most four levels".
- Proposal: settle one vocabulary per value — the mood words and the energy words, with their count — in `01-prd` F-01/F-06/F-09 or in `TOK-24`, so the widget, the Live Activity, the watch and the intents reuse the check-in's own words instead of a second set.
- Impact if accepted: `TOK-24` and SCR-04/SCR-12/SCR-13/SCR-14/SCR-16 re-read for the word lists; slot sizing in `WF-SCR-12`, `WF-SCR-13`, `WF-SCR-14` and `WF-SCR-16` re-measured against the longest settled word. No screen or block added.

### CR-06 · §7's widget content order names a maker mark that no SCR-12 block defines
Raised-by: ios-wireframe
Affects: SCR-12
Status: open

- Found while: writing `WF-SCR-12`, which must place every element in a block ("no element outside a block") — `02-design-direction` §7 fixes the widget's content order as "today's mark (shape plus word), then either 'add today' or today's energy, then the maker mark", but SCR-12's four blocks define no maker mark.
- Proposal: either add the maker mark to SCR-12 as a block or remove it from §7's content order, so the widget's third element is decided in one place.
- Impact if accepted: `02-design-direction` §7 (Widget) or SCR-12 is re-read; `WF-SCR-12` adds or drops one element per family. No scope change.
