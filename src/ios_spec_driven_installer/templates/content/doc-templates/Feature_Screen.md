# Feature Screen — `FS-XXX` [Screen Name]

> **Per-screen build contract (Step 4).** Produced by `project-docs-wireframes` from approved PRD + Design Direction, BEFORE function (Step 5) and wireframes (Step 6). One file per screen. Says *what goes where + how it behaves* — never visual tokens (no colors, fonts, spacing values, motion curves; those live in `Design_Direction.md` §§4–5).

---

## §1. Identity + Trace

- **ID**: `FS-XXX`
- **Trace**: `UC-XXX` (Product Truth source, PRD §5). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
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

Classify every action/element on THIS screen (inherited from `wireframes/0N-[slug].md §D`, confirmed per screen):

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| [..] | [..] | [..] |

---

## §9. Acceptance (3–5 Given/When/Then)

1. Given [..] When [..] Then [..]
2. Given [..] When [..] Then [..]
3. Given [..] When [..] Then [..]

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Hỏi user khi thiếu info. Cấm bịa số liệu/URL/names. Ghi `DEFERRED: <câu hỏi>` vào item, không check bừa.

- [ ] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [ ] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [ ] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [ ] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [ ] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [ ] **[REQUIRED]** §8 visibility classified per element (nothing permanently visible by default) (§10)
- [ ] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside thumb zone; no overflow at 390pt width (§10)
- [ ] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [ ] **[REQUIRED]** Acceptance: 3–5 hand-checkable Given/When/Then (§10)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere (§10)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [ ] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
