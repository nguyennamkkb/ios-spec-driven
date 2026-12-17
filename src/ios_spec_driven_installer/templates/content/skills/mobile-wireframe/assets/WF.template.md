---
spec: 03-wireframes/WF-SCR-NN-slug
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 02-design-direction@X.Y
  - 03-wireframes/_inventory@X.Y
updated: YYYY-MM-DD
---

# SCR-NN · <Screen name>
Name: <Standard Name — identical to the inventory row>
Trace: F-01
Kind: main
Surface: phone
Status: active
Figma: <node id of the section `SCR-NN · <Name>` — filled by mobile-screens step 4 once it exists>

<!-- Kind: main | home | splash | onboarding — phone surface only; order splash → onboarding (7–13, mobile-onboarding) → home → inner screens.
     Surface: phone (default; the line may be omitted) | wearable | widget | extension:<kind> — must be declared in 01-prd targets.
     Name: one to three words, Title Case, unique (conventions 13.3). This file is the screen's only semantic
     document: step 3 (mobile-wireframe) writes it, step 4 (mobile-screens) only draws it in Figma and syncs
     node ids into the WF.S Frame/Node fields and ## Figma index below. -->

# WF-SCR-NN · Wireframe <Screen name>
Trace: SCR-NN, DD-01
Status: active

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
Capability: <camera | photo-library | network | storage | notification:<kind> | background-sync | permission-manifest entry named in platform terms; drop the line when none — the name decides which states this block brings, conventions 3.2>

- Function:
- Data: <what is shown / entered, realistic length; name the pattern when it is one: list/grid/collection, search, camera capture, save>
- Actions: <action → SCR-NN | → FBK-NN | → data: <what changes> | → S-<state> | → system: <alert / share sheet…>; widget/extension: the deep-link or hand-off target>

### SCR-NN.B02 · <block name>
Trace: F-01
Status: active

- Function:
- Data:
- Actions: <action → result>

<!-- Split blocks by what the user sees as one part: if two parts of a block land in different
     regions of the information grid, they are two blocks. A block never spans regions. -->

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

## Information grid

<!-- Semantic layout: named regions, priority, surface level, relations. No values, sizes or coordinates.
     R0 exists only on the screen the launch screen must resemble. See references/wireframe-guide.md. -->

### R0 · Launch screen
- Keeps: <background TOK-.., navigation bar / tab bar if any>
- Drops: all text and dynamic content
- Matches: light/dark, orientation

### R1 · <region name>
- Blocks: SCR-NN.B01
- Priority: primary | secondary | tertiary — <reason>
- Surface: L0 none | L1 tonal | L2 primary | L3 elevated | L4 expressive — <reason: grouping / interaction / emphasis / state / hierarchy / focus / navigation / readability / brand>
- Relation: <to other regions, visibility conditions>
- Principle: DD-01
- Built from: <CMP-NN, or new — reason>

<!-- Widget: one region group per supported family, family in the title, e.g. "R1 · <name> (small)".
     `ongoing-activity`: per presentation (compact leading/trailing, minimal, expanded, lock screen).
     Watch: exactly one primary glance region. Extension: name the host chrome, keep own regions minimal.
     See references/surface-wireframes.md. Delete this comment for phone screens. -->

## Content slots

<!-- One slot per piece of content a region shows. Image slots carry their AST (04-screens/_assets.md):
     the meaning in one line lives here in the concept; sizes and hex never appear in this file. -->

- **<slot name>** · <kind> · source: <data> · copy: <key from ## Copy> · <realistic length / value range> · type TOK-.. · color TOK-.. · overflow: <behaviour>
- **<image slot>** · image · AST-NN · <role> · <placement: full-bleed | inset | spot | background> · <aspect> · surface: <code from mobile-app-imagery surfaces.md> · concept: <one line — the meaning it carries> · pattern: <V1–V9 or in-app> · coverage: <e.g. spans 90 % width / bleeds past top and sides> · <what the text/CTA zone leaves free> · native layers: <chips, bubbles, cards over it, or none> · alt: <what it shows, or `decorative`>

## Interactions

<!-- One row for every action of every block above — no more, no fewer. A result that opens a screen
     must already stand in the block's Actions; inventing one here sends a CR back to this document. -->

| Control | Gesture | Result | Feedback | Intent | Interaction rule |
|---|---|---|---|---|---|
| <slot> | tap | <→ SCR-NN | → FBK-NN | → data: … | → S-<state>; widget: deep-link intent → SCR-NN and state> | TOK-.. | <why, DD-..> | <tappable text / dismissal / lock / —> |

## States

<!-- One WF.S per state the screen can be in — the single definition of its states.
     Each capability/pattern on the blocks brings its states (conventions 3.2):
     camera → permission, camera-access-off; storage → saving, save-error; network → offline, error;
     search → no-results; list/grid → loading, empty, error (+ loading-more when it paginates).
     Appearance, Frame and Node are fields: mobile-screens fills Node at step 4 sync.
     Largest text is NOT a state (conventions 3.2). Widget screens also need S-placeholder.
     Frame name: SCR-NN · <Name> · <State>[ · <Appearance>] (conventions 13.3). -->

### WF-SCR-NN.S-default · Default
Appearance: Dark, Light
Frame: SCR-NN · <Name> · Default · Dark | SCR-NN · <Name> · Default · Light
Node:

- Caused by: <how the screen arrives here>
- Regions that change: <regions that differ from default, or "none — this is the base">
- Replacement content: <copy keys / slots, or "the base content">
- Way out: <control → result, or how the flow advances>

### WF-SCR-NN.S-empty · No data yet
Appearance: Dark, Light
Frame: SCR-NN · <Name> · Empty · Dark | SCR-NN · <Name> · Empty · Light
Node:

- Caused by: <the edge case that lands here>
- Regions that change:
- Replacement content: <copy keys>
- Way out: <control → result>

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

## Edge cases

<!-- Each edge case names the WF.S that shows it or says the screen does not change. -->

- First launch: → S-<state>
- No data: → S-<state>
- A lot of data: → S-<state>
- Error / lost permission: → S-<state>
- Success the user must see: → S-<state or FBK-NN>
- (Widget/extension) Stale data, app never opened:
- (Watch) Phone disconnected:

## Adaptivity

<!-- phone items below. Widget / watch: replace with tinted/accented rendering, always-on / luminance reduced,
     smallest family or case size, largest `text-scaling`, `screen-reader`. Extension: host size limits, dark mode,
     `text-scaling`, `screen-reader`. -->

- Largest `text-scaling`: <which regions reflow, which slots shorten, what is never truncated>
- Smallest supported screen: <which region to keep first>
- Dark mode: <notes beyond tokens>
- `screen-reader`: reading order <R1 → R2 …>; labels for controls without text
- `reduced-motion`: <which motion is replaced by what>

## Figma index

<!-- Filled by mobile-screens at step 4 sync, found by name (find_nodes): the section, every state frame,
     and region → CMP → instance node id. Node ids are bookkeeping: writing them never changes this
     document's version or approval. -->

| Item | CMP | Node |
|---|---|---|
| Section `SCR-NN · <Name>` | — | <node id> |
| Frame `SCR-NN · <Name> · Default · Dark` | — | <node id> |
| R1 · <region name> | CMP-NN | <node id> |

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | <concrete: which block / region / slot / interaction follows it> |

- Anti-goals respected: <each anti-goal of the chosen direction — how this screen stays inside it>
- Signature motifs used: <which region carries which motif — or "none needed" with a reason>
- Interaction rules used: <tappable text, chrome, dismissal, lock — which apply here and how>
- Vocabulary: PRD §8 words only — <scales used on this screen>
- Anti-slop scan (style vocabulary section 5): <none found | found and fixed: …>
- UX pass (ux-review.md §2, §3, §6): <BLOCKER/HIGH found and fixed · open MEDIUM with reason · none>
- Figma review (mobile-screens, step 4): <pending — audit_design / stress_test / highfi review result, filled at sync>
- Verdict: <on direction | drift found and fixed: …>

## Self-check

- ⬜ `Name:` is the standard name (1–3 words, Title Case) and matches the inventory row
- ⬜ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ⬜ Every block has `Trace:` to an F, matching `_inventory.md`; `Access:` on every block when a paid plan is sold; `Capability:` (controlled name) on every block that needs a permission or system API
- ⬜ Every capability/pattern brings its states: camera/photo-library → permission or camera-*; storage → saving/saved + save-error or error; network → offline or error; search → no-results or empty; list/grid/feed → loading, empty, error
- ⬜ Blocks ordered by value, with data and actions; no block spans two regions
- ⬜ Comparison of ≥ 2 options with a §5 score, a choice, a DD-based reason and a revisit condition; existing CMPs reused where they fit
- ⬜ UX pass leaves no open BLOCKER or HIGH
- ⬜ Every `WF.S` covers the declared appearances, names its frame by conventions 13.3, and says cause, regions changed, replacement content and way out; no `largest-text` state
- ⬜ Every action in the blocks is an ## Interactions row with the same result; every edge case names its WF.S
- ⬜ `## Copy` holds every string, error and accessibility label, keyed area.screen.element, plus permission purpose strings and notification texts
- ⬜ Every region has priority, surface level with reason, governing DD and Built-from (CMP-NN or new with reason); every slot cites a copy key or AST and TOK ids
- ⬜ Delight moment traced to DD, with haptic and `reduced-motion` behaviour
- ⬜ Direction check cites the governing DDs, every anti-goal and the interaction rules used; verdict "on direction"
- ⬜ Scales use PRD §8 words; every "per §X" points to text that says it
- ⬜ No sizes, hex, coordinates or layout values anywhere in this file (they live in 02-design-direction and Figma); no feature beyond the PRD

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
