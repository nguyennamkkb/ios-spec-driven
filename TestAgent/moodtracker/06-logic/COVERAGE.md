# Logic coverage · step 6

Two checks run on this layer. `ios-trace` proves the file structure, the IDs and the traces; `tools/check-logic.py` proves that the requirements actually describe what the screens, the flows and the build contain. Run both after any edit to `06-logic/`:

```bash
python3 .claude/skills/ios-trace/scripts/trace.py --spec spec/moodtracker scan
python3 tools/check-logic.py
```

## What the coverage check proves

| Check | What it means | Result |
|---|---|---|
| blocks covered | every `SCR-NN.BNN` block has at least one requirement pointing at it | **122 / 122** |
| edges covered | every `FL-NN.ENN` screen transition has a requirement (nav style, payload, way back) | **70 / 70** |
| states covered | every state drawn in a screen's columns table is named by a requirement of that screen | **all** |
| feedback surfaces | all 16 `FBK` surfaces have a requirement with their copy and dismissal rule | **16 / 16** |
| tips | all 10 `TIP` first-visit tips have a requirement (once only, reset from Settings) | **10 / 10** |
| entities | every `DM` entity is named by a requirement that writes or reads it | **10 / 10** |
| quoted copy | every quoted UI string in a requirement exists in the screens or the Figma dump (derived examples listed in `tools/quote-allow.txt`) | **0 unmatched** |
| requirement shape | one EARS statement per FR, at least one measurable acceptance criterion, no duplicate FR id | **266 / 266** |

## Files

| File | Range | Covers |
|---|---|---|
| `FR-onboarding.md` | FR-001…FR-040, FR-284…FR-288 | splash, the ten onboarding steps (widgets and Apple Watch added by CR-63), both skip and back paths, the paired-watch routing, the failed first save, the denied reminder |
| `FR-capture.md` | FR-041…FR-060 | Today, the check-in sheet, the journal editor |
| `FR-history.md` | FR-061…FR-075 | the month and year field, the day, in-place edit |
| `FR-insight.md` | FR-076…FR-090 | compare, insight, recap |
| `FR-tools.md` | FR-091…FR-105 | the reset session, the Live Activity, badges |
| `FR-settings.md` | FR-106…FR-120 | settings, plan, paywall, export, deletion |
| `FR-surfaces.md` | FR-121…FR-150 | watch, widgets, Siri, share extension |
| `FR-platform.md` | FR-151…FR-163 | shared store, lock-screen privacy, notifications, sync, KPI log, performance, accessibility |
| `FR-navigation.md` | FR-171…FR-196 | the screen transitions the flows define |
| `FR-feedback.md` | FR-201…FR-217 | the 16 feedback surfaces |
| `FR-states.md` | FR-221…FR-248 | the states each screen draws |
| `FR-data.md` | FR-251…FR-255 | the entities and what a missing row returns |
| `FR-tips.md` | FR-261…FR-270 | the ten first-visit tips |
| `data-model.md` | DM-01…DM-10 | the ten entities, storage, App Group subset, watch-local data |

## Rules this layer keeps

- One requirement, one behaviour, one EARS sentence.
- Every acceptance criterion is measurable: a string, a count, a state name or a timing.
- A number or a string in a requirement is copied from the screen file, never invented; a derived example is listed in `tools/quote-allow.txt` with the reason.
- Failures and cancellations are requirements too: a failed save, a denied permission, a cancelled purchase, a missing photo, a watch queue that never connects.
- Cross-target requirements say what is written, where, the trigger and the conflict rule (FR-151, FR-155…FR-158, FR-121…FR-150).
