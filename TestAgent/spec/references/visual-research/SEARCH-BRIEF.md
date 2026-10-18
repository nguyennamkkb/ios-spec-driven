# Visual search brief · MoodTracker

Step 2 (`ios-design-direction`) style research. Built only from `spec/01-prd.md` and `spec/00-market.md`.

## What to find — the feeling and the job

- **The job:** record how a day felt in a few taps, then read back weeks of it and one sentence that names the likely cause (`F-01`, `F-03`, `F-04`).
- **The feeling people arrive with:** `PER-01` opens the app on the sofa at 22:00, tired, slightly guilty about a low day — the app must not add weight to that moment. `PER-02` opens it between two meetings with 20 seconds available, tense, then reviews the week on a Sunday evening and shows it to a therapist (`PER-02` moment of use, `MKT-04`).
- **What the references must show:** an app that holds data quietly, is pleasant to open on a low day, and makes one sentence of explanation feel trustworthy rather than clinical. Both private evening use and quick mid-workday use have to look plausible in the same visual language.
- **Ground (user instruction, 2026-10-18):** the interface is **light, on a white page ground**. References must be read for what they do *on white*; a dark-first screen informs structure only (list order, numeral scale, hierarchy) and its palette is not adopted. `b1-direction-quiet-signal` was queried dark-first, so its palette is out of scope and `b3-direction-light-ground` carries the palette research.

## What to avoid — the gaps we answer

| Avoid | Why |
|---|---|
| Long customisable metric lists with many equal-weight rows (Bearable) | Reviews report a full day of logging taking over 10 minutes and feeling overwhelming (`MKT-01` weakness column) |
| Chart walls, aggregated calendars and pie grids | Study participants rejected aggregated review shapes (50–59%) and wanted trend plus feed (`MKT-05`) |
| Guilt-bearing streak counters and red "missed day" states | Users avoid recording bad moods; punishment makes the record worse (`MKT-06`) |
| Clinical / medical framing, scales and questionnaires | The product makes no clinical claim (`01-prd` §7) |
| Illustration-heavy, gamified or playful mascot styles | They carry no meaning for the insight and date quickly; the product's value is explanation |
| Dense paywall chrome with locked rows everywhere | Billing trust is the open complaint in this category (`MKT-08`) |

## Platform

`01-prd` `targets:` = `iphone`, `widget`, `watch`, `extension:intents`.

- iPhone is the base. References must be iOS-native structure (tab or single-stack iOS patterns, sheets, system type) — no web or Android chrome.
- Add queries for the Lock Screen and Home Screen widget (glanceable, works on a photo wallpaper, tinted rendering), the Apple Watch face / complication / Smart Stack entry, and the Control Center / Shortcuts control.

## Selection criteria (in order)

1. Expresses `PER-01`'s evening moment or `PER-02`'s 20-second moment.
2. iOS-native structure, not a web app in a frame.
3. Visually distinct from Daylio, Bearable, How We Feel and Apple Health State of Mind.
4. Legible at small sizes and in dark mode.
5. No watermark, no stock mockup chrome.

## Anti-criteria

- Purple/blue gradient decoration, glass used as decoration rather than layering, every block as a card (anti-slop list).
- Screens whose only idea is colour: three palettes on one structure are one direction, not three.

## Batches

| Batch | Cluster to explore | Home |
|---|---|---|
| `b1-direction-quiet-signal` | The data kept quiet: instrument-like, tonal, calm, typography-led, dark-first | `spec/references/visual-research/b1-direction-quiet-signal/` |
| `b2-direction-warm-ritual` | The daily ritual made warm: paper, soft colour, one slow moment a day | `spec/references/visual-research/b2-direction-warm-ritual/` |

### Queries

`b1-direction-quiet-signal` (≥ 2 synonyms plus the target surfaces):

- `calm mood tracker app ios minimal dark mode`
- `health trend app ios quiet minimal typography dashboard`
- `sleep tracking app ios minimal dark interface`
- `lock screen widget ios minimal dark mood`
- `apple watch complication minimal mood face`

`b2-direction-warm-ritual` (≥ 2 synonyms plus the target surfaces):

- `mood journal app ios warm paper texture`
- `daily check-in app ios soft color one screen`
- `gratitude journal app ios illustration calm evening`
- `ios widget soft warm pastel habit`
- `apple watch app warm minimal check-in`

## Rules

- Pinterest pins are study material: they never become `MKT`, never ship as assets, and never create, remove or reprioritise a feature (`spec-conventions` §13).
- Every keep carries `pin_url` and the collected date in `SELECTION.md`; style cards land in `ANALYSIS.md` and close with a `## GROUPING` verdict.
- A batch counts as finished only with ≥ 1 `KEEP` row and a `Verdict:` line.
