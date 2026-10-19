# Spec Conventions — ios-* skill set

Version 1.6 · Shared rules for the spec skills: `ios-spec` (entry point), `ios-prd`, `ios-design-direction`, `ios-screens`, `ios-wireframe`, `ios-flow`, `ios-logic`, `ios-roadmap`, `ios-trace`, plus `ios-onboarding` for the onboarding screens.

Every skill reads this file before running. When this file and a SKILL.md disagree, this file wins.

---

## 1. Scope

- Platform: **iOS, SwiftUI**. iPhone is always the base target; watchOS, widgets and app extensions are optional targets declared in `01-prd.md` (see 4.2 and 5.3). The minimum iOS version is fixed by an `NFR` in `01-prd.md`.
- Language: every spec file is written in **English**. Quoted user-facing copy stays in the product's UI language and is marked as UI copy.
- `ios-roadmap` output must be usable as input to `/q-plan`.

## 2. Layout

```
spec/
├── 00-registry.md          ← ios-trace (generated, never edit by hand)
├── 00-matrix.md            ← ios-trace (generated, never edit by hand)
├── 00-change-requests.md   ← every skill (upstream change proposals, see 10.2)
├── 00-market.md            ← ios-prd step A (optional: market research + business)
├── references/             ← research material, not spec files (ios-trace skips it)
│   ├── visual-research/    ←   pinterest-scout batches (mandatory, see 13)
│   │   ├── bN-direction-<slug>/ ← ios-design-direction (style cards)
│   │   └── bN-pattern-<slug>/   ← ios-screens (functional cards)
│   └── figma/<slug>/       ←   figma-layout-scout design-vs-code reports (optional)
├── 01-prd.md               ← ios-prd step B
├── 02-design-direction.md  ← ios-design-direction
├── 03-screens/             ← ios-screens
│   ├── _inventory.md       ←   screen inventory (internal gate)
│   └── SCR-01-<slug>.md …
├── 04-wireframes/          ← ios-wireframe
│   ├── WF-SCR-01-<slug>.md …  ←   same number and slug as its screen file
│   └── _assets.md          ←   image assets AST-NN (aspect, size, prompt — see 15)
├── 05-flows.md             ← ios-flow
├── 06-logic/               ← ios-logic
│   ├── FR-<group>.md …
│   └── data-model.md
└── 07-roadmap.md           ← ios-roadmap
```

- Each skill **writes only** to its own location (and `00-change-requests.md`). It may **read** every upstream file.
- File slugs: lowercase ASCII, words joined by `-`. Example: `SCR-03-mood-checkin.md`.
- `00-market.md` and `01-prd.md` are both layer 1. `00-market.md` is optional (see 5.2).
- `references/` holds research material only. It never defines IDs and is never cited as evidence for `MKT`.

## 3. ID system

### 3.1 Prefixes

| Prefix | Meaning | Format | Example | Defined in |
|---|---|---|---|---|
| `MKT` | Market / competitor insight | `MKT-NN` | `MKT-04` | 00-market |
| `KPI` | Business metric | `KPI-NN` | `KPI-02` | 00-market |
| `PER` | Persona | `PER-NN` | `PER-01` | 01-prd |
| `F` | Feature | `F-NN` | `F-07` | 01-prd |
| `NFR` | Non-functional requirement | `NFR-NN` | `NFR-02` | 01-prd |
| `DD` | Design principle | `DD-NN` | `DD-03` | 02-design-direction |
| `TOK` | Design token | `TOK-NN` | `TOK-12` | 02-design-direction |
| `SCR` | Screen (or surface: watch, widget, extension) | `SCR-NN` | `SCR-05` | 03-screens |
| `SCR.B` | Functional block inside a screen | `SCR-NN.BNN` | `SCR-05.B02` | 03-screens |
| `WF` | Wireframe of a screen | `WF-SCR-NN` | `WF-SCR-05` | 04-wireframes |
| `WF.S` | Wireframe state | `WF-SCR-NN.S-<state>` | `WF-SCR-05.S-empty` | 04-wireframes |
| `AST` | Image asset (aspect, size, prompt) | `AST-NN` | `AST-04` | 04-wireframes/_assets |
| `FL` | User flow | `FL-NN` | `FL-02` | 05-flows |
| `FL.E` | Edge between two screens | `FL-NN.ENN` | `FL-02.E04` | 05-flows |
| `FR` | Functional requirement | `FR-NNN` | `FR-018` | 06-logic |
| `FR.AC` | Acceptance criterion | `FR-NNN.ACN` | `FR-018.AC2` | 06-logic |
| `DM` | Data entity | `DM-NN` | `DM-03` | 06-logic |
| `PH` | Phase | `PH-NN` | `PH-09` | 07-roadmap |
| `PH.T` | Task inside a phase | `PH-NN.TNN` | `PH-09.T03` | 07-roadmap |
| `CR` | Upstream change request | `CR-NN` | `CR-03` | 00-change-requests |

`N` is a digit, always zero-padded (`F-07`, never `F-7`). `FR` uses 3 digits, every other type 2.

### 3.2 Allowed wireframe states

`S-default`, `S-empty`, `S-loading`, `S-error`, `S-success`, `S-offline`, `S-permission`, `S-placeholder` (widget placeholder / redacted content).
Need another state? Add it to this list first (bump the convention version); never invent one ad hoc.

### 3.3 Canonical regex (used by ios-trace)

```
\b(?:MKT|KPI|PER|F|NFR|DD|TOK|SCR|WF-SCR|AST|FL|FR|DM|PH|CR)-\d{2,3}(?:\.(?:B\d{2}|E\d{2}|T\d{2}|AC\d+|S-[a-z]+))?\b
```

## 4. Definitions and references

**Define** an ID exactly once across `spec/`, with a heading of the form `ID · Title` (the `·` is mandatory), followed by field lines:

```markdown
### F-07 · Log a mood in 3 seconds
Trace: MKT-02, PER-01
Priority: Must
Release: MVP
Status: active
```

- Field lines sit **directly under the heading**, each starting at column 0, as `Name: value`.
- Sub-items (`SCR-NN.BNN`, `FL-NN.ENN`, `FR-NNN.ACN`, `PH-NN.TNN`, `WF-SCR-NN.S-…`) use a heading one level below their parent, same pattern.

**Reference** an ID by writing the ID only, never by copying its content. Example: "This block serves `F-07` and follows `DD-02`."

### 4.1 Fields

| Field | Used by | Values |
|---|---|---|
| `Trace:` | every item except `MKT`, `CR`, `PH` | comma-separated upstream IDs |
| `Status:` | every item | `active` (default) or `deprecated` |
| `Source:` | `MKT` (required) | a link you actually opened |
| `Collected:` | `MKT` (required) | `YYYY-MM-DD` — date the source was read |
| `Priority:` | `F` (required) | `Must`, `Should`, `Could`, `Won't` |
| `Release:` | `F` (required unless `Won't`), `PH` (required) | `MVP`, `v1.1`, `v1.2`, `v2` … (`Won't` features: `none`) |
| `Target:` | `F` | targets from `01-prd` frontmatter, comma-separated; default `iphone` |
| `KPI:` | `F` (optional) | `KPI-NN` that measures the feature |
| `Kind:` | `SCR` | `main` (default), `home`, `splash` or `onboarding` — all but `main` only on `Surface: iphone`; order in section 12 |
| spec line `<aspect> · <size> · SCR-NN` | `AST` (required, the first line under the heading, no fields) | aspect (1:1 · 3:4 · 4:3 · 2:3 · 3:2 · 16:9 · 9:16 · 9:19.5), size in pt with the @3x px (`120 pt (@3x 360 px)`), the SCR the image sits on; then the copy-ready fenced blocks ```` ```prompt ```` and ```` ```negative ```` |
| `Surface:` | `SCR` | `iphone` (default), `watch`, `widget`, `extension:<type>`; must be a declared target |
| `Static:` | `SCR.B` | `true` when the block only shows static content and needs no logic |
| `From:` / `To:` | `FL.E` (required) | `SCR-NN`, or `From: ENTRY:<name>` for an entry point |
| `Nav:` | `FL.E` (required) | `push`, `sheet`, `fullScreenCover`, `tab`, `replace`, `pop`, `dismiss`, `open-app` (widget / extension / watch hands off to the iPhone app) |
| `Depends:` | `PH` | `PH-NN` list that must finish first |
| `QPlan:` | `PH` | suggested `/q-plan` level: `L1`–`L4` |
| `Raised-by:` / `Affects:` | `CR` (required) | skill name / affected IDs |

Valid `ENTRY:` names: `first-launch`, `launch`, `notification`, `widget`, `deeplink`, `shortcut`, `live-activity`, `watch-launch`, `extension`.

### 4.2 Frontmatter keys owned by `01-prd.md`

| Key | Values | Meaning |
|---|---|---|
| `market:` | `researched` (default) or `skipped` | whether `00-market.md` exists for this project |
| `targets:` | `iphone[, watch][, widget][, extension:<type>…]` | `iphone` is mandatory. Extension types: `share`, `action`, `notification`, `intents`, `keyboard`, `safari`. Live Activities belong to `widget` |

## 5. Traceability rules

### 5.1 What each type must point to

| Item | `Trace:` must contain at least one |
|---|---|
| `MKT` | — (root; `Source:` + `Collected:` required) |
| `KPI` | `MKT` |
| `PER` | `MKT` (none when `market: skipped`) |
| `F` | `MKT` or `PER` (`PER` when `market: skipped`) |
| `NFR` | `F`, `PER` or `MKT` (`F` or `PER` when `market: skipped`) |
| `DD` | `PER` or `NFR` |
| `TOK` | `DD` |
| `SCR` | `F` or `NFR` |
| `SCR.B` | `F` or `NFR` |
| `WF-SCR` | `SCR` **and** `DD` |
| `AST` | `SCR` (from its spec line) |
| `WF.S` | — (belongs to its `WF-SCR`) |
| `FL` | `F` |
| `FL.E` | — (uses `From:` / `To:` instead of `Trace:`) |
| `FR` | `SCR.B` or `FL.E` |
| `FR.AC` | — (belongs to its `FR`) |
| `DM` | `FR` |
| `PH` | — (uses `Depends:`) |
| `PH.T` | `FR`, `SCR`, `DM`, `TOK` or `NFR` |
| `CR` | — (uses `Affects:`) |

### 5.2 Market research is optional

`ios-prd` asks whether to run market research.

- **Researched** — `00-market.md` exists, `01-prd.md` has `market: researched`. Personas and features trace to `MKT`.
- **Skipped** — no `00-market.md`, `01-prd.md` has `market: skipped`. Personas need no trace, features trace to `PER`, every competitor or market claim in the PRD is an `Assumption:`, and `ios-design-direction` builds visual positioning from competitors the user names (marked `Assumption:`).

### 5.3 Targets

`iphone` is always built. Each optional target declared in `01-prd` `targets:` must have at least one `F` with that `Target:`, at least one `SCR` with that `Surface:`, and roadmap tasks. Widget and extension surfaces are entered by the system, so they count as flow roots; watch surfaces are reached from `ENTRY:watch-launch`.

### 5.4 Checks ios-trace runs

| Check | Level |
|---|---|
| `01-prd` `market:` matches whether `00-market.md` exists | Error |
| `02-design-direction.md` and every `03-screens/SCR-*.md` cite ≥1 `references/visual-research/<batch>/` that exists, whose `SELECTION.md` has a `KEEP` row and whose `ANALYSIS.md` has `## GROUPING` ending in `Verdict:` | Error |
| Every `SCR-*.md` and `WF-SCR-*.md` has `## Direction check` citing ≥1 `DD`, and lists `02-design-direction` in `built_from` | Error |
| `targets:` includes `iphone`; every value is a known target | Error |
| Every optional target has an `F` (`Target:`) and an `SCR` (`Surface:`) | Error |
| `SCR` `Surface:` and `F` `Target:` only use declared targets | Error |
| Every `F` has `Release:`; every `Must` ships in `MVP` | Error |
| Every Must/Should `F` has ≥1 `SCR` or `SCR.B` pointing to it (before screen files exist: listed in `_inventory.md`) | Error |
| iPhone order: optional splash = `SCR-01`, then 7–13 consecutive onboarding screens, then exactly one `Kind: home`, then every other main screen | Error |
| Wireframe file named `WF-SCR-NN-<slug>.md` with the same slug as `SCR-NN-<slug>.md` | Error |
| Every wireframe image slot cites an `AST` and a known surface code (`surface: <code>`); every `AST` has its spec line (valid aspect, pt and @3x size, a real SCR) and its ```` ```prompt ```` and ```` ```negative ```` blocks; every hex in `_assets.md` is in the design direction's `### Imagery palette`; every prompt names the palette `Ground` hex, states its coverage (a percentage or the cropping edges) and never asks for transparency in words | Error |
| `02-design-direction.md` has the four foundation tables; every colour row has light and dark hex and passes its contrast minimum against its ground in both modes; every `color.*` `TOK` has a row; type rows use Dynamic Type styles; spacing is even and ascending; layout metrics include margin, section gap, card padding, control height and a touch target ≥ 44 pt; Imagery palette hex come from the Color palette | Error |
| `### Direction brief` lists every `DD`; every `## Direction check` has a `Vocabulary: PRD §8` line | Error |
| Onboarding wireframe without an image slot | Warning |
| Every `SCR` has exactly 1 `WF-SCR` | Error |
| Every `SCR` appears in ≥1 `FL.E` | Error |
| Every `SCR` is reachable from an `ENTRY:` (or is a widget / extension root) | Error |
| `SCR` entered by `fullScreenCover`/`replace` with no outgoing edge (dead end) | Error |
| Every `SCR.B` has ≥1 `FR` (except `Static: true` blocks) | Error |
| Every `FR` has ≥1 `PH.T` | Error |
| Roadmap has ≥15 `PH`; `Depends:` only points to lower-numbered phases; every `PH` has `Release:` and phases are ordered by release | Error |
| `MKT` without `Source:` or `Collected:` | Error |
| Missing required field or `Trace:` of the wrong type (orphan) | Error |
| ID defined twice | Error |
| ID referenced but never defined | Error |
| ID in the previous registry has vanished | Error |
| File missing a required heading of its template | Error |
| `## Self-check` still holds ❌ or ⬜ (unchecked) | Error |
| Wireframe contains color codes, px/pt, coordinates or box-drawing characters | Error |
| `KPI` not measured by any `F` | Warning |
| MVP `F` whose tasks only sit in later-release phases | Warning |
| Optional target with no roadmap task | Warning |
| `DD` / `TOK` not referenced by any `WF-SCR` | Warning |
| ID referencing a `deprecated` item | Warning |
| One ID traced unusually often (suspected token tracing) | Warning |
| Vague word from 10.7 | Warning |
| Open `CR` affecting an `approved` file (and `gate` on a file an open CR affects) | Error |
| File whose `built_from` is older than the upstream's current version (stale) | Warning |

### 5.5 Required `##` headings per file

| File | Headings (exact text) |
|---|---|
| `00-market.md` | `1. Competitors`, `2. Market insights`, `3. Business model`, `4. Business metrics`, `Open questions`, `Self-check`, `Changelog` |
| `01-prd.md` | `1. Overview`, `2. Target platforms`, `3. Personas`, `4. Features`, `5. Non-functional requirements`, `6. Release plan`, `7. Out of scope`, `8. Value vocabulary`, `Open questions`, `Self-check`, `Changelog` |
| `02-design-direction.md` | `1. Brand spirit`, `2. Visual positioning`, `3. Design principles`, `4. Design tokens`, `5. Motion and feedback`, `6. Accessibility`, `Open questions`, `Self-check`, `Changelog` (+ `7. Platform targets` when an optional target is declared) |
| `03-screens/_inventory.md` | `Splash and onboarding`, `Screen inventory`, `F → SCR matrix`, `Features without screens`, `Self-check`, `Changelog` (+ `Other targets` when an optional target is declared) |
| `03-screens/SCR-*.md` | `Goal`, `Usage context`, `Functional blocks`, `Implementation options`, `Delight moments`, `Edge cases`, `Direction check`, `Self-check`, `Changelog` |
| `04-wireframes/WF-SCR-*.md` | `References`, `Layout regions`, `Content slots`, `Interactions`, `States`, `Adaptivity`, `Direction check`, `Self-check`, `Changelog` |
| `05-flows.md` | `1. Entry points`, `2. Navigation structure`, `3. Flows`, `4. Overall map`, `Self-check`, `Changelog` |
| `06-logic/FR-*.md` | `Requirements`, `Self-check`, `Changelog` |
| `06-logic/data-model.md` | `Entities`, `Storage`, `Self-check`, `Changelog` |
| `07-roadmap.md` | `1. Overview`, `2. Dependency graph`, `3. Phases`, `4. Risks`, `Self-check`, `Changelog` |
| `04-wireframes/_assets.md` | `Changelog` (each `## AST-NN · <name>` is its own section) |
| `00-change-requests.md` | `Change requests` |

## 6. Frontmatter of every spec file

```yaml
---
spec: 03-screens/SCR-05-mood-history
version: 1.0
status: draft
built_from:
  - 01-prd@1.2
  - 02-design-direction@1.0
updated: 2026-10-17
---
```

- `spec` is the path relative to `spec/`, without `.md`.
- `status`: `draft`, `review`, `approved` or `stale`.
- `built_from` records the upstream versions at the time of writing. ios-trace compares them with current versions to detect drift and reports it in `00-registry.md`.
- `stale` is only written by ios-trace's `mark-stale` command, after the user agrees. Never set it by hand.

## 7. Approval gate (after each step)

1. The skill finishes → sets `status: review`, runs ios-trace, presents: summary, number of new IDs, check results for its layer, open questions.
2. The user approves → `status: approved` (the user edits it, or tells the agent to change exactly that line).
3. A downstream skill **refuses to run** while an upstream file is not `approved` (ios-trace `gate`), and names the blocking file. `gate 00-market` passes when `01-prd` says `market: skipped`.
4. **No approval over an open CR.** While a `CR` is `open`, no file it affects may be `approved`, and `gate` fails on it. The user accepts or rejects the CR first; an accepted CR is applied upstream, then downstream.

## 8. Change and propagation

- Fix the upstream layer first, then the downstream one. Never patch a downstream layer to paper over an upstream gap.
- Every edit to an `approved` file: bump `version` (minor edit +0.1, structural change +1.0), set it back to `review`, and add a row to `## Changelog` at the end of the file listing the affected IDs.
- **Never** reuse or renumber an ID. A dropped item gets `Status: deprecated` and stays in place.

## 9. Writing rules

- Each layer only adds new information; it never restates an upstream layer.
- Separate **sourced facts** (`Source:`) from **assumptions** (lines starting with `Assumption:`).
- No concrete values (color codes, font sizes, coordinates) outside `02-design-direction.md`. Downstream layers call tokens by ID.
- `02-design-direction.md` therefore holds **every** value the app is built from: `## 4. Design tokens` opens with `### Color palette` (light and dark hex, the ground each sits on, the contrast minimum), `### Type scale` (Dynamic Type styles), `### Spacing scale` (4-pt grid) and `### Layout metrics` (screen margin, section gap, card padding, control height, touch target ≥ 44 pt, radii). A value left "for later" is a gap, not flexibility.
- `04-wireframes/` also follows the forbidden list in the `ios-wireframe` skill.

## 10. Staying on course

### 10.1 Mandatory stops

The agent must **stop and ask** the user when:

- An upstream layer contradicts itself, or lacks the information needed to write this layer.
- A single file would need more than 3 `Assumption:` lines.
- It wants to add something that cannot be traced upstream.
- A check fails and cannot be fixed within this layer.

### 10.2 Upstream change requests (CR)

When an upstream layer is missing something or wrong, the agent **does not edit the upstream layer and does not add it on its own**. It adds an item to `spec/00-change-requests.md` (create it from the ios-trace template if missing):

```markdown
### CR-03 · Missing data export feature
Raised-by: ios-screens
Affects: F-04, PER-02
Status: open

Proposal: <concrete proposal>
```

CR `Status`: `open`, `accepted`, `rejected`. Only the user changes it. When `accepted`: re-run the affected layer's skill and bump `version`; ios-trace will flag downstream layers as stale.

### 10.3 ID rules while working

- **Never invent IDs.** Every referenced ID must exist in `00-registry.md`.
- **New IDs** come from ios-trace `next-id` (highest number of that type, including `deprecated` and the previous registry, + 1).
- **Edit in place.** When updating a file, edit item by item; never rewrite the whole file from scratch.
- **No token tracing.** Every `Trace:` line must answer "how does this item serve that ID".

### 10.4 No self-approval

The agent may only set `status: draft` or `status: review`. Only the user decides `approved`.

### 10.5 Read selectively and re-anchor

- Read `00-registry.md` first, use `context <ID>` to learn which items to read, then read only those. Never load all of `spec/` when it is not needed.
- When writing many files of one kind (screens, wireframes…): **one file at a time**. Before each file, re-read the skill's goal and forbidden list.

### 10.6 Self-check

Every spec file ends with `## Self-check` (before `## Changelog`), listing each criterion from the SKILL.md (the template ships them as ⬜), turned into ✅ or ❌. A file holding ❌ cannot move to `review`.

### 10.7 No vague claims

Do not use these words without concrete evidence: *user-friendly, clean, modern, intuitive, seamless, sleek, beautiful, delightful, smooth, optimal, easy to use*.
Every claim comes with at least one of: a source ID, a number, or a "do / don't" example.

### 10.8 Cite only what exists

Never attribute a rule, value or decision to a section, ID or file that does not contain it ("per §7", "NFR-03 requires…"). If a needed rule is missing upstream, or two upstream items contradict each other, write a `CR` — never invent the rule downstream to close the gap. Examples and sample copy may only rely on data the same release actually collects.

### 10.9 One vocabulary

Every user-facing scale (mood, energy, rating, levels…) is defined once in `01-prd.md` `## 8. Value vocabulary`: its words, their count and order, the stored value of each, and the "no value" case. Every later file uses exactly those words; each `## Direction check` confirms it with a `Vocabulary: PRD §8` line.

## 11. ios-trace commands

Every skill ships an identical copy at `scripts/trace.py` (next to its SKILL.md). Run it from the project root (where `spec/` lives); Python 3.8+, nothing to install. Below, `trace.py` is short for `python3 <running skill's directory>/scripts/trace.py`.

| Command | What it does |
|---|---|
| `python3 trace.py scan` | Scan `spec/`, write `00-registry.md` and `00-matrix.md`, print errors/warnings. Exit code 1 on errors |
| `python3 trace.py scan --layer 03` | Same, but only report errors for layers ≤ 03 (use while later layers are unwritten) |
| `python3 trace.py gate 01-prd 02-design-direction` | Check those files are `approved`, not stale, and not affected by an open `CR` |
| `python3 trace.py next-id F` | Next ID. Use `SCR-05.B`, `FL-02.E`, `FR-018.AC`, `PH-09.T` for sub-items |
| `python3 trace.py context SCR-05` | List related IDs (up and down) with file and line |
| `python3 trace.py mark-stale` | Write `status: stale` into the frontmatter of drifted files |

## 12. Screen order: splash → onboarding → home → inner screens

The first-run path decides what users believe about the app, when permissions are requested and which personalisation the main screens use, so it is designed first and numbered first.

- **Splash (optional, `SCR-01`).** Only with a real job (route the user, load what the first screen needs) and a written reason; never a brand interlude. The launch screen is **not** an SCR and not a splash: it is a static, text-free image of the first screen.
- **Onboarding (7–13 screens, consecutive after the splash).** Designed with the `ios-onboarding` skill: a researched philosophy, a personalization map (every question changes something later), an interactive first-value step, permission priming only where needed, honest progress, skippable, and — when the PRD monetizes — a soft paywall after first value.
- **Home (exactly one `Kind: home`).** Numbered right after the last onboarding screen; the onboarding hands over to it.
- **Inner screens** follow home in ID order; watch, widget and extension surfaces come after every iPhone screen.
- Steps 3 and 4 write and wireframe in this order, and show the user the splash + onboarding set before the rest.

## 13. Visual research (mandatory in steps 2 and 3)

`ios-design-direction` starts by invoking the `pinterest-scout` skill for style; `ios-screens` analyses functional patterns for **every** screen (re-using step-2 keeps first, running `bN-pattern-<slug>` batches for the rest). There is no opt-out: when the Kimi WebBridge daemon is needed and is down, the step stops and asks the user to start it.

- **Home:** `spec/references/visual-research/bN-<slug>/` (one folder per batch: `bN-direction-<slug>` for step 2, `bN-pattern-<slug>` for step 3). Each batch keeps `SEARCH-BRIEF.md` (or a link to the shared brief), `SELECTION.md` (one row per image: KEEP / MAYBE / DROP + reason, `pin_url`, collected date), `ANALYSIS.md` (one card per keep — a style card in direction batches, a functional card in pattern batches — + `## GROUPING` with a closing `Verdict:` line) and `images/*_keep.jpg` / `*_maybe.jpg`.
- **Cite form:** `informed-by: references/visual-research/bN-<slug>/ANALYSIS.md#Gx` (group `Gx` of the GROUPING section). A bare pin URL is not a cite.
- **Fences:**
  1. Pixels inform steps 2 (style) and 3 (functional patterns) only. From step 4 on, agents read the cards' text and the `DD` / `TOK` IDs, never the images.
  2. An image is never a source of behavior: it never creates, removes or reprioritises an `F`, `SCR.B` or `FR`. It informs how the app reads, not what it does.
  3. A reference is not an asset. Downloaded pins are study material and never ship in the app.
  4. Inspiration is not evidence. Pins never become `MKT`; every pin row carries its `pin_url` and collected date.
  5. Principles, not pixels. Style cards become principles (`DD`) and token roles (`TOK`); functional cards become implementation options in screen files. No value or layout is copied from an image.
  6. The direction wins. A pattern that contradicts a `DD` or an anti-goal of the chosen direction is rejected, however good it looks.

## 14. Staying on direction

The approved `02-design-direction.md` is the yardstick for every screen and wireframe. Drift is caught file by file, not at the end.

- **Direction brief.** `02-design-direction.md` carries a `### Direction brief` under `## 2. Visual positioning`: the chosen direction in one line, the Identity Statement signatures, every `DD` with its arbitration sentence, the anti-goals and the `TOK` names. It is what an agent re-reads before each file.
- **Direction check.** Every `SCR-*.md` and `WF-SCR-*.md` ends with `## Direction check` (before `## Self-check`): the governing `DD`s and how the file honours each, every anti-goal and how the file stays inside it, the signature motifs used, and a verdict. ios-trace fails a file whose check cites no `DD` or whose `built_from` lacks `02-design-direction`.
- **Subagents.** When screens or wireframes are written by subagents, each brief includes the full Direction brief plus the file's governing `DD`s, and the subagent fills the Direction check. The orchestrating agent re-checks every returned file against the brief (for wireframes through `mobile-ui-master` `mode=review target=lowfi`) before accepting it; a drifting file is redone, never patched over.
- **Direction changes.** Editing `02-design-direction.md` bumps its version; ios-trace then flags every screen and wireframe built from the old version as stale.

## 15. Imagery and assets

Images are designed, sized and placed — never left to "the drawing agent".

- **Palette and style first.** `02-design-direction.md` holds `### Imagery palette` under `## 4. Design tokens` with hex values the user has confirmed, and the imagery style (treatment, illustration style, recurring character, if any). These are the only hex values an asset prompt may use. The palette names `Ground`, the screen background the images sit on.
- **Style and taste.** The imagery uses one style from the `generating-oneshot-image-prompts` style library, with a character sheet and visual metaphors fixed in the design direction. Every prompt passes that skill's taste gate: a subject that acts, the screen's metaphor, three depth layers, a lead colour, and variation from the previous image. Pure geometry (dots, rings, bars) is drawn natively, never generated.
- **Need per screen.** Each screen file states its image need (none, or a role with a reason and a visual metaphor). Onboarding screens also name a layout pattern from `ios-onboarding` `visual-patterns.md`; onboarding archetypes that carry a hero image get one.
- **Surfaces.** Where a picture sits, its concept, composition, native layers and checks are decided with the `ios-app-imagery` skill; its `surfaces.md` defines the surface codes (`onb-hero`, `upsell-banner`, `empty-state`, …). Geometry and loading states are native; a picture needs a one-line meaning.
- **Slots.** A wireframe image slot names role, placement, aspect, its `AST-NN`, its surface code (`surface: <code>`), the concept, the layout pattern, the coverage, the zone kept free for text and controls, the native layers laid over the picture (text, chips, bubbles, cards — never painted in), and alt text or `decorative`. A composite picture is split: one `AST` per generated layer. Sizes, pixel values and hex never appear in wireframe files.
- **One lean file, one image per asset.** `04-wireframes/_assets.md` keeps the frontmatter and title, then one `## AST-NN · <name>` per image, in order: the spec line `<aspect> · <size> · SCR-NN`, a ```` ```prompt ```` block and a ```` ```negative ```` block, each holding only the text the user pastes into the generator; a `## Changelog` closes the file. Each asset is generated once — no light/dark pair — so the image works on both appearances once its ground is removed.
- **Explicit colour in every prompt.** Each prompt is self-contained: the same style block in every prompt, every colour as a palette hex, and a solid `Ground` hex as the background, so the image matches the project and the screen behind it. A prompt never asks for transparency in words ("transparent", "alpha", "checkerboard") — models paint a checkerboard; transparency is a generator setting, or the ground is removed afterwards. Each prompt states its **coverage** — how much of the frame the art fills, as a percentage, or which edges crop it — so the image fills its slot instead of sitting shrunk in an empty margin. Prompts are written with the `generating-oneshot-image-prompts` skill in Series mode; no text inside images; the first asset is the style anchor the others reference.
- **Delivery.** PNG for flat art (HEIC/JPEG only for photographs), generated at ≥ @3x and exported @2x/@3x from the spec line.
- **Accessibility.** Meaningful images get alt text; decorative images are hidden from VoiceOver; no text is baked into an image (WCAG 1.4.5); colours are chosen so the single image reads on both light and dark screens.

