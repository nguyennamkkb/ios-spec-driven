# Feature Screen — `FS-XXX` [Screen Name]

> **Per-screen build contract (Step 4).** Produced by `project-docs-wireframes` from approved PRD + Design Direction, BEFORE function (Step 5) and wireframes (Step 6). One file per screen. Says *what goes where + how it behaves* — never visual tokens (no colors, fonts, spacing values, motion curves; those live in `Design_Direction.md` §§4–5).

---

## §1. Identity + Trace

- **ID**: `FS-XXX`
- **Trace**: `UC-XXX` (Product Truth source, PRD §5) **+ `EI-XXX`** (perceptual rationale, inherited from Stage 3 `Design_Direction.md` §2 EI Annex). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Status**: Draft / In Review / Approved

> two-phase trace rule: phase 1 (this stage) records screens + functions with UC trace only — NO `WF-XXX`/`FR-XXX` links (no forward reads). Phase 2: function stage derives FR from FS; wireframe stage allocates `WF-XXX` and back-fills FS↔WF links. Back-fill receptacle: `WF-XXX` links are written into §1 by the wireframe stage (Step 6) — never by this stage itself. An FS with no downstream FR after phase 2 is either missing FR coverage (open UC review) or a redundant screen (Remove-30% candidate).

---

## §2. Entry / Exit

- **Entry points**: [tab / deeplink / push / nav — with params]
- **Exit targets**: [`FS-YYY` on action / back behavior — pop, dismiss, no side-effect pushes]
- **Back behavior**: [..]

---

## §3. Sections + Components

Ordered sections with per-section components (composition + grouping justification only, no styling):

1. **[Section 1]** — [components, order, why grouped]
   - touch target: [smallest tappable element + measured pt, ≥44pt or exception + rationale]
   - safe-area notes: [notch / Dynamic Island / home-indicator overlaps, landscape behavior]
2. **[Section 2]** — [..]

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| [name] | [string / int / ISO8601 / enum ..] | [yes/no + derived rule] | [rule] | [message key] |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| [name] | [tap/swipe/...] | [exact condition] | [state] | [nav/toast] | [error code → message + recovery] |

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

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| [code] | [copy] | [behavior] |

---

## §8. Function Visibility Matrix (per-screen)

**Stage 4 owns this matrix** — no upstream or downstream source exists for it. Stage 6 (Wireframe) **back-fills** the `WF-XXX` binding into this table (`WF-XXX / §D`); it never re-allocates the classification.

> **At most ONE `IMMEDIATE` element per screen** — the element that answers the screen's central question. More than one is a hierarchy failure, not a nuance: if everything is immediate, nothing is.

Classify every action/element on THIS screen:

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| [..] | [..] | [..] |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins (`project-docs-contract` Non-Negotiable Rule 16). Core screens: mandatory and specific. Supporting: mandatory, may be short. Commodity: `N/A` **plus** the reason.

| | |
|---|---|
| Counter hypothesis | [the alternative anchor that was genuinely on the table — not a straw man] |
| Why it loses | [perceptual or task impact; "it looks worse" is not a reason] |
| Chosen anchor | [the element §8 classifies `IMMEDIATE`] |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given [..] When [..] Then [..]
2. Given [..] When [..] Then [..]
3. Given [..] When [..] Then [..]

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

- [ ] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [ ] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [ ] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [ ] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [ ] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [ ] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [ ] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [ ] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [ ] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [ ] **[REQUIRED]** The machine handoff gate ran clean: `python {{IDE_CONFIG_DIR}}scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [ ] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [ ] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [ ] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [ ] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [ ] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
