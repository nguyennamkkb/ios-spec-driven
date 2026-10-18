---
spec: 03-screens/SCR-NN-slug
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 02-design-direction@X.Y
  - 03-screens/_inventory@X.Y
updated: YYYY-MM-DD
---

# SCR-NN · <Screen name>
Trace: F-01
Kind: main
Surface: iphone
Status: active

<!-- Kind: main | home | splash | onboarding — iPhone surface only; order splash → onboarding (7–13, ios-onboarding) → home → inner screens.
     Surface: iphone (default; the line may be omitted) | watch | widget | extension:<type> — must be declared in 01-prd targets.
     Non-iPhone surfaces: drop the Kind line (or keep Kind: main); read references/screen-guide.md section 6. -->

## Goal

<One sentence: what the user comes here to do.>
Success metric: <measurable number>
First Glance: <what must win attention first and why — intent, not layout>
Value contract: <the one thing the user must understand without reading every block>

## Usage context

- Persona: PER-01
- Moment and mood:
- Comes from: <screen/entry point, for reference only — detailed flow is step 5>
- Surface context: <iPhone in hand / wrist raise / Home Screen or Lock Screen glance / inside the host app — widget: supported families; watch: complications>

## Functional blocks

### SCR-NN.B01 · <most important block>
Trace: F-01
Status: active

- Function:
- Data: <what is shown / entered, realistic length>
- Actions: <what the user can do; widget/extension: deep-link or hand-off target>

### SCR-NN.B02 · <block name>
Trace: F-01
Status: active

- Function:
- Data:
- Actions:

## Implementation options

### Pattern research

informed-by: references/visual-research/bN-pattern-<slug>/ANALYSIS.md#G1

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| <file> | <how it solves the job> | <structural device> | <dark pattern / container debt> | <DD-.. yes / no — why> |

### Block SCR-NN.B01

| Criterion | Option A: <name> | Option B: <name> |
|---|---|---|
| Steps for the main task | | |
| Fit with DD-01 | | |
| Informed by | <pattern group or keep> | <pattern group or keep> |
| Risk / build cost | | |
| Accessibility | | |

**Choice:** <A/B> — because <reason tracing DD/MKT/PER>.

## Delight moments

- <behaviour + feeling> (DD-01)

## Image need

- <none | role (hero · illustration · empty-state · success · background · evidence) — why it helps this screen's job>

## Edge cases

- First launch:
- No data:
- A lot of data:
- Error / lost permission:
- (Widget/extension) Stale data, app never opened:
- (Watch) Phone disconnected:

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | <concrete: which block / option / delight moment follows it> |

- Anti-goals respected: <each anti-goal of the chosen direction — how this screen stays inside it>
- Signature motifs used: <which, where — or "none needed" with a reason>
- Vocabulary: PRD §8 words only — <scales used on this screen>
- Verdict: <on direction | drift found and fixed: …>

## Self-check

- ⬜ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ⬜ Image need stated; scales use PRD §8 words; every "per §X" points to text that says it
- ⬜ Pattern research cited (`informed-by:` a finished batch); every pattern row says whether it fits the direction
- ⬜ Direction check cites the DDs that govern this screen, every anti-goal and the signature motifs; verdict "on direction"
- ⬜ `Surface:` is iphone (or omitted) or a target declared in `01-prd` `targets:`, and matches `_inventory.md`
- ⬜ (Splash/onboarding) Kind correct, iPhone surface only, skippable, no terms/rating prompt/iOS how-to
- ⬜ (Non-iPhone surface) Served F has a matching `Target:`; few blocks, glanceable, hand-off to the app named
- ⬜ Every block has `Trace:` to an F, matching `_inventory.md`
- ⬜ Blocks ordered by value, with data and actions
- ⬜ Comparison of ≥ 2 options with a choice and a DD-based reason
- ⬜ Delight moment traced to DD
- ⬜ Edge cases: first time, empty, error
- ⬜ No words for position, size, colour, layout components
- ⬜ No feature beyond the PRD

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
