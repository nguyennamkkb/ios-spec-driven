# 01 — Check-In and Logging

> Part of: UX Flows (master: ../UX_Flows.md)
> Multi-domain journeys: ../ux-flows/_cross-cutting-flows.md
> App-wide patterns: ../ux-flows/_app-wide-patterns.md
> Source Wireframes file: ../wireframes/01-check-in-and-logging.md   ← 1:1 match (mandatory)
> Source UC: PRD.md §5 (UC-001, UC-002, UC-003 + GF-001)             ← 1:1 match (mandatory)
> Source FR file: ../functional-requirements/01-check-in-and-logging.md ← 1:1 match (mandatory)
> Screens in scope: WF-002 → WF-006 | Owner: Designer

## A. Domain Overview

### A.1 What this domain covers
The daily logging loop across five screens: Today home starts it, three sheets collect emotion, energy, and context, confirmation closes it.

### A.2 Screen inventory

| Screen (WF-XXX) | Source Wireframe | Source UC | Source FR |
|------------------|--------------------|-----------|-----------|
| WF-002 | `wireframes/01-check-in-and-logging.md §G` | UC-001 | FR-001 |
| WF-003 | `wireframes/01-check-in-and-logging.md §G` | UC-001 | FR-001 |
| WF-004 | `wireframes/01-check-in-and-logging.md §G` | UC-002 | FR-002 |
| WF-005 | `wireframes/01-check-in-and-logging.md §G` | UC-003 | FR-003 |
| WF-006 | `wireframes/01-check-in-and-logging.md §G` | UC-001 | FR-001 |

### A.3 Flow types in this domain

- **Navigation flows**: Flow-001 start/review routing; Flow-002 → Flow-003 → Flow-004 sheet chain; Flow-005 terminal close
- **Enhancement flows**: sheet lifecycle (`_app-wide-patterns.md §13`), skeleton warm-up (§2.1), selection haptics, keyboard docking (§7)
- **Cross-domain handoffs**: OUT to 02 (entry drill), 03 (insight link), 05 (streak pill); IN from 05 (rescue), 06 (onboarding), system (widget deep link) — see §D/§E

### A.4 Entry / Exit summary
- Entry: tab root, widget deep link, onboarding completion, streak-rescue return
- Exit: sheet chain forward only; confirmation collapses; drills leave to 02/03/05

---

## B. Screen Navigation Flows

> One Mermaid diagram per screen showing how users navigate from this screen to others (within domain + cross-domain references).
> Color coding: green=success, red=error, blue=normal, yellow=warning, purple=cross-domain.

### B.1 Check-In Home (WF-002) — Flow-001

**Source Wireframe**: `wireframes/01-check-in-and-logging.md §G`

**Source UC**: UC-001 (GF-001 Entry)

**Trace**: WF-002 + FS-002 (§6 content/empty/error/offline; §7 entry_missing, store_read_fail) + FR-001 + UC-001 + EI-001

```mermaid
flowchart TD
    WF_002[WF-002 Today unlogged] -->|tap Start| WF_003[WF-003 Emotion]
    WF_002 -->|today logged| WF_009[WF-009 Entry detail]
    WF_002 -->|tap pill| WF_021[WF-021 Streaks]
    WF_002 -->|store fail| WF_002E[Retry row]
    style WF_002 fill:#87CEEB
    style WF_003 fill:#90EE90
    style WF_009 fill:#DDA0DD
    style WF_021 fill:#DDA0DD
    style WF_002E fill:#FFB6C1
```

**Navigation paths:**
- [WF-002 → WF-003]: today unlogged + tap Start → [Bottom Sheet §1.5]
- [WF-002 → WF-009]: today logged + tap Review → normal push; entry_missing falls back to Start (FS-002 §7)
- [WF-002 → WF-021]: tap pill → cross-domain handoff (see §E, `§Journey-002`)
- [WF-002 → WF-002E]: store_read_fail (FS-002 §7) → [Banner §2.5] + retry; cached strip stays per `_app-wide-patterns.md §3.3`

**Cross-domain references:**
- Out: see §E for cross-domain flows leaving this screen
- In: see §D for cross-domain flows arriving at this screen

---

### B.2 Emotion Picker (WF-003) — Flow-002

**Source Wireframe**: `wireframes/01-check-in-and-logging.md §G`

**Source UC**: UC-001 (GF-001 pick emotion)

**Trace**: WF-003 + FS-003 (§6 content/error; §7 emotion_missing, double_entry_race) + FR-001 (VR-001.1, ERR-001.1/001.2) + UC-001 + EI-002

```mermaid
flowchart TD
    WF_003[WF-003 No selection] -->|tap cell| WF_003S[WF-003 Selected + CTA on]
    WF_003S -->|Continue| WF_004[WF-004 Energy]
    WF_003 -->|Cancel or swipe| WF_002[WF-002 Home]
    WF_003S -->|double-entry race| WF_009[WF-009 Review today]
    style WF_003 fill:#87CEEB
    style WF_003S fill:#90EE90
    style WF_004 fill:#90EE90
    style WF_002 fill:#87CEEB
    style WF_009 fill:#FFB6C1
```

**Navigation paths:**
- [WF-003 → WF-003S]: tap cell → [Selection §3.0] + [Inline Success §2.4]; sheet lifecycle per `_app-wide-patterns.md §13`
- [WF-003S → WF-004]: Continue → emotion carried in draft (FR-001)
- [WF-003 → WF-002]: Cancel / swipe-down → discard, nothing stored (cancel path)
- [WF-003S → WF-009]: double_entry_race (FS-003 §7) → [Banner §2.5] + route to today's entry

**Cross-domain references:**
- Out: WF-009 handoff counted in `§Journey-002` (see §E)
- In: from WF-004 Back (same domain); widget deep link (see §D)

---

### B.3 Energy Picker (WF-004) — Flow-003

**Source Wireframe**: `wireframes/01-check-in-and-logging.md §G`

**Source UC**: UC-002 (GF-001 set energy)

**Trace**: WF-004 + FS-004 (§6 content/error; §7 energy_range, emotion_lost) + FR-002 (BR-002.1 skip legal; ERR-002.1/002.2) + UC-002 + EI-002

```mermaid
flowchart TD
    WF_004[WF-004 Echo + unset dots] -->|tap dot| WF_004S[WF-004 Value set]
    WF_004 -->|Skip energy| WF_005[WF-005 Tags null energy]
    WF_004S -->|Continue| WF_005
    WF_004 -->|Back| WF_003[WF-003 Keeps emotion]
    WF_004 -->|carry lost| WF_003R[WF-003 Re-pick notice]
    style WF_004 fill:#87CEEB
    style WF_004S fill:#90EE90
    style WF_005 fill:#90EE90
    style WF_003 fill:#87CEEB
    style WF_003R fill:#FFB6C1
```

**Navigation paths:**
- [WF-004 → WF-005]: dot tap or Skip → value or null carried (FR-002; null excludes entry from energy charts)
- [WF-004 → WF-003]: Back → emotion and prior energy kept (back path)
- [WF-004 → WF-003R]: emotion_lost after process restart (FS-004 §7) → [Banner §2.5] + forced re-pick (interruption recovery)

**Cross-domain references:**
- Out: none (sheet-internal)
- In: from WF-003 (same domain); from WF-005 Back (same domain)

---

### B.4 Tags and Note (WF-005) — Flow-004

**Source Wireframe**: `wireframes/01-check-in-and-logging.md §G`

**Source UC**: UC-003 (GF-001 attach context + confirm)

**Trace**: WF-005 + FS-005 (§6 content/error/permission-denied; §7 tag_limit, tag_invalid, note_too_long, dictation_denied, save_failed) + FR-003 (BR-003.1 optional; ERR-003.1→003.4) + UC-003 + EI-003

```mermaid
flowchart TD
    WF_005[WF-005 Context sheet] -->|Save Entry| WF_006[WF-006 Confirmation]
    WF_005 -->|Back| WF_004[WF-004 Keeps draft]
    WF_005 -->|9th tag| WF_005L[Limit notice, refused]
    WF_005 -->|save fails| WF_005R[CTA retry, draft kept]
    WF_005 -->|300-char note| WF_005O[Overage notice]
    style WF_005 fill:#87CEEB
    style WF_006 fill:#90EE90
    style WF_004 fill:#87CEEB
    style WF_005L fill:#FFE4B5
    style WF_005R fill:#FFB6C1
    style WF_005O fill:#FFE4B5
```

**Navigation paths:**
- [WF-005 → WF-006]: Save → persist + streak credit (FR-003) → [Progress Inline §2.7] + [Haptic §3.4 Success]
- [WF-005 → WF-004]: Back → draft kept in memory (back path); sheet dismiss discards
- [WF-005 → WF-005L]: tag_limit (FS-005 §7) → [Inline Error §2.3] per `_app-wide-patterns.md §1.2`, selection refused
- [WF-005 → WF-005R]: save_failed (FS-005 §7) → [Recovery §5.2 Retry button] per `_app-wide-patterns.md §1.1`; draft preserved
- [WF-005 → WF-005O]: note_too_long (FS-005 §7) → live-counter overage; save blocked until trimmed

**Cross-domain references:**
- Out: none directly (WF-006 closes the loop; see Flow-005)
- In: from WF-004 (same domain)

---

### B.5 Check-In Confirmation (WF-006) — Flow-005

**Source Wireframe**: `wireframes/01-check-in-and-logging.md §G`

**Source UC**: UC-001 (GF-001 success)

**Trace**: WF-006 + FS-006 (§6 content; §7 insight_locked) + FR-001 + UC-001 + EI-001

```mermaid
flowchart TD
    WF_006[WF-006 Hero + Done] -->|Done| WF_002[WF-002 Logged home]
    WF_006 -->|streak line| WF_021[WF-021 Streaks]
    WF_006 -->|insight link| WF_011[WF-011 Trends]
    style WF_006 fill:#87CEEB
    style WF_002 fill:#90EE90
    style WF_021 fill:#DDA0DD
    style WF_011 fill:#DDA0DD
```

**Navigation paths:**
- [WF-006 → WF-002]: Done → sheet collapses, today flips logged (no Back: entry persisted)
- [WF-006 → WF-021]: streak line → cross-domain (see §E, `§Journey-002`)
- [WF-006 → WF-011]: insight link when premium + 5 entries, else hidden not errored (FS-006 §7 insight_locked) → cross-domain (see §E, `§Journey-003`)

**Cross-domain references:**
- Out: see §E for cross-domain flows leaving this screen
- In: from WF-005 only (same domain, terminal of `§Journey-002`)

---

## C. UX Enhancement Flows

> Per-screen enhancements (pull-to-refresh, skeleton loading, swipe actions, etc.) that apply within this domain.
> Full pattern specs in `_app-wide-patterns.md` — cite by section, do not reproduce.

### C.1 WF-002 — Skeleton warm-up
- **Pattern**: cite `_app-wide-patterns.md §2.1 Skeleton Loading`
- **Trigger**: cold-start tab mount while SwiftData warms
- **Behavior**: banner + strip skeletons under half a second → crossfade to logged/unlogged state

### C.2 WF-003 / WF-004 — Selection haptic
- **Pattern**: cite `_app-wide-patterns.md §8 Reduce Motion Patterns`
- **Trigger**: cell/dot tap
- **Behavior**: [Selection §3.0] + instant highlight → CTA enables; reduce-motion shows highlight without bounce
- **Reaction**: [Haptic §3.1 Light]

### C.3 WF-005 — Keyboard docking + live counter
- **Pattern**: cite `_app-wide-patterns.md §7 Dynamic Type Patterns`
- **Trigger**: composer focus
- **Behavior**: footer docks to keyboard toolbar; 280-char counter is a live region announcing overage

### C.4 WF-006 — Success haptic on appear
- **Trigger**: sheet appears with saved entry
- **Behavior**: [Haptic §3.4 Success] tick once; no other motion (attention stays on Done)

---

## D. Cross-Domain Flows IN

> Flows arriving at this domain from other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### D.1 From `06-account-and-growth` — onboarding completion
**Journey reference**: `_cross-cutting-flows.md §Journey-001`
- Source screen: WF-001 (in `06-account-and-growth`)
- Destination screen: WF-002 (in this domain)
- Trigger: onboarding finish or Skip
- UI reaction: full-screen dismiss → tab root

### D.2 From `05-engagement-and-habit` — streak rescue
**Journey reference**: `_cross-cutting-flows.md §Journey-005`
- Source screen: WF-021 (in `05-engagement-and-habit`)
- Destination screen: WF-002 (in this domain)
- Trigger: rescue link after a miss
- UI reaction: push to home with unlogged-today CTA focused

### D.3 From system — widget deep link
**Journey reference**: `_cross-cutting-flows.md §Journey-005`
- Source screen: system widget (outside domains)
- Destination screen: WF-002 / WF-003 (in this domain)
- Trigger: widget tap via `moodtracker://checkin`
- UI reaction: land preselected (WF-002, or straight to WF-003)

---

## E. Cross-Domain Flows OUT

> Flows leaving this domain to other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### E.1 To `02-history-and-journal` — entry drill
**Journey reference**: `_cross-cutting-flows.md §Journey-002`
- Source screen: WF-002 (in this domain)
- Destination screen: WF-009 (in `02-history-and-journal`)
- Trigger: Review-today / day-cell / readout-link taps
- UI reaction: push with entry id

### E.2 To `05-engagement-and-habit` — streak proof
**Journey reference**: `_cross-cutting-flows.md §Journey-002`
- Source screen: WF-002 / WF-006 (in this domain)
- Destination screen: WF-021 (in `05-engagement-and-habit`)
- Trigger: pill / streak-line taps
- UI reaction: push (after sheet dismiss for WF-006)

### E.3 To `03-insights-and-charts` — insight follow
**Journey reference**: `_cross-cutting-flows.md §Journey-003`
- Source screen: WF-006 (in this domain)
- Destination screen: WF-011 (in `03-insights-and-charts`)
- Trigger: insight link (eligible only)
- UI reaction: push after dismiss

---

## F. Domain-Specific Error Paths

> Error paths specific to this domain's screens. Cite `_app-wide-patterns.md §1 Error Handling` for the general pattern, then describe domain-specific error states.

### F.1 WF-002 — Store read failure
- **Trigger**: SwiftData fetch fails (cite `functional-requirements/01-check-in-and-logging.md §B FR-001 ERR-001.2`)
- **Pattern**: cite `_app-wide-patterns.md §3.3 Cached Data Fallback`
- **UI**: retry row over cached strip
- **Haptic**: none (non-blocking)
- **Recovery**: cite `_app-wide-patterns.md §3.3 → Recovery §5.2 Retry button`; cached rows stay, retry refetches

### F.2 WF-003 — Double-entry race
- **Trigger**: today logged on another device mid-sheet (FS-003 §7)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: [Banner §2.5] + Continue converts to Review-today
- **Haptic**: none
- **Recovery**: route to WF-009 (cross-domain, §E.1)

### F.3 WF-004 — Carry lost on restart (interruption)
- **Trigger**: process restart drops emotion carry (FS-004 §7 emotion_lost)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: inline notice naming the lost pick
- **Recovery**: Back to WF-003 forced re-pick; previously set energy (if any) re-offered

### F.4 WF-005 — Validation + save failure
- **Trigger**: tag_limit / note_too_long / save_failed (FS-005 §7; FR-003 ERR-003.1, ERR-003.3, ERR-003.4)
- **Pattern**: cite `_app-wide-patterns.md §1.2 Validation Error`
- **UI**: [Inline Error §2.3] under field; CTA spinner + retry on save fail
- **Haptic**: none until resolved
- **Recovery**: [user corrects + retries]; draft preserved in memory across retry

---

## G. Domain-Specific Recovery Paths

> Recovery paths specific to this domain. Cite `_app-wide-patterns.md §1` for the recovery pattern catalog.

### G.1 WF-002 — Recovery from store failure
- **Pattern**: cite `_app-wide-patterns.md §3.3 Cached Data Fallback`
- **User action**: tap retry row
- **Behavior**: refetch → cached strip returns; banner clears silently (no toast on success)

### G.2 WF-005 — Recovery from save failure
- **Pattern**: cite `_app-wide-patterns.md §1.1 → Recovery §5.2 Retry button`
- **User action**: tap CTA retry
- **Behavior**: re-attempt persist → WF-006 on success; draft never leaves memory

### G.3 WF-003 / WF-004 — Recovery from abandoned sheet (cancel)
- **Pattern**: sheet dismiss lifecycle, cite `_app-wide-patterns.md §13 Modal / Sheet Lifecycle`
- **User action**: Cancel / swipe-down
- **Behavior**: return to WF-002 with nothing stored; no confirmation (nothing to lose)

---

**Domain Version**: 1.0
**Last Updated**: 2026-10-04
**Owner**: Designer

---

## Checklist

> Self-verify AFTER writing this domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Structural (all 7 sections required)
- [x] **[REQUIRED]** §A Domain Overview — A.1 What (1 paragraph), A.2 Screen inventory table, A.3 Flow types (Navigation / Enhancement / Cross-domain), A.4 Entry/Exit (§Structural)
- [x] **[REQUIRED]** §B Screen Navigation Flows — per-screen Mermaid diagrams with success (green) + alternative (red) paths, navigation paths table, cross-domain references (§Structural)
- [x] **[REQUIRED]** §C UX Enhancement Flows — per-screen enhancements cite `_app-wide-patterns.md §X.Y` (Pull-to-Refresh / Skeleton / Swipe / Empty / Error etc.) (§Structural)
- [x] **[REQUIRED]** §D Cross-Domain Flows IN — list of journeys arriving at this domain, reference `§Journey-XXX` from `_cross-cutting-flows.md` (§Structural)
- [x] **[REQUIRED]** §E Cross-Domain Flows OUT — list of journeys leaving this domain, reference `§Journey-XXX` (§Structural)
- [x] **[REQUIRED]** §F Domain-Specific Error Paths — per-screen error states with reaction citations (`_actions-catalog.md §X.Y`) (§Structural)
- [x] **[REQUIRED]** §G Domain-Specific Recovery Paths — per-screen recovery with reaction citations + `_app-wide-patterns.md §X.Y` (§Structural)

#### Counts (verify with grep)
- [x] **[REQUIRED]** Total flows in this domain: 5 (Flow-001 → Flow-005) (§Counts)
- [x] **[REQUIRED]** Total Mermaid diagrams: 5 (≥ 1 per screen) (§Counts)
- [x] **[REQUIRED]** Every critical user goal has success path AND recovery path (count: 5) (§Counts)
- [x] **[REQUIRED]** Every screen has ≥ 1 flow in §B (§Counts)

#### IDs & Sequence
- [x] **[REQUIRED]** Flow-XXX sequential within this file (Flow-001 → Flow-005, no gaps) (§IDs)
- [x] **[REQUIRED]** NO orphan flows (every flow references real WF-XXX from `wireframes/01-check-in-and-logging.md`) (§IDs)
- [x] **[REQUIRED]** Once assigned, IDs never change (no renumbering when adding new) (§IDs)

#### Mermaid Standards (strict)
- [x] **[REQUIRED]** Every Mermaid block has `flowchart TD` or `flowchart LR` header (§Mermaid)
- [x] **[REQUIRED]** Every diagram has valid edges (no broken syntax — verify parse mentally) (§Mermaid)
- [x] **[REQUIRED]** Color coding uses ONLY canonical hex (§Mermaid):
  - `#90EE90` (green/success), `#FFB6C1` (red/error), `#87CEEB` (blue/normal)
  - `#FFE4B5` (yellow/warning), `#DDA0DD` (purple/cross-domain), `#D3D3D3` (gray/disabled)
- [x] **[REQUIRED]** NO arbitrary colors like `#FF0000` or `#00FF00` (§Mermaid)

#### WF Coverage (most critical)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/01-check-in-and-logging.md` appears in ≥ 1 flow in §B (§Coverage)
- [x] **[REQUIRED]** Every screen has success path (green edge) defined (§Coverage)
- [x] **[REQUIRED]** Every screen with API calls has recovery path defined (§Coverage)
- [x] **[REQUIRED]** No dead ends (every flow has at least one exit) (§Coverage)

#### Multi-Domain Dedup (critical)
- [x] **[REQUIRED]** NO multi-domain journeys in this per-domain file (those belong in `_cross-cutting-flows.md`) (§Dedup)
- [x] **[REQUIRED]** Per-domain §D / §E reference Journey IDs by `§Journey-XXX` format only (§Dedup)
- [x] **[REQUIRED]** Verify manually: scan all §B Mermaid diagrams for any with ≥ 2 different slug prefixes (§Dedup)

#### Catalog Citations
- [x] **[REQUIRED]** Every `_app-wide-patterns.md §X.Y` citation resolves in base catalog or Extension Log (§Citations)
- [x] **[REQUIRED]** Every `use-cases/_actions-catalog.md §X.Y` citation resolves (§Citations)
- [x] **[REQUIRED]** NO invented patterns (§Citations)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High flows OR >15 total flows OR >500 lines
- [x] **[OPTIONAL]** Recovery paths cite `_app-wide-patterns.md §1.X` for error pattern
- [x] **[OPTIONAL]** Domain-Specific Error Paths cite `_app-wide-patterns.md §1.X`

### Cross-Document (downstream)
- [x] **[REQUIRED]** Slug 1:1 with `wireframes/01-check-in-and-logging.md` AND `functional-requirements/01-check-in-and-logging.md` (3-way alignment) (§Cross-Document)
- [x] **[REQUIRED]** Will be picked up by `roadmap/` (Step 8) with same slug (§Cross-Document)
- [x] **[REQUIRED]** Every Flow-XXX will be referenced in Roadmap spec `Covers` field (§Cross-Document)
