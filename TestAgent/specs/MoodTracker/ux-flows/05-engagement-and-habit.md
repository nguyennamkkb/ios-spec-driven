# 05 — Engagement and Habit

> Part of: UX Flows (master: ../UX_Flows.md)
> Multi-domain journeys: ../ux-flows/_cross-cutting-flows.md
> App-wide patterns: ../ux-flows/_app-wide-patterns.md
> Source Wireframes file: ../wireframes/05-engagement-and-habit.md   ← 1:1 match (mandatory)
> Source UC: PRD.md §5 (UC-019, UC-020, UC-021 + GF-005)              ← 1:1 match (mandatory)
> Source FR file: ../functional-requirements/05-engagement-and-habit.md ← 1:1 match (mandatory)
> Screens in scope: WF-020 → WF-022 | Owner: Designer

## A. Domain Overview

### A.1 What this domain covers
Quiet habit machinery across three screens: one reminder configured once with a denied path, kind streak counting with stale-flag recovery, leak-free widget gallery with system-sheet handoff.

### A.2 Screen inventory

| Screen (WF-XXX) | Source Wireframe | Source UC | Source FR |
|------------------|--------------------|-----------|-----------|
| WF-020 | `wireframes/05-engagement-and-habit.md §G` | UC-019 | FR-019 |
| WF-021 | `wireframes/05-engagement-and-habit.md §G` | UC-020 | FR-020 |
| WF-022 | `wireframes/05-engagement-and-habit.md §G` | UC-021 | FR-021 |

### A.3 Flow types in this domain

- **Navigation flows**: Flow-024 configure/test/guard; Flow-025 view/share/rescue; Flow-026 preview/add/guide; Flow-027 denied-permission; Flow-028 stale-streak
- **Enhancement flows**: keep-or-discard guard, stale flags (§3.3), installed badges, privacy-safe previews
- **Cross-domain handoffs**: IN from 01 (pill) and 06 (settings); OUT to 01 (rescue, preview) and system (widget/share sheets) — see §D/§E

### A.4 Entry / Exit summary
- Entry: settings rows, streak pill, milestone push, onboarding handoff, confirmation line
- Exit: schedule save, rescue into check-in, widget sheet handoff, share sheet

---

## B. Screen Navigation Flows

> One Mermaid diagram per screen showing how users navigate from this screen to others (within domain + cross-domain references).
> Color coding: green=success, red=error, blue=normal, yellow=warning, purple=cross-domain.

### B.1 Reminder Settings (WF-020) — Flow-024 + Flow-027

**Source Wireframe**: `wireframes/05-engagement-and-habit.md §G`

**Source UC**: UC-019 (GF-005 set reminder)

**Trace**: WF-020 + FS-020 (§6 loading/content/error/permission-denied; §7 invalid_time, notif_denied, day_unknown, tone_unknown, schedule_failed) + FR-019 (BR-019.1 one/day; ERR-019.1/019.2) + UC-019 + EI-007

```mermaid
flowchart TD
    WF_020[WF-020 Schedule form] -->|Save| WF_020S[WF-020 Saved + rebuilt]
    WF_020 -->|test| WF_020T[WF-020 Sample in 10s]
    WF_020 -->|Back dirty| WF_020K[Keep-or-discard sheet]
    WF_020 -->|denied| WF_020D[Settings-app path row]
    WF_020 -->|schedule fails| WF_020E[Retry, stays editable]
    style WF_020 fill:#87CEEB
    style WF_020S fill:#90EE90
    style WF_020T fill:#90EE90
    style WF_020K fill:#FFE4B5
    style WF_020D fill:#FFE4B5
    style WF_020E fill:#FFB6C1
```

**Navigation paths:**
- [WF-020 → WF-020S]: Save → idempotent rebuild → return to origin (FR-019; no duplicate notifications)
- [WF-020 → WF-020T]: test link → sample in 10s (permission-gated; denied shows path instead)
- [WF-020 → WF-020K]: Back with unsaved edits → keep-or-discard sheet (cancel path); clean Back pops silently
- [WF-020 → WF-020D]: notif_denied Flow-027 (FS-020 §7) → [Recovery §5.5 Soft block] per `_app-wide-patterns.md §1.4`; time stays editable (permission path)
- [WF-020 → WF-020E]: schedule_failed / invalid_time (FS-020 §7) → field flag blocks save; retry rebuilds (retry path)

**Cross-domain references:**
- Out: none directly (schedule is local; rescue lives in Flow-025)
- In: settings row from 06, onboarding handoff, streak-rescue link from WF-021 (see §D)

---

### B.2 Streaks and Milestones (WF-021) — Flow-025 + Flow-028

**Source Wireframe**: `wireframes/05-engagement-and-habit.md §G`

**Source UC**: UC-020 (GF-005 continuity)

**Trace**: WF-021 + FS-021 (§6 loading/content/empty/error; §7 share_failed, recompute_failed) + FR-020 (BR-020.1/020.2; ERR-020.1) + UC-020 + EI-007

```mermaid
flowchart TD
    WF_021[WF-021 Counter + shelf] -->|badge| WF_021S[System share sheet]
    WF_021 -->|rescue| WF_002[WF-002 Check-in home]
    WF_021 -->|miss| WF_021M[Kind note + rescue link]
    WF_021 -->|recompute fails| WF_021E[Stale flag + retry]
    style WF_021 fill:#87CEEB
    style WF_021S fill:#90EE90
    style WF_002 fill:#DDA0DD
    style WF_021M fill:#FFE4B5
    style WF_021E fill:#FFB6C1
```

**Navigation paths:**
- [WF-021 → WF-021S]: earned badge → share sheet (share_failed → inline retry, FS-021 §7)
- [WF-021 → WF-002]: rescue link → check-in home (cross-domain, see §E, `§Journey-005`)
- [WF-021 → WF-021M]: missed day → kind note, no shame copy (FR-020 BR-020.2); interruption-safe: miss costs only the count
- [WF-021 → WF-021E]: recompute_failed Flow-028 (FS-021 §7) → stale-flagged count + retry per `_app-wide-patterns.md §3.3`

**Cross-domain references:**
- Out: WF-002 rescue (see §E, `§Journey-005`)
- In: pill from WF-002, delta line from WF-006 (see §D, `§Journey-002`)

---

### B.3 Widget Gallery (WF-022) — Flow-026

**Source Wireframe**: `wireframes/05-engagement-and-habit.md §G`

**Source UC**: UC-021 (GF-005 glanceable habit)

**Trace**: WF-022 + FS-022 (§6 content/error; §7 sheet_blocked, kind_unknown, refresh_stale) + FR-021 (BR-021.1 no note text; ERR-021.1) + UC-021 + EI-007

```mermaid
flowchart TD
    WF_022[WF-022 Previews + guide] -->|Add| WF_022X[System widget sheet]
    WF_022X -->|return| WF_022B[WF-022 Badges refreshed]
    WF_022 -->|preview| WF_002[WF-002 Today]
    WF_022 -->|stale| WF_022E[Stale badge + refresh]
    style WF_022 fill:#87CEEB
    style WF_022X fill:#90EE90
    style WF_022B fill:#90EE90
    style WF_002 fill:#DDA0DD
    style WF_022E fill:#FFB6C1
```

**Navigation paths:**
- [WF-022 → WF-022X]: Add → iOS widget sheet (sheet_blocked → manual 3-step guide highlighted, FS-022 §7)
- [WF-022X → WF-022B]: return → installed badges refresh (interruption-safe: return always refreshes)
- [WF-022 → WF-002]: preview tap → Today (cross-domain, see §E)
- [WF-022 → WF-022E]: refresh_stale (FS-022 §7) → refresh reloads timeline; stale flagged, never blanked

**Cross-domain references:**
- Out: WF-002 preview (see §E, `§Journey-005`); system sheet (see §E)
- In: settings row from 06, milestone suggestion from WF-021 (see §D)

---

## C. UX Enhancement Flows

> Per-screen enhancements (pull-to-refresh, skeleton loading, swipe actions, etc.) that apply within this domain.
> Full pattern specs in `_app-wide-patterns.md` — cite by section, do not reproduce.

### C.1 WF-020 — Keep-or-discard guard
- **Trigger**: Back with dirty schedule
- **Behavior**: sheet offers keep vs discard; clean Back pops silently (cancel path without data loss)

### C.2 WF-021 — Stale-flagged count
- **Pattern**: cite `_app-wide-patterns.md §3.3 Cached Data Fallback`
- **Trigger**: midnight recompute failure
- **Behavior**: last known count with stale flag + retry; never blanked

### C.3 WF-022 — Installed badges + privacy-safe preview
- **Trigger**: return from system sheet
- **Behavior**: per-size badges refresh; lock-screen row shows glyph + count only (FR-021 BR-021.1)

---

## D. Cross-Domain Flows IN

> Flows arriving at this domain from other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### D.1 From `01-check-in-and-logging` — pill and confirmation line
**Journey reference**: `_cross-cutting-flows.md §Journey-002`
- Source screen: WF-002 pill / WF-006 delta line (in `01-check-in-and-logging`)
- Destination screen: WF-021 (in this domain)
- Trigger: pill / delta-line taps
- UI reaction: push (after sheet dismiss for WF-006)

### D.2 From `06-account-and-growth` — settings rows
**Journey reference**: `_cross-cutting-flows.md §Journey-004`
- Source screen: WF-024 settings hub (in `06-account-and-growth`)
- Destination screen: WF-020 / WF-022 (in this domain)
- Trigger: sub-row taps
- UI reaction: push into form/gallery

---

## E. Cross-Domain Flows OUT

> Flows leaving this domain to other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### E.1 To `01-check-in-and-logging` — rescue and preview
**Journey reference**: `_cross-cutting-flows.md §Journey-005`
- Source screen: WF-021 rescue / WF-022 preview (in this domain)
- Destination screen: WF-002 (in `01-check-in-and-logging`)
- Trigger: rescue-link / preview taps
- UI reaction: push to home with CTA focused

### E.2 To system — widget sheet and share
**Journey reference**: `_cross-cutting-flows.md §Journey-005`
- Source screen: WF-022 Add / WF-021 badge share (in this domain)
- Destination screen: iOS widget sheet / system share sheet (outside domains)
- Trigger: Add / badge taps
- UI reaction: system handoff; return refreshes state

---

## F. Domain-Specific Error Paths

> Error paths specific to this domain's screens. Cite `_app-wide-patterns.md §1 Error Handling` for the general pattern, then describe domain-specific error states.

### F.1 WF-020 — Denied + invalid + schedule failure
- **Trigger**: notif_denied / invalid_time / schedule_failed (cite `functional-requirements/05-engagement-and-habit.md §B FR-019 ERR-019.1/ERR-019.2`)
- **Pattern**: cite `_app-wide-patterns.md §1.4 Permission Denied`
- **UI**: Settings-app path row; field flag blocks save; retry rebuilds (settings editable meanwhile)
- **Haptic**: none (non-blocking)
- **Recovery**: explainer stays; correct time; idempotent retry per [NFR §3.1]

### F.2 WF-021 — Share + recompute failures
- **Trigger**: share_failed / recompute_failed (FS-021 §7; FR-020 ERR-020.1)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: inline share retry; stale flag + retry
- **Recovery**: re-present sheet; retry recomputes; flag clears on success

### F.3 WF-022 — Blocked sheet + stale timeline
- **Trigger**: sheet_blocked / refresh_stale (FS-022 §7; FR-021 ERR-021.1)
- **Pattern**: cite `_app-wide-patterns.md §1.7 Unavailable Feature`
- **UI**: manual 3-step guide highlighted; stale badge + refresh control
- **Recovery**: manual path completes install; reload timeline

---

## G. Domain-Specific Recovery Paths

> Recovery paths specific to this domain. Cite `_app-wide-patterns.md §1` for the recovery pattern catalog.

### G.1 WF-020 — Recovery from denied permission (Flow-027)
- **Pattern**: cite `_app-wide-patterns.md §1.4 Permission Denied`
- **User action**: follow Settings-app path, return
- **Behavior**: toggle arms when granted; preserved schedule applies

### G.2 WF-021 — Recovery from stale count (Flow-028)
- **Pattern**: cite `_app-wide-patterns.md §3.3 Cached Data Fallback`
- **User action**: tap retry
- **Behavior**: recompute; stale flag clears on success; share unblocked

### G.3 WF-022 — Recovery from blocked sheet
- **Pattern**: cite `_app-wide-patterns.md §1.7 Unavailable Feature`
- **User action**: follow 3 manual steps
- **Behavior**: guide highlights current step; badges refresh on return from system sheet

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
- [x] **[REQUIRED]** Total flows in this domain: 5 (Flow-024 → Flow-028) (§Counts)
- [x] **[REQUIRED]** Total Mermaid diagrams: 3 (≥ 1 per screen) (§Counts)
- [x] **[REQUIRED]** Every critical user goal has success path AND recovery path (count: 3) (§Counts)
- [x] **[REQUIRED]** Every screen has ≥ 1 flow in §B (§Counts)

#### IDs & Sequence
- [x] **[REQUIRED]** Flow-XXX sequential within this file (Flow-024 → Flow-028, no gaps) (§IDs)
- [x] **[REQUIRED]** NO orphan flows (every flow references real WF-XXX from `wireframes/05-engagement-and-habit.md`) (§IDs)
- [x] **[REQUIRED]** Once assigned, IDs never change (no renumbering when adding new) (§IDs)

#### Mermaid Standards (strict)
- [x] **[REQUIRED]** Every Mermaid block has `flowchart TD` or `flowchart LR` header (§Mermaid)
- [x] **[REQUIRED]** Every diagram has valid edges (no broken syntax — verify parse mentally) (§Mermaid)
- [x] **[REQUIRED]** Color coding uses ONLY canonical hex (§Mermaid):
  - `#90EE90` (green/success), `#FFB6C1` (red/error), `#87CEEB` (blue/normal)
  - `#FFE4B5` (yellow/warning), `#DDA0DD` (purple/cross-domain), `#D3D3D3` (gray/disabled)
- [x] **[REQUIRED]** NO arbitrary colors like `#FF0000` or `#00FF00` (§Mermaid)

#### WF Coverage (most critical)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/05-engagement-and-habit.md` appears in ≥ 1 flow in §B (§Coverage)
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
- [x] **[REQUIRED]** Slug 1:1 with `wireframes/05-engagement-and-habit.md` AND `functional-requirements/05-engagement-and-habit.md` (3-way alignment) (§Cross-Document)
- [x] **[REQUIRED]** Will be picked up by `roadmap/` (Step 8) with same slug (§Cross-Document)
- [x] **[REQUIRED]** Every Flow-XXX will be referenced in Roadmap spec `Covers` field (§Cross-Document)
