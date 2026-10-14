# Feature Screen — `FS-XXX` [Screen Name]

> **Per-screen build contract (Step 4).** Produced by `project-docs-feature-screens` from approved PRD + Design Direction, BEFORE wireframes (Step 5) and function (Step 6). **One file per screen, under `feature-screens/FS-NNN-[slug].md`** — this template is copied once per screen, never concatenated. `Feature_Screen.md` is the master index that lists them; it holds rows, not screens. Says *what goes where + how it behaves* — never visual tokens (no colors, fonts, spacing values, motion curves; those live in `Design_Direction.md` §§4–5).

---

## §1. Identity + Trace

- **ID**: `FS-XXX`
- **PRD feature group**: [the group this screen belongs to, named verbatim from PRD §5 Product Truth — Stage 6 files this screen's FRs under that group's `0N-[slug]`]
- **Trace**: `UC-XXX` (Product Truth source, PRD §5) **+ `EI-XXX`** (perceptual rationale, inherited from Stage 3 `Design_Direction.md` §2 EI Annex). `WF-XXX` / `FR-XXX` links attach at their stages, not here.

> **Cite the EI whose thesis describes THIS screen.** An EI is a perceptual anchor ("Today-state + check-in CTA dominates Home"), not a category — citing an anchor that lands on another screen's job is a wrong trace, not a loose one. If this screen's anchor is not in the annex, that is a Stage-3 gap: raise it, do not stretch an existing EI to cover it. A run cited one EI on 11 of 26 screens, including Splash and Onboarding, which made the whole column decorative.
- **Status**: Draft / In Review / Approved
- **Necessity**: `distinct-goal` (exactly one of `distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area` — the single strongest P0F Necessity-Test reason this screen exists as its own context)

> two-phase trace rule: phase 1 (this stage) records screens + functions with UC trace only — NO `WF-XXX`/`FR-XXX` links (no forward reads). Phase 2: wireframe stage allocates `WF-XXX` and back-fills FS↔WF links; function stage derives FR from FS. Back-fill receptacle: `WF-XXX` links are written into §1 by the wireframe stage (Step 5) — never by this stage itself. An FS with no downstream FR after phase 2 is either missing FR coverage (open UC review) or a redundant screen (Remove-30% candidate).

---

## §2. Entry / Exit

- **Entry points**: [the paths INTO this screen — tab / deeplink / push / nav / the `FS-YYY` that pushes here — with params. **Not** a description of what the screen contains; that is §6's `content` line.]
- **Exit targets**: [`FS-YYY` on action / back behavior — pop, dismiss, no side-effect pushes]
- **Back behavior**: [..]
- **Route table + time budget (entry-point screens only; N/A with reason otherwise)**: [first-run→? / returning→? / lock→? + budget, e.g. arrival ≤1.8s cold start]

---

## §3. Sections + Components

Ordered sections with per-section components (composition + grouping justification only, no styling). **Every section carries `touch target` and `safe-area notes`**; a section without them is not yet specified. A section whose **minimum evidence / dominant carrier is an image** also carries an `imagery` sub-line — `role` (`evidence` / `illustration` / `empty-state` / `brand`) + `alt-intent` + `source` (`produced` / `in-app`) only (aspect, prompt and style belong to the Stage-5 asset registry). `source: produced` declares an image asset the project must create (Stage 5 mints its `AST-XXX` row and prompt); `source: in-app` is a visual composed from live data and needs no asset. A missing `source` is read as `produced`. A run kept `touch target` in 26/26 files and `safe-area notes` in 3. Commodity/transient screens (e.g. launch gate) may use a single gate section + one `chrome` line for brand/footer instead of one section per chrome element.

> **Onboarding hero (mandatory for onboarding screens):** every onboarding screen's §3 carries ≥1 `imagery` hero sub-line with `role: evidence` (the hero carries the screen's value argument — the hero-as-evidence carve-out) or `illustration`, plus a per-screen `alt-intent` and `source: produced` (a missing `source` reads as `produced`). Stage 5 mints one `AST-XXX` row per hero and the wireframe cites it. Full contract: `references/_onboarding.md` §2 Rule 2.

1. **[Section 1]** — [components, order, why grouped]
   - touch target: [smallest tappable element + measured pt, sized against the WF touch ladder in `wireframes/` (quick-ref ≥44pt lives there — no hard floor is set here) or exception + rationale]
   - safe-area notes: [notch / Dynamic Island / home-indicator overlaps, landscape behavior]
2. **[Section 2]** — [..]

---

## §4. Fields (typed)

> **Fields are THIS screen's inputs.** A field another screen also declares belongs to that screen, not here. `n/a` **with a reason** is the correct answer for a screen with no input — the same three rows in all sixteen screens is the failure this section exists to prevent.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| [name] | [string / int / ISO8601 / enum ..] | [yes/no + derived rule] | [rule] | [message key] |
> **Onboarding personalization block:** every onboarding input row must additionally state Required? (no + its default) | Downstream payoff (which screen consumes it) | Skip behavior (what happens when skipped). Non-onboarding screens omit this.

---

## §5. Actions

> **One row per action on THIS screen.** The four right-hand columns are the contract: an action with no enabled condition, loading state or failure mapping is not yet specified. The `Function` cell holds exactly one `F-XXX` from the frozen `feature-screens/_function-map.md` (P0F) — an action with no function cite is not yet placed.

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| [name] | [one `F-XXX` from the frozen function map] | [tap/swipe/...] | [exact condition] | [state] | [nav/toast] | [error code → message + recovery] |

> FR links attach at function stage (FS→FR forward) — never write `FR-XXX` here.

---

## §6. Screen States

Exactly one active at a time: `loading` | `content` | `empty` | `error` | `offline` | `permission-denied` (mark N/A with reason where inapplicable).

- **loading**: [skeleton / spinner scope]
- **content**: [..]
- **empty**: [distinguish "filter-empty" vs "never-created" copy where both exist]
- **error**: [message + retry]
- **offline**: [cache behavior + banner]
- **permission-denied**: [..]

### §6.1 WF State Crosswalk

> WF (Stage 5) uses 7 terms against this section's 6: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`, plus WF-only `First Visit`/`Returning`. Full bridge: `Wireframes.md` §2 State Crosswalk — do not copy the table here.

---

## §7. Error Mapping

> **Only failures this screen can actually produce.** A `purchase_failed` row on a splash screen is a copy-paste artefact, not error coverage.

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| [code] | [copy] | [behavior] |

---

## §8. Function Visibility Matrix (per-screen)

**Stage 4 owns this matrix** — no upstream or downstream source exists for it. Stage 5 (Wireframe) **back-fills** the `WF-XXX` binding into this table (`WF-XXX / §D`); it never re-allocates the classification.

> **At most ONE `IMMEDIATE` element per screen** — the element that answers the screen's central question. More than one is a hierarchy failure, not a nuance: if everything is immediate, nothing is.

Classify every action/element on THIS screen — **one row per element**. The Visibility cell holds exactly one class token and nothing else: a single row packing several classes into the Element cell is not a matrix, and neither a reader nor the gate can count it.
> **Narrative screens (no §4 input, e.g. welcome/paywall) record one value-proof row first:** [preview/testimonial/count element + why it is evidence, not decoration]. Non-narrative screens omit this row.

> **Onboarding value-proof:** every onboarding screen's §8 value-proof row names exactly one `F-XXX` with Priority `P0`/`P1` in the frozen function map, plus why the proof is evidence for that function and not decoration. Full contract: `references/_onboarding.md` §2 Rule 3.
> **Rationale cites value, never taste.** Every Rationale cell names the user value or task evidence the classification serves — never a styling preference or a bare assertion.


| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| [element name] | `IMMEDIATE` | [why this one answers the screen's central question] |
| [element name] | `CONTEXTUAL` | [..] |
| [element name] | `SECONDARY` | [..] |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins (`project-docs-contract` Non-Negotiable Rule 16). Core screens: mandatory and specific. Supporting: mandatory, may be short. Commodity: `N/A` **plus** the reason.

| | |
|---|---|
| Counter hypothesis | [the alternative anchor that was genuinely on the table — not a straw man] |
| Why it loses | [perceptual or task impact; "it looks worse" is not a reason] |
| Chosen anchor | [the element §8 classifies `IMMEDIATE`] |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

> **Each criterion must name a value, element or state that exists only on this screen.** A criterion that would read the same on another screen tests nothing.

1. Given [..] When [..] Then [..]
2. Given [..] When [..] Then [..]
3. Given [..] When [..] Then [..]
> **Narrative-tier sample (welcome/paywall ONLY — never copy to configurable screens):** Given [narrative screen] When it renders Then [all content visible without scrolling on a reference phone].

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

- [ ] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [ ] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [ ] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [ ] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [ ] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [ ] **[REQUIRED]** Every §5 action cites exactly one `F-XXX` from the frozen function map — no action without a function (§10)
- [ ] **[REQUIRED]** No screen inflation: this `FS-XXX` marks a change of context — Modal / Bottom Sheet / Accordion / Dialog / Tooltip and Error/Empty/Loading states are UI States of the parent screen, never a separate FS (§10)
- [ ] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [ ] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [ ] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [ ] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [ ] **[REQUIRED]** The machine handoff gate ran clean: `python {{IDE_CONFIG_DIR}}scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [ ] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [ ] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
- [ ] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state` / `brand`) + `alt-intent` + `source` (`produced` / `in-app`) — no aspect, prompt, or style here (Stage 5 owns the asset spec). `source: produced` obliges a Stage-5 `AST-XXX` row; a missing `source` reads as `produced` (§10)
- [ ] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [ ] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [ ] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [ ] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [ ] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [ ] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [ ] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [ ] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [ ] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)
- [ ] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [ ] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [ ] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)
- [ ] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [ ] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [ ] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [ ] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
