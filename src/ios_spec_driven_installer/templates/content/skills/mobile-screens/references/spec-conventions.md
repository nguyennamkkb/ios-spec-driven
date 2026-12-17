# Spec Conventions — mobile-* skill set

Version 1.13 · Shared rules for the spec skills: `mobile-spec` (entry point), `mobile-prd`, `mobile-design-direction`, `mobile-wireframe`, `mobile-screens`, `mobile-flow`, `mobile-logic`, `mobile-roadmap`, `mobile-trace`, plus `mobile-onboarding` for the onboarding screens. Step 3 is `mobile-wireframe` (the semantic document of every screen, before Figma); step 4 is `mobile-screens` (drawing those screens in Figma and syncing node ids back).

Every skill reads this file before running. When this file and a SKILL.md disagree, this file wins.

---

## 1. Scope

- Platforms: declared by `platforms:` in `01-prd.md` (default `ios`; 4.2). The spec describes behaviour in the neutral words of `glossary.md`; what each word becomes on a platform, and the values that differ, live in `profiles/<platform>.md`. `phone` is always the base target; `wearable`, `widget` and `extension:<kind>` are optional targets declared in `01-prd.md` (see 4.2 and 5.3). The minimum operating-system version is fixed by an `NFR` in `01-prd.md`.
- Vocabulary: every term of kinds `target`, `ext-kind`, `entry`, `nav` and `role`, and every unit, is the one in `glossary.md`. A legacy spelling listed there is still read and reported as `[deprecated]`; a spelling that is not listed is an error. A platform-only name (framework, API, product feature) never appears in a spec file — it belongs to the profile and to the architect skill of that platform.
- Language: every spec file is written in **English**. Quoted user-facing copy stays in the product's UI language and is marked as UI copy.
- `mobile-roadmap` output must be usable as input to `/q-plan`.

## 2. Layout

```
spec/
├── 00-registry.md          ← mobile-trace (generated, never edit by hand)
├── 00-matrix.md            ← mobile-trace (generated, never edit by hand)
├── 00-change-requests.md   ← every skill (upstream change proposals, see 10.2)
├── 00-figma-todo.md        ← mobile-design-direction, mobile-wireframe, mobile-screens, mobile-flow, mobile-logic (what Figma still has to draw, see 13.5)
├── 00-market.md            ← mobile-prd step A (optional: market research + business)
├── references/             ← reference material, not spec files (mobile-trace skips it)
│   └── figma/<slug>/       ←   figma-layout-scout design-vs-code reports (optional)
├── 01-prd.md               ← mobile-prd step B
├── 02-design-direction.md  ← mobile-design-direction (read from the Figma file, see 13)
├── 02-components.md        ← mobile-design-direction (component catalogue CMP)
├── 03-wireframes/          ← mobile-wireframe (one semantic document per screen)
│   ├── _inventory.md       ←   screen inventory, feedback surfaces FBK, tips TIP (internal gate)
│   └── WF-SCR-01-<slug>.md …  ←   defines SCR-01, its blocks, its states WF.S, copy and Figma index
└── 04-screens/             ← mobile-screens (Figma production; screens live in the Figma file)
    └── _assets.md          ←   image assets AST-NN (aspect, size, prompt — see 15)
├── 05-flows.md             ← mobile-flow
├── 06-logic/               ← mobile-logic
│   ├── FR-<group>.md …
│   └── data-model.md
└── 07-roadmap.md           ← mobile-roadmap
```

- Each skill **writes only** to its own location (and `00-change-requests.md`). It may **read** every upstream file.
- File slugs: lowercase ASCII, words joined by `-`, taken from the screen's `Name:`. Example: `WF-SCR-03-mood-checkin.md`.
- `00-market.md` and `01-prd.md` are both layer 1. `00-market.md` is optional (see 5.2).
- `references/` holds reference material only. It never defines IDs and is never cited as evidence for `MKT`.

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
| `CMP` | Figma component (set) | `CMP-NN` | `CMP-05` | 02-components |
| `SCR` | Screen (or surface: watch, widget, extension) | `SCR-NN` | `SCR-05` | 03-wireframes |
| `SCR.B` | Functional block inside a screen | `SCR-NN.BNN` | `SCR-05.B02` | 03-wireframes |
| `FBK` | Feedback surface (toast, banner, dialog, popover, system alert) | `FBK-NN` | `FBK-03` | 03-wireframes/_inventory |
| `TIP` | First-visit tip | `TIP-NN` | `TIP-02` | 03-wireframes/_inventory |
| `WF` | Wireframe document of a screen (step 3, semantic; drawn in step 4) | `WF-SCR-NN` | `WF-SCR-05` | 03-wireframes |
| `WF.S` | State of a wireframe document | `WF-SCR-NN.S-<state>` | `WF-SCR-05.S-empty` | 03-wireframes |
| `AST` | Image asset (aspect, size, prompt) | `AST-NN` | `AST-04` | 04-screens/_assets |
| `FL` | User flow | `FL-NN` | `FL-02` | 05-flows |
| `FL.E` | Edge between two screens | `FL-NN.ENN` | `FL-02.E04` | 05-flows |
| `FR` | Functional requirement | `FR-NNN` | `FR-018` | 06-logic |
| `FR.AC` | Acceptance criterion | `FR-NNN.ACN` | `FR-018.AC2` | 06-logic |
| `DM` | Data entity | `DM-NN` | `DM-03` | 06-logic |
| `PH` | Phase | `PH-NN` | `PH-09` | 07-roadmap |
| `PH.T` | Task inside a phase | `PH-NN.TNN` | `PH-09.T03` | 07-roadmap |
| `CR` | Upstream change request | `CR-NN` | `CR-03` | 00-change-requests |

`N` is a digit, always zero-padded (`F-07`, never `F-7`). `FR` uses 3 digits, every other type 2.

### 3.2 Allowed states

Shared list: `default`, `empty`, `loading`, `error`, `success`, `offline`, `permission`, `placeholder` (widget placeholder / redacted content — required on every widget screen), `locked` (a paid feature seen on the free plan).

**Each capability brings its own states.** A block's `Capability:` (4.1) and functional pattern decide which states the screen must declare — a state is never invented at drawing time:

| Capability / pattern on a block | States it brings (each its own `WF.S`) |
|---|---|
| `camera` | `permission` (first ask at the point of use) and `camera-access-off` (already denied), `camera-error` when the feed can fail, capture/processing states such as `capturing`, `camera-review` |
| `photo-library` | `permission` (denied path shows the way to settings or a fallback source) |
| `network` | `offline`, `error` (timeout / load failure with retry) |
| `storage` (save / persist) | `saving`, `saved` (or a `success` state), `save-error` (failed save with retry) |
| search (functional pattern) | `search-idle` or `default` with the query empty, `no-results` |
| list / grid / collection / feed (functional pattern) | `loading` (first load), `empty`, `error`; plus `loading-more` and `end-of-list` when the list paginates or scrolls without bound |

mobile-trace enforces the capability rows (camera, photo-library, storage, network) and the search/list patterns when the block text names them. A state outside the shared list and these families is declared in the screen's wireframe document first (its `WF.S` heading is the declaration).
**Largest text is a check, not a state.** It never has a `## States` row, a kept frame or a node id: in `mobile-screens` step 4 review (and on the step 2 proof screens, 13.6) a temporary clone of `Default` is set to the `largest-text` size, stress-tested and screenshotted, every problem is fixed in the component or the `Default` frame, the result is written in the wireframe document's Figma review line (the proof screen's Review column), and the clone and the `Stress / …` section `stress_test` leaves are deleted.
A state only one screen has (`heavy-day`, `stopped-early`…) is declared by its `WF.S` heading in that screen's wireframe document. States are lowercase words joined by `-`. Never invent a state at drawing time that the wireframe document does not declare.

### 3.3 Canonical regex (used by mobile-trace)

```
\b(?:MKT|KPI|PER|F|NFR|DD|TOK|CMP|SCR|FBK|TIP|WF-SCR|AST|FL|FR|DM|PH|CR)-\d{2,3}(?:\.(?:B\d{2}|E\d{2}|T\d{2}|AC\d+|S-[a-z]+(?:-[a-z]+)*))?\b
```

A Figma node id is written as Figma prints it, `<number>:<number>` (`12:345`); a variable id as `VariableID:<number>:<number>`.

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
| `Target:` | `F` | targets from `01-prd` frontmatter, comma-separated; default `phone` |
| `KPI:` | `F` (optional) | `KPI-NN` that measures the feature |
| `Kind:` | `SCR` | `main` (default), `home`, `splash` or `onboarding` — all but `main` only on `Surface: phone`; order in section 12 |
| `Name:` | `SCR` (required) | the screen's standard name, identical to its `_inventory.md` row (13.3) |
| `Figma:` | `SCR` (required once step 4 has drawn it), `CMP` (required), `TOK` colour (required) | `SCR`: the node id of its Figma section · `CMP`: the node id of the component set · `TOK`: the variable name and id (`color/bg/app · VariableID:12:3`) |
| `Evidence:` | `DD` (required) | ≥ 2 Figma node ids where the principle can be seen |
| `Access:` | `SCR.B` (when `01-prd` sells a paid plan) | `free`, `plus`, or `plus-locked — <what the free user sees and what a tap does>` |
| `Capability:` | `SCR.B` (when the block needs one) | a controlled capability name — `camera`, `photo-library`, `network`, `storage`, `notification:<kind>`, `background-sync` — or the permission / `permission-manifest` entry the block depends on; the name decides which states the block brings (3.2) |
| `Source:` | `AST` (required, before the spec line) | `figma <node id>` (exported from the file) or `generated` (made from the prompt) |
| spec line `<aspect> · <size> · SCR-NN` | `AST` (required, the line after `Source:`) | aspect — for `generated`: 1:1 · 3:4 · 4:3 · 2:3 · 3:2 · 16:9 · 9:16 · 9:19.5; for `figma`: the frame's own `W:H` —, size in px with its pixel size at 3× (`120 px (3× 360 px)`), the SCR the image sits on; a `generated` asset then carries the copy-ready fenced blocks ```` ```prompt ```` and ```` ```negative ```` |
| `Surface:` | `SCR` | `phone` (default), `wearable`, `widget`, `extension:<kind>`; must be a declared target |
| `Static:` | `SCR.B` | `true` when the block only shows static content and needs no logic |
| `From:` / `To:` | `FL.E` (required) | `SCR-NN`, or `From: ENTRY:<name>` for an entry point |
| `Nav:` | `FL.E` (required) | `push`, `modal`, `modal-full`, `tab`, `replace`, `pop`, `dismiss`, `open-app` (widget / extension / wearable hands off to the phone app) |
| `Progress:` | `PH`, `PH.T` | `pending`, `in-progress` or `done` — build progress only; `Status:` never records progress (it stays `active`/`deprecated`) |
| `Depends:` | `PH` | `PH-NN` list that must finish first |
| `QPlan:` | `PH` | suggested `/q-plan` level: `L1`–`L4` |
| `Raised-by:` / `Affects:` | `CR` (required) | skill name / affected IDs |

Valid `ENTRY:` names: `first-launch`, `launch`, `notification`, `widget`, `deeplink`, `shortcut`, `ongoing-activity`, `wearable-launch`, `extension`.

### 4.2 Frontmatter keys owned by `01-prd.md`

| Key | Values | Meaning |
|---|---|---|
| `market:` | `researched` (default) or `skipped` | whether `00-market.md` exists for this project |
| `monetization:` | `free` (default), `paid`, `freemium`, `subscription`, `iap`, `ads` | whether and how the product earns. A product that sells needs `## 10. Monetization` (plans, price, unlocked `F`, offer moment, funnel) |
| `platforms:` | list of profile ids, e.g. `ios`, `android`, `[ios, android]` (default `ios`) | which `profiles/<platform>.md` define the targets, extension kinds and parameters this spec may use; with two platforms every value must satisfy both. A platform without a profile is an error |
| `targets:` | `phone[, wearable][, widget][, extension:<kind>…]` | `phone` is mandatory. Extension kinds: `share`, `action`, `notification`, `quick-action`, `keyboard`, `web-extension`, limited to what the selected profiles support. An `ongoing-activity` belongs to `widget` |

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
| `CMP` | `DD` or `TOK` |
| `SCR` | `F` or `NFR` |
| `SCR.B` | `F` or `NFR` |
| `FBK` / `TIP` | `SCR` or `SCR.B` (the screen or block it appears on) |
| `WF-SCR` | `SCR` **and** `DD` |
| `AST` | `SCR` (from its spec line) |
| `WF.S` | — (belongs to its `WF-SCR`) |
| `FL` | `F` |
| `FL.E` | — (uses `From:` / `To:` instead of `Trace:`) |
| `FR` | `SCR.B` or `FL.E` |
| `FR.AC` | — (belongs to its `FR`) |
| `DM` | `FR` |
| `PH` | — (uses `Depends:`) |
| `PH.T` | `FR`, `SCR`, `DM`, `TOK`, `CMP` or `NFR` |
| `CR` | — (uses `Affects:`) |

**Coverage chain.** Nothing the spec promises may be left without logic or a way in: `F` → `SCR`/`SCR.B` → every `## States` row → its `WF.S` → an `FR` naming it, with `FR.AC`; every interaction that opens a screen → an `FL.E` → an `FR` when the edge carries data or crosses surfaces; every `FBK`/`TIP` → an `FR`; every `FR` → a `PH.T`. 5.4 lists the checks.

### 5.2 Market research is optional

`mobile-prd` asks whether to run market research.

- **Researched** — `00-market.md` exists, `01-prd.md` has `market: researched`. Personas and features trace to `MKT`.
- **Skipped** — no `00-market.md`, `01-prd.md` has `market: skipped`. Personas need no trace, features trace to `PER`, every competitor or market claim in the PRD is an `Assumption:`, and `mobile-design-direction` builds visual positioning from competitors the user names (marked `Assumption:`).

### 5.3 Targets

`phone` is always built. Each optional target declared in `01-prd` `targets:` must have at least one `F` with that `Target:`, at least one `SCR` with that `Surface:`, and roadmap tasks. Widget and extension surfaces are entered by the system, so they count as flow roots; wearable surfaces are reached from `ENTRY:wearable-launch`.

### 5.4 Checks mobile-trace runs

| Check | Level |
|---|---|
| `01-prd` `market:` matches whether `00-market.md` exists | Error |
| `01-prd` `## 9. Success criteria` has a row per release (every release used by an `F`) with a metric, a numeric target and a window | Error |
| `01-prd` `monetization:` is a known value; for `paid`, `freemium`, `subscription`, `iap`: `## 10. Monetization` has a plan table (each plan with price, unlocked `F`, offer moment) and a funnel with numeric targets for `paywall-view`, `purchase` (and `renewal` for `subscription`) | Error |
| An `SCR.B` with `Access: plus` or `plus-locked` while `monetization:` is `free` or `ads` | Error |
| A paid `SCR.B` whose `F` is in no plan's `Unlocks` | Warning |
| `02-design-direction.md` names its Figma file (`figma:`) and, when the direction was read from another product's file, its `reference:`; every `DD` has `Evidence:` with ≥ 2 node ids — in the product file, or in the reference file while the proof screens have not drawn the principle yet; every colour row and colour `TOK` names its Figma variable; every `CMP` has a node id | Error |
| `02-design-direction.md` has `### Direction proof` with ≥ 3 rows, each naming the `F` it serves, ≥ 1 `DD` it proves and a frame node id in every declared appearance, no id used twice (13.6) | Error |
| `DD` not shown on any proof screen | Warning |
| Every `SCR` has `Name:` equal to its inventory row; names are unique; every wireframe document has a `WF-SCR-NN.S-default` covering every declared appearance and no `largest-text` state (largest text is a step-4 check, 3.2); every `## Copy` key has the form `area.screen.element`; `Access:` uses an allowed value | Error |
| Capability states (3.2): a block declaring `camera` or `photo-library` needs `permission` or a `camera-*` state; `storage` needs a saving/saved state and `save-error` or `error`; `network` needs `offline` or `error`; a search block needs `no-results` or `empty`; a list/grid/collection block needs `loading`, `empty` and `error` | Error |
| `appearances:` in `02-design-direction.md` lists `dark` and/or `light`, once each; every `## States` row uses a declared appearance | Error |
| Once step 4 has drawn the screens: every `SCR` has `Figma:`; every `WF.S` has a frame named `SCR-NN · <Name> · <State> · <Dark\|Light>` and a node id for every declared appearance; every wireframe document's `## Figma index` has ≥ 1 row with a node id | Error |
| Every `WF-SCR-*.md` has `## Direction check` citing ≥1 `DD`, and lists `02-design-direction` in `built_from` | Error |
| `platforms:` names existing profiles; `targets:` includes `phone`; every value is a target of a selected profile | Error |
| Every optional target has an `F` (`Target:`) and an `SCR` (`Surface:`) | Error |
| `SCR` `Surface:` and `F` `Target:` only use declared targets | Error |
| Every `F` has `Release:`; every `Must` ships in `MVP` | Error |
| Every Must/Should `F` has ≥1 `SCR` or `SCR.B` pointing to it (before wireframe documents exist: listed in `_inventory.md`) | Error |
| Phone order, read from the `Order` column of the screen inventory: optional splash first, then 7–13 consecutive onboarding screens, then exactly one `Kind: home`, then every other main screen; the Order values as written must be unique and strictly increasing down the table | Error |
| Wireframe file named `03-wireframes/WF-SCR-NN-<slug>.md`, the slug taken from the screen's `Name:` | Error |
| Every wireframe image slot cites an `AST` and a known surface code (`surface: <code>`); every `AST` has `Source:` and its spec line (valid aspect, pt and @3x size, a real SCR); a `generated` `AST` also has its ```` ```prompt ```` and ```` ```negative ```` blocks, uses only hex from the design direction's `### Imagery palette`, names the palette `Ground` hex, states its coverage (a percentage or the cropping edges) and never asks for transparency in words | Error |
| `02-design-direction.md` has the four foundation tables; every colour row has light and dark hex and passes its contrast minimum against its ground in both modes; every colour `TOK` has a row; type rows use text roles; spacing is ascending; layout metrics include margin, section gap, card padding, control height and a touch target ≥ the profile's `min-touch-target`; Imagery palette hex come from the Color palette | Error |
| Spacing value that is odd (off the 4-pt grid) | Warning |
| `### Direction brief` lists every `DD`; every `## Direction check` has a `Vocabulary: PRD §8` line | Error |
| Onboarding wireframe without an image slot | Warning |
| Every `SCR` is defined in exactly 1 `WF-SCR` document | Error |
| Every `SCR` appears in ≥1 `FL.E` | Error |
| Every `SCR` is reachable from an `ENTRY:` (or is a widget / extension root) | Error |
| `SCR` entered by `modal-full`/`replace`, or by `modal` from another screen, with no outgoing edge (dead end) | Error |
| With `scan --figma <snapshot.json>`: every node id the spec claims (`Figma:`, `Node:`, Figma index, DD `Evidence:`, CMP `Figma:`, proof frames) exists in the snapshot; no `SCR/FBK/TIP` frame in the snapshot is unclaimed; no node id is claimed by two screens; a screen's frames sit in its own section | Error |
| A wireframe `## Interactions` row whose Result opens `SCR-NN` has an `FL.E` from its screen to `SCR-NN` | Error |
| `Must`/`Should` `F` with no `FL` | Warning |
| Every `SCR.B` has ≥1 `FR` (except `Static: true` blocks) | Error |
| Every `WF.S` other than `default`, every `FBK` and every `TIP` is named by ≥1 `FR` or `FR.AC` | Error |
| Every `FL.E` with `Nav: open-app`, from `ENTRY:` notification / widget / deeplink / shortcut / live-activity / extension, with a `Data:` payload or with a real `Condition:` has an `FR` tracing it | Error |
| Every `Must`/`Should` `F` reaches ≥1 `FR`; every `FR` has ≥1 `FR.AC` | Error |
| Every `FR` has a `Data:` line naming `DM` ids or `none`; every named `DM` exists; `Data: none` on an `FR` whose text persists something | Error / Warning |
| `06-logic/FR-*.md` has `## Logic diagram` and `data-model.md` has `## Diagram`, each holding a `mermaid` block that opens with `flowchart` / `graph` / `stateDiagram` / `erDiagram`, labels every node with an ID that exists, and shows every `FR` of the group plus the `WF.S`, `FL.E` and `DM` those `FR`s name (13.7) | Error |
| `DM` no `FR` names in `Data:` (which behaviour writes it?) | Warning |
| `FR` carrying more than one `WHEN`/`WHILE`/`IF`/`WHERE` clause (one behaviour per `FR`) | Warning |
| `NFR` named by no `FR` and without `Behaviour: none` | Warning |
| Every `FR` has ≥1 `PH.T` | Error |
| `SCR` with no `PH.T` (directly or through the `FR`s of its blocks) | Warning |
| Once the roadmap exists: `00-figma-todo.md` has no `open` row, and every status cell's first word is `open` or `done` (13.5) | Error |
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
| `CMP` with no roadmap task | Warning |
| `DD` / `TOK` not referenced by any `WF-SCR` | Warning |
| ID referencing a `deprecated` item | Warning |
| One ID traced unusually often (suspected token tracing) | Warning |
| Vague word from 10.7 | Warning |
| Open `CR` affecting an `approved` file (and `gate` on a file an open CR affects) | Error |
| File whose `built_from` is older than the upstream's current version (stale) | Warning |
| File whose `built_from` claims a version the upstream does not have | Error |
| Layer 6+ file built on an upstream file that is not `approved` | Error |

### 5.5 Required `##` headings per file

| File | Headings (exact text) |
|---|---|
| `00-market.md` | `1. Competitors`, `2. Market insights`, `3. Business model`, `4. Business metrics`, `Open questions`, `Self-check`, `Changelog` |
| `01-prd.md` | `1. Overview`, `2. Target platforms`, `3. Personas`, `4. Features`, `5. Non-functional requirements`, `6. Release plan`, `7. Out of scope`, `8. Value vocabulary`, `9. Success criteria`, `Open questions`, `Self-check`, `Changelog` (plus `10. Monetization` before `Open questions` when `monetization:` is `paid`, `freemium`, `subscription` or `iap`) |
| `02-design-direction.md` | `1. Brand spirit`, `2. Visual positioning`, `3. Design principles`, `4. Design tokens`, `5. Motion and feedback`, `6. Accessibility`, `Open questions`, `Self-check`, `Changelog` (+ `7. Platform targets` when an optional target is declared) |
| `03-wireframes/_inventory.md` | `Splash and onboarding`, `Screen inventory`, `F → SCR matrix`, `Features without screens`, `Self-check`, `Changelog` (+ `Other targets` when an optional target is declared) |
| `02-components.md` | `Components`, `Self-check`, `Changelog` |
| `03-wireframes/WF-SCR-*.md` | `Goal`, `Usage context`, `Functional blocks`, `Options`, `Information grid`, `Content slots`, `Interactions`, `States`, `Copy`, `Delight moments`, `Edge cases`, `Adaptivity`, `Figma index`, `Direction check`, `Self-check`, `Changelog` |
| `00-figma-todo.md` | `To draw` |
| `05-flows.md` | `1. Entry points`, `2. Navigation structure`, `3. Flows`, `4. Overall map`, `Self-check`, `Changelog` |
| `06-logic/FR-*.md` | `Requirements`, `Logic diagram`, `Self-check`, `Changelog` |
| `06-logic/data-model.md` | `Entities`, `Diagram`, `Storage`, `Self-check`, `Changelog` |
| `07-roadmap.md` | `1. Overview`, `2. Dependency graph`, `3. Phases`, `4. Risks`, `Self-check`, `Changelog` |
| `04-screens/_assets.md` | `Changelog` (each `## AST-NN · <name>` is its own section) |
| `00-change-requests.md` | `Change requests` |

## 6. Frontmatter of every spec file

```yaml
---
spec: 03-wireframes/WF-SCR-05-mood-history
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
- `built_from` records the upstream versions at the time of writing. mobile-trace compares them with current versions to detect drift and reports it in `00-registry.md`.
- `stale` is only written by mobile-trace's `mark-stale` command, after the user agrees. Never set it by hand.
- `02-design-direction.md` also carries `figma: <file key> · <file name>` — the product's own Figma file, the one the spec is drawn into — and, when the direction was read from another product's file, `reference: <file key> · <file name> · <node ids>`.
- `02-design-direction.md` also carries `appearances: dark, light` (the default when the line is absent). A product that ships one appearance writes only that one (`appearances: dark` or `appearances: light`): the screens then need one frame set, and `## States` rows for the other appearance are an error. Decide this once, in the design direction — never per screen.

## 7. Approval gate (after each step)

1. The skill finishes → sets `status: review`, runs mobile-trace, presents: summary, number of new IDs, check results for its layer, open questions.
2. The user approves → `status: approved` (the user edits it, or tells the agent to change exactly that line).
3. A downstream skill **refuses to run** while an upstream file is not `approved` (mobile-trace `gate`), and names the blocking file. `gate 00-market` passes when `01-prd` says `market: skipped`.
4. **No approval over an open CR.** While a `CR` is `open`, no file it affects may be `approved`, and `gate` fails on it. The user accepts or rejects the CR first; an accepted CR is applied upstream, then downstream.

## 8. Change and propagation

- Fix the upstream layer first, then the downstream one. Never patch a downstream layer to paper over an upstream gap.
- Every edit to an `approved` file: bump `version` (minor edit +0.1, structural change +1.0), set it back to `review`, and add a row to `## Changelog` at the end of the file listing the affected IDs.
- **Never** reuse or renumber an ID. A dropped item gets `Status: deprecated` and stays in place.

## 9. Writing rules

- Each layer only adds new information; it never restates an upstream layer.
- Separate **sourced facts** (`Source:`) from **assumptions** (lines starting with `Assumption:`).
- No concrete values (color codes, font sizes, coordinates) outside `02-design-direction.md` and `02-components.md`. Downstream layers call tokens and components by ID.
- `02-design-direction.md` therefore holds **every** value the app is built from, read from the Figma variables and styles (13.2): `## 4. Design tokens` opens with `### Color palette` (light and dark hex, the ground each sits on, the contrast minimum, the Figma variable), `### Type scale` (text roles), `### Spacing scale` (4 px grid) and `### Layout metrics` (screen margin, section gap, card padding, control height, touch target ≥ the profile's `min-touch-target`, radii). A value left "for later" is a gap, not flexibility.
- `03-wireframes/` follows the forbidden list in the `mobile-wireframe` skill (no sizes, hex or coordinates — values live in the design direction and in Figma). `04-screens/_assets.md` is the one place sizes and hex may appear, beside the tokens in `02-design-direction.md`.

## 10. Staying on course

### 10.1 Mandatory stops

The agent must **stop and ask** the user when:

- An upstream layer contradicts itself, or lacks the information needed to write this layer.
- A single file would need more than 3 `Assumption:` lines.
- It wants to add something that cannot be traced upstream.
- A check fails and cannot be fixed within this layer.

### 10.2 Upstream change requests (CR)

When an upstream layer is missing something or wrong, the agent **does not edit the upstream layer and does not add it on its own**. It adds an item to `spec/00-change-requests.md` (create it from the mobile-trace template if missing):

```markdown
### CR-03 · Missing data export feature
Raised-by: mobile-wireframe
Affects: F-04, PER-02
Status: open

Proposal: <concrete proposal>
```

CR `Status`: `open`, `accepted`, `rejected`. Only the user changes it. When `accepted`: re-run the affected layer's skill and bump `version`; mobile-trace will flag downstream layers as stale.

### 10.3 ID rules while working

- **Never invent IDs.** Every referenced ID must exist in `00-registry.md`.
- **New IDs** come from mobile-trace `next-id` (highest number of that type, including `deprecated` and the previous registry, + 1).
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

## 11. mobile-trace commands

Every skill ships an identical copy at `scripts/trace.py` (next to its SKILL.md). Run it from the project root (where `spec/` lives); Python 3.8+, nothing to install. Below, `trace.py` is short for `python3 <running skill's directory>/scripts/trace.py`.

| Command | What it does |
|---|---|
| `python3 trace.py scan` | Scan `spec/`, write `00-registry.md` and `00-matrix.md`, print errors/warnings. Exit code 1 on errors |
| `python3 trace.py scan --layer 03` | Same, but only report errors for layers ≤ 03 (use while later layers are unwritten) |
| `python3 trace.py gate 01-prd 02-design-direction` | Check those files are `approved`, not stale, and not affected by an open `CR` |
| `python3 trace.py ready` | Go/no-go for building: every condition from features to states, actions, edges, ACs, data, diagrams and roadmap tasks, plus approvals. Exit code 1 and the blocking list when the spec is not buildable |
| `python3 trace.py next-id F` | Next ID. Use `SCR-05.B`, `FL-02.E`, `FR-018.AC`, `PH-09.T` for sub-items |
| `python3 trace.py context SCR-05` | List related IDs (up and down) with file and line |
| `python3 trace.py mark-stale` | Write `status: stale` into the frontmatter of drifted files |

## 12. Screen order: splash → onboarding → home → inner screens

The first-run path decides what users believe about the app, when permissions are requested and which personalisation the main screens use, so it is designed first.

The order lives in the `Order` column of the screen inventory table (`03-wireframes/_inventory.md`), not in the ID numbers: IDs only ever grow and are never renumbered (8), so a screen added later — a splash, a new onboarding step — gets the next free ID and its place in the `Order` column. The values as written must be unique and strictly increasing down the table; mobile-trace reads them in file order, never sorted.

- **Splash (optional, first in `Order`).** Only with a real job (route the user, load what the first screen needs) and a written reason; never a brand interlude. The launch screen is **not** an SCR and not a splash: it is a static, text-free image of the first screen.
- **Onboarding (7–13 screens, consecutive in `Order` after the splash).** Designed with the `mobile-onboarding` skill: a philosophy, a personalization map (every question changes something later), an interactive first-value step, permission priming only where needed, honest progress, skippable, and — when the PRD monetizes — a soft paywall after first value.
- **Home (exactly one `Kind: home`).** Right after the last onboarding screen in `Order`; the onboarding hands over to it.
- **Inner screens** follow home; wearable, widget and extension surfaces come after every phone screen.
- Step 3 (`mobile-wireframe`) writes the documents in this order; step 4 (`mobile-screens`) draws in the same order. Show the user the splash + onboarding set before the rest.

## 13. Figma source (mandatory from step 2)

The design lives in one Figma file, read and drawn through the `figma-agent` MCP (tool handbook: the `figma-agent-tools` skill; build standard: the `figma-ui-flow` skill).

### 13.1 Precondition

Step 2 needs one Figma file through figma-agent, in either of two forms:

- **The product's own file**, holding at least a few drawn screens.
- **A reference file** — another product whose style the user wants — read-only, when the product's own file is empty or does not exist yet. Its content, copy, screen set and flow are not read (13.2 rule 5); only its appearance is.

An empty product file, or empty product pages, is all step 2 needs from the user; drawing is never required. When both live in one file, the reference keeps its own pages and is never written to — the product gets its own (the `figma-ui-flow` skill, `references/file-standards.md` §1.2).

Foundations (variables, styles) and components may still be missing in either case — step 2 builds them **in the product's own file**. With no file at all, no connection (`figma_status`), or nothing to read, step 2 **stops** and says what it needs. There is no research fallback.

The **proof screens are the gate, not the user's drawing**: whatever the source, step 2 draws three key screens with its own draft in the product's file and the user confirms those (13.6). A user is never asked to pre-draw screens before the direction can start.

### 13.2 Who owns what

1. **Appearance goes Figma → spec.** Colour, type, spacing, radius, component, asset and every drawn state exist in the file first; the spec records them with their node or variable ids. The spec never invents a visual value: a new value is proposed, drafted in Figma, the user approves it there (in step 2, on the proof screens), and only then is it read into the spec.
2. **Behaviour goes spec → Figma.** Flows, edge cases, errors, permissions, haptics, `reduced-motion` and accessibility live in the spec first; the file then draws the state for them. Step 5 wires every `FL.E` into the file as a prototype link and keeps the flow board `00 · Flow · Overall map` in step with `05-flows.md`.
3. **One side changes, the other follows the same day.** A Figma edit that changes a screen re-opens its wireframe document (`status: review`, version bump); a spec edit that changes what a screen shows adds a line to `00-figma-todo.md`.
4. Motion, timing and haptics have no Figma source; they stay in the spec as `TOK`.
5. **A reference is a style donor, never a template.** A reference file gives appearance only: colour, type, spacing, radius, component shapes and imagery treatment. It is read-only — no renaming, no binding, no creating nodes in it — and its content, copy, screens, flow and layout are never copied. Every borrowed value enters the draft in the product's file, is judged on the proof screens (13.6), and only then becomes a `TOK` or a `DD`; a value that only works with the reference's content is dropped, not stretched.

### 13.3 Names — one screen, one name

A screen has one standard name, used the same way in the inventory, the wireframe document (`Name:`), the Figma file and conversation: one to three words, Title Case, unique (`Today`, `Check-in`, `Entry Detail`).

| Figma object | Name |
|---|---|
| Pages | the `figma-ui-flow` standard page order (`references/file-standards.md` §1.2): `🏠 Cover` · `01 · Foundations` · `02 · Components` · `03 · Templates` · `04 · Assets` · `05 · Screens & Flows` · `06 · Explore (WIP)` |
| Flow board, top-left of `05 · Screens & Flows` | `00 · Flow · Overall map` |
| Section, one per screen | `SCR-NN · <Name>` |
| Frame, one per state and appearance | `SCR-NN · <Name> · <State>[ · <Dark\|Light>]` — `<State>` is the state from the screen's `## States` table in Title Case (`Heavy Day`, `No Results`); the appearance suffix only when `appearances:` lists both |
| Feedback surface | `FBK-NN · <Screen name> · <Event>` |
| Tip | `TIP-NN · <Screen name> · <Target>` |
| Component set | `CMP-NN <Name>`; variant properties only `State`, `Size` — appearance is a variable mode, never a variant |
| Section, step 2 proof screens | `Direction proof` (on `06 · Explore (WIP)`) |
| Frame, proof screen | `Proof · <Name> · <State>[ · <Dark\|Light>]` — step 4 moves it to `05 · Screens & Flows` and renames it to the `SCR-NN` frame name (13.6) |

These names govern the product's file and the spec; everything they do not name (inner layers, Auto Layout, frame sizes, Cover, `Archive · …` sections) follows the `figma-ui-flow` skill's `references/file-standards.md`. A reference file keeps its own names: it is never renamed, and its frames never receive an `SCR` or `CMP` id.

### 13.4 Node ids in the spec

The name is the stable key; the node id is the shortcut. Both are written side by side.

**File key.** `figma:` (and `reference:`) open with the file's key — the `<key>` of `figma.com/design/<key>/<name>` — never a placeholder such as `local`. `figma_status` gives no key (a local or unsaved file) → ask the user for the file link, or to save the file to the cloud first. Every later step checks it: after `figma_status`, the open file's key must equal the key in `figma:` — a different file → **stop** and ask which one is right; never write node ids of another file into the spec.

| Where | What |
|---|---|
| `02-design-direction.md` | `figma:` frontmatter; `reference:` frontmatter when the direction was read from another product's file; `Evidence:` node ids on each `DD`; the variable name and id on each colour row and colour `TOK`; the Light and Dark node ids of each proof screen |
| `02-components.md` | `Figma:` node id of each `CMP` set |
| `03-wireframes/WF-SCR-*.md` | `Figma:` node id of its section; the `Frame` and `Node` fields of every `WF.S`; `## Figma index`: region → `CMP` → node id of the instance |
| `04-screens/_assets.md` | `Source: figma <node id>` for exported art |
| `05-flows.md` | `## 4. Overall map`: the node id of the flow board `00 · Flow · Overall map` |

Node ids change when a frame is deleted and redrawn. Every sync (step 4) finds each frame again by its name (`find_nodes`) and rewrites the ids that moved. A reference's node ids are recorded as evidence only: they are never synced, and once the proof screens show the principle the `Evidence:` line points at the product's own nodes instead. `trace.py scan --figma <snapshot.json>` verifies the mapping against a read-only snapshot of the file (`[{id, name, type, section?}]`): every claimed id exists, no `SCR/FBK/TIP` frame is unclaimed, and no node is claimed by two screens.

### 13.5 `00-figma-todo.md`

The list of what Figma still has to draw: gaps step 2 found (a missing appearance, an unbound value, a pressed state) and every spec change that needs a frame (13.2 rule 3). One row per item — ID, what to draw, raised by, `open` or `done` — under `## To draw`. The status vocabulary is closed: the first word of the status cell is `open` or `done` (never `planned`, `closed` or `remove` — progress detail goes after the word, e.g. `open — 2 of 5 states drawn`). Step 4 works it down; no row is deleted, done rows stay as history. Steps 5 and 6 add a row (and a `CR` for step 3) when a flow edge or an edge case needs a state the screen does not have yet. The roadmap is written only when no row is `open`.

### 13.6 Proof screens (step 2)
Before the foundations and components are confirmed, step 2 draws three key screens with nothing but the draft system (variables and styles): a daily anchor, a core action and an emotional peak, chosen from the MVP `Must` features and confirmed by the user (`mobile-design-direction` `references/proof-screens.md`). They prove the variables, styles and imagery on real PRD content; a finding is fixed in the draft, not in the frame. The user then confirms the sample, the foundations and the components together; only after that are the screens bound and the component sets created.

- They have names but no `SCR` IDs, because step 3 has not run yet. `02-design-direction.md` records them in `### Direction proof` (name, role, `F`, `DD`s, Light and Dark node ids, review result), never as a layout.
- Largest text is checked on a temporary clone and deleted (3.2); no `Largest Text` proof frame is kept.
- Their art is generated under conventions 15. The first image is the style anchor for every later asset.
- **Reference-driven start.** When the direction was read from a reference file, nothing of this product is drawn yet, so all three proof screens are new and they are the only place where the borrowed values are judged. Their `DD` evidence starts at the reference nodes and moves to the proof frames as each principle becomes visible here; a principle that cannot be shown on any of the three screens does not enter the system.
- Step 3 treats the approved proof frames as drawn screens. Step 4 moves each one into its `SCR-NN · <Name>` section as `Default` and records its art as `AST` with `Source: figma <node id>`.

### 13.7 Logic maps (step 6)

Every `06-logic/FR-*.md` and `06-logic/data-model.md` carries a mermaid map, so the next agent reads the logic as a graph instead of re-deriving it from prose, and a missing state or a dangling action is visible before any code exists.

- **Where.** `## Logic diagram` in every FR group, `## Diagram` in `data-model.md`. mobile-trace fails a file without one.
- **What.** The group's `FR`s plus every `WF-SCR-NN.S-<state>`, `FL-NN.ENN` and `DM-NN` those `FR`s name — states, actions, edges and data are the four things a map has to show. An ID that the map leaves out is an error, so the picture cannot quietly disagree with the words.
- **Every box carries its ID.** Write `ALIAS["<ID> · <words>"]`, the alias being the ID with `-` and `.` replaced by `_` (`FR_034`, `FL_02_E03`, `WF_SCR_08_S_empty`, `DM_01`). Mermaid cannot parse every raw ID as a node name, and the label is what an agent greps; every ID in a label must exist in the spec.
- **Edges are behaviour.** A mermaid edge means one behaviour leads to another: `FR_001 -->|tap Start| FL_01_E02`, `FR_034 -->|store unreadable| WF_SCR_08_S_error`. Label the trigger and keep it as an edge, not a box.
- **Shape.** `flowchart TD` for a group's logic, `flowchart LR` for the entity map, `stateDiagram-v2` when the group is one machine (queue, sync). One map per file — a second block is a second source of truth.
- **A view, not a spec.** The map never replaces an `FR`, an `AC` or a `## States` table; when they disagree the words win and the map is corrected.

## 14. Staying on direction
The approved `02-design-direction.md` is the yardstick for every screen and wireframe. Drift is caught file by file, not at the end.

- **Direction brief.** `02-design-direction.md` carries a `### Direction brief` under `## 2. Visual positioning`: the direction in one line, the Identity Statement signatures, every `DD` with its arbitration sentence, the anti-goals, the interaction rules (how a tappable text, a hit target, navigation chrome, a dismissal and a paid lock look and behave) and the `TOK` / `CMP` names. It is what an agent re-reads before each file and each Figma screen.
- **Direction check.** Every `WF-SCR-*.md` ends with `## Direction check` (before `## Self-check`) — written once, in step 3; step 4 appends only its Figma review lines to the same section, never a second check. It cites the governing `DD`s and how the document honours each, every anti-goal and how the screen stays inside it, the interaction rules it uses, and a verdict. mobile-trace fails a file whose check cites no `DD` or whose `built_from` lacks `02-design-direction`.
- **Subagents.** When screens, wireframes or Figma screens are made by subagents, each brief includes the full Direction brief plus the file's governing `DD`s, and the subagent fills the Direction check. The orchestrating agent re-checks every returned file and frame against the brief (for wireframes and frames through `mobile-ui-master` `mode=review`) before accepting it; a drifting file is redone, never patched over.
- **Direction changes.** Editing `02-design-direction.md` bumps its version; mobile-trace then flags every screen and wireframe built from the old version as stale.

## 15. Imagery and assets

Images are designed, sized and placed — never left to "the drawing agent".

- **Two sources.** Art that already exists in the Figma file is exported from it (`Source: figma <node id>`, `export_assets` at 1x/2x/3x, its own aspect) and is never redrawn. Art that does not exist yet is generated (`Source: generated`) under the rules below, then placed into Figma, and from then on the Figma node is its home.
- **Palette and style first.** `02-design-direction.md` holds `### Imagery palette` under `## 4. Design tokens` with hex values the user has confirmed, and the imagery style (treatment, illustration style, recurring character, if any). These are the only hex values an asset prompt may use. The palette names `Ground`, the screen background the images sit on.
- **Style and taste.** The imagery uses one style from the `asset-generator` style library, with a character sheet and visual metaphors fixed in the design direction. Every prompt passes that skill's taste gate: a subject that acts, the screen's metaphor, three depth layers, a lead colour, and variation from the previous image. Pure geometry (dots, rings, bars) is drawn natively, never generated.
- **Need per screen.** Each wireframe document states its image slots (none, or a role with a reason and a visual metaphor per slot). Onboarding screens also name a layout pattern from `mobile-onboarding` `visual-patterns.md`; onboarding archetypes that carry a hero image get one.
- **Surfaces.** Where a picture sits, its concept, composition, native layers and checks are decided with the `mobile-app-imagery` skill; its `surfaces.md` defines the surface codes (`onb-hero`, `upsell-banner`, `empty-state`, …). Geometry and loading states are native; a picture needs a one-line meaning.
- **Slots.** A wireframe image slot names role, placement, aspect, its `AST-NN`, its surface code (`surface: <code>`), the concept, the layout pattern, the coverage, the zone kept free for text and controls, the native layers laid over the picture (text, chips, bubbles, cards — never painted in), and alt text or `decorative`. A composite picture is split: one `AST` per generated layer. Sizes, pixel values and hex never appear in wireframe files.
- **One lean file, one image per asset.** `04-screens/_assets.md` keeps the frontmatter and title, then one `## AST-NN · <name>` per image, in order: `Source:`, the spec line `<aspect> · <size> · SCR-NN`, and for a generated asset a ```` ```prompt ```` block and a ```` ```negative ```` block, each holding only the text the user pastes into the generator; a `## Changelog` closes the file. Each asset is generated once — no light/dark pair — so the image works on both appearances once its ground is removed.
- **Explicit colour in every prompt.** Each prompt is self-contained: the same style block in every prompt, every colour as a palette hex, and a solid `Ground` hex as the background, so the image matches the project and the screen behind it. A prompt never asks for transparency in words ("transparent", "alpha", "checkerboard") — models paint a checkerboard; transparency is a generator setting, or the ground is removed afterwards. Each prompt states its **coverage** — how much of the frame the art fills, as a percentage, or which edges crop it — so the image fills its slot instead of sitting shrunk in an empty margin. Prompts are written with the `asset-generator` skill Part A in Series mode; no text inside images; the first asset is the style anchor the others reference.
- **Delivery.** PNG for flat art (HEIC/JPEG only for photographs), generated at ≥ @3x and exported @2x/@3x from the spec line.
- **Accessibility.** Meaningful images get alt text; decorative images are hidden from the `screen-reader`; no text is baked into an image (WCAG 1.4.5); colours are chosen so the single image reads on both light and dark screens.

