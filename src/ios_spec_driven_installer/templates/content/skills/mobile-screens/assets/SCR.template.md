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
Name: <Standard Name — identical to the inventory row>
Figma: <node id of the section `SCR-NN · <Name>` — once it exists in Figma>
Trace: F-01
Kind: main
Surface: phone
Status: active

<!-- Kind: main | home | splash | onboarding — phone surface only; order splash → onboarding (7–13, mobile-onboarding) → home → inner screens.
     Surface: phone (default; the line may be omitted) | watch | widget | extension:<kind> — must be declared in 01-prd targets.
     Non-phone surfaces: drop the Kind line (or keep Kind: main); read references/screen-guide.md section 6.
     Name: one to three words, Title Case, unique (conventions 13.3). Figma: leave the line out until the section exists. -->

## Goal

<One sentence: what the user comes here to do.>
Success metric: <measurable number>
First Glance: <what must win attention first and why — intent, not layout>
Value contract: <the one thing the user must understand without reading every block>

## Usage context

- Persona: PER-01
- Moment and mood:
- Comes from: <screen/entry point, for reference only — detailed flow is step 5>
- Surface context: <phone in hand / wrist raise / Home Screen or Lock Screen glance / inside the host app — widget: supported families; watch: complications>

## Functional blocks

### SCR-NN.B01 · <most important block>
Trace: F-01
Status: active
Access: <free | plus | plus-locked — what the free user sees and what a tap does; drop the line when nothing is sold>
Capability: <permission / system capability / `permission-manifest` entry it needs; drop the line when none>

- Function:
- Data: <what is shown / entered, realistic length>
- Actions: <action → SCR-NN | → FBK-NN | → data: <what changes> | → system: <alert / share sheet…>; widget/extension: the deep-link or hand-off target>

### SCR-NN.B02 · <block name>
Trace: F-01
Status: active

- Function:
- Data:
- Actions: <action → result>

## Options

<!-- Compare ≥ 2 viable options for the most important block (and any block with a hard choice), argued with
     mobile-ui-master and the DDs. Cite existing Figma frames or components (CMP-NN, node ids) when they already solve it. -->

### Block SCR-NN.B01

| Criterion | Option A: <name> | Option B: <name> |
|---|---|---|
| Steps for the main task | | |
| Fit with DD-01 | | |
| Reuses | <CMP-NN / node id, or new> | <CMP-NN / node id, or new> |
| Risk / build cost | | |
| Accessibility | | |
| Platform feasibility | <system API, permission or limit it relies on> | |
| Score (ux-review.md §5: efficiency · familiarity · accessibility · room to grow · cost · risk) | <x/30> | <x/30> |

**Choice:** <A/B> — because <reason tracing DD/MKT/PER>. Revisit if <KPI or Goal metric condition>.

## States

<!-- One row per state × appearance that Figma must draw. Required: default in Dark and Light; widget screens also
     placeholder. Largest text is NOT a state (it is a temporary 4c check in mobile-wireframe, conventions 3.2). Add a row
     per edge case that changes what the screen shows (empty, loading, error, success, offline, permission, locked, or a
     screen-specific state such as heavy-day). Every state later gets a WF.S (step 4) and an FR saying when it shows and
     how the user leaves it (step 6). Frame follows conventions 13.3; Node stays empty until mobile-wireframe step 4d syncs it. -->

| State | Appearance | Why | Frame | Node |
|---|---|---|---|---|
| default | Dark | the everyday view | SCR-NN · <Name> · Default · Dark | |
| default | Light | the everyday view | SCR-NN · <Name> · Default · Light | |
| empty | Dark | first launch, no data | SCR-NN · <Name> · Empty · Dark | |

## Copy

<!-- Every string the screen shows, in English, keyed area.screen.element: titles, labels, buttons, errors,
     empty states, accessibility labels, and the longest realistic value for stress tests. -->

| Key | Text | Note |
|---|---|---|
| screen.<slug>.title | <Title> | |
| screen.<slug>.primaryAction | <Verb> | |
| screen.<slug>.emptyBody | <one sentence> | empty state |
| screen.<slug>.errorBody | <what happened · what to do> | error state |
| screen.<slug>.a11y.primaryAction | <`screen-reader` label> | accessibility |
| system.permission.<name> | <permission purpose string> | permission named in a block's Capability: — drop when none |
| notification.<kind>.title | <title> | notification this screen sends or is opened by — drop when none |
| notification.<kind>.body | <body> | |
| notification.<kind>.hiddenPreview | <text shown when previews are hidden> | |

## Delight moments

- <behaviour + feeling> (DD-01) · Haptic: <TOK-.. or none> · `reduced-motion`: <what replaces the motion>

## Image need

- <none | role (hero · illustration · empty-state · success · background · evidence) — why it helps this screen's job>

## Edge cases

<!-- Each edge case names the state that shows it (→ state) or says the screen does not change. -->

- First launch: → <state>
- No data: → <state>
- A lot of data: → <state>
- Error / lost permission: → <state>
- Success the user must see: → <state or FBK-NN>
- (Widget/extension) Stale data, app never opened:
- (Watch) Phone disconnected:

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | <concrete: which block / option / delight moment follows it> |

- Anti-goals respected: <each anti-goal of the chosen direction — how this screen stays inside it>
- Signature motifs used: <which, where — or "none needed" with a reason>
- Interaction rules used: <tappable text, chrome, dismissal, lock — which apply here and how>
- Vocabulary: PRD §8 words only — <scales used on this screen>
- UX pass (ux-review.md §2, §3, §6): <BLOCKER/HIGH found and fixed · open MEDIUM with reason · none>
- Verdict: <on direction | drift found and fixed: …>

## Self-check

- ⬜ `Name:` is the standard name (1–3 words, Title Case) and matches the inventory row
- ⬜ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ⬜ Image need stated; scales use PRD §8 words; every "per §X" points to text that says it
- ⬜ Direction check cites the DDs that govern this screen, every anti-goal and the interaction rules used; verdict "on direction"
- ⬜ `Surface:` is phone (or omitted) or a target declared in `01-prd` `targets:`, and matches `_inventory.md`
- ⬜ (Splash/onboarding) Kind correct, phone surface only, skippable, no terms/rating prompt/device how-to
- ⬜ (Non-phone surface) Served F has a matching `Target:`; few blocks, glanceable, hand-off to the app named
- ⬜ Every block has `Trace:` to an F, matching `_inventory.md`; `Access:` on every block when a paid plan is sold; `Capability:` on every block that needs a permission or system API
- ⬜ Blocks ordered by value, with data and actions
- ⬜ Comparison of ≥ 2 options with a §5 score, a choice, a DD-based reason and a revisit condition; existing CMPs reused where they fit
- ⬜ UX pass leaves no open BLOCKER or HIGH
- ⬜ `## States` has default in Dark and Light, no largest-text row, placeholder on a widget, and a row for every edge case that changes the screen
- ⬜ Every action names its result; every edge case names the state that shows it
- ⬜ `## Copy` holds every string, error and accessibility label, keyed area.screen.element, plus permission purpose strings and notification texts
- ⬜ Delight moment traced to DD, with haptic and `reduced-motion` behaviour
- ⬜ Edge cases: first time, empty, error
- ⬜ No words for position, size, colour, layout components
- ⬜ No feature beyond the PRD

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
