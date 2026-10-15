# Moodtracker — Wireframes

> Master index. Scope of this pass (user-approved 2026-10-15): Splash + first-run + Home (`WF-001`–`WF-007`, 1:1 with `FS-001`–`FS-007`). Per-screen files under `./wireframes/`. Common components: `./wireframes/_common-components.md`. App-wide patterns: `./wireframes/_app-wide-patterns.md`. Asset registry: `./wireframes/_asset-registry.md`.

---

## §0. Document Conventions

| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `WF-XXX` | Wireframe Screen | Sequential, globally unique, never renumbered | `WF-004` |
| **Archetype** | One of: Discovery / Action / Consumption / Management / Social | Defines zone semantics per the Archetype Zone Override Table | Action |
| **Density** | Dense (6+ zones) / Medium (3-5) / Light (1-2) | Drives variant requirement | Light |
| **VH** | Visual Hierarchy | #1 / #2 / #3 / #4 — eye-priority order | #1 = hero |
| **Zone** | Content zone | A / B / C / D — semantics depend on archetype | Zone A |

**Stable IDs**: once assigned, never change. **Token paths**: wireframes stay token-blind at this stage (neutrality); `${token.path}` mapping lands at UI Design.

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | Moodtracker |
| Design System Selected | VD-001 Honest Playful (Derive — `Design_Direction.md` §5 VD Annex, approved 2026-10-15) |
| Primary Device Target | iPhone, iOS 26.0 |
| Secondary Device Targets | none at launch (PRD §7.1) |
| Total Screens (auto-count) | 7 (`WF-001`–`WF-007`) |
| Screen Archetype Distribution | 6 Action, 1 Consumption |
| Screen Density Distribution | 6 Light, 1 Medium |
| Last Updated | 2026-10-15 |
| Status | In Review |

---

## §2. Domain Map

| # | File | Domain | Source PRD § | Screens Owned | Primary Archetype | Owner |
|---|------|--------|---------------|---------------|-------------------|-------|
| 01 | `wireframes/01-launch.md` | First-run | §5 | 1 (`WF-001`) | Consumption | `FS-001` |
| 02 | `wireframes/02-value-intro.md` | First-run | §5 | 1 (`WF-002`) | Action | `FS-002` |
| 03 | `wireframes/03-local-profile-create.md` | First-run | §5 | 1 (`WF-003`) | Action | `FS-003` |
| 04 | `wireframes/04-reminder-window.md` | First-run | §5 | 1 (`WF-004`) | Action | `FS-004` |
| 05 | `wireframes/05-notification-rationale.md` | First-run | §5 | 1 (`WF-005`) | Action | `FS-005` |
| 06 | `wireframes/06-analytics-consent.md` | First-run | §5 | 1 (`WF-006`) | Action | `FS-006` |
| 07 | `wireframes/07-today-home.md` | Home | §5 | 1 (`WF-007`) | Action | `FS-007` |

**Reading order** = PRD §8 screen order (WF number order).

### State Crosswalk

| FS §6 (6) | WF 7 states |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

### Upstream Anchor trace table (emitted before §B composition)

| WF (to allocate) | FS screen | Owner FS-XXX | Source UC (PRD §5) | Source EI (DD §2) | Owner F-XXX (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| `WF-001` | Launch | `FS-001` | `UC-001` | `EI-007` | `F-007` | Consumption | IMMEDIATE: verdict; SECONDARY: wordmark; RARE: caption |
| `WF-002` | Value Intro | `FS-002` | `UC-001` | `EI-003` | `F-001` | Action | IMMEDIATE: hero; CONTEXTUAL: promise + CTA |
| `WF-003` | Local Profile Create | `FS-003` | `UC-002` | `EI-007` | `F-002`, `F-006` | Action | IMMEDIATE: field; CONTEXTUAL: selector + Save; SECONDARY: reassurance + Skip |
| `WF-004` | Reminder Window | `FS-004` | `UC-003` | `EI-007` | `F-003`, `F-006` | Action | IMMEDIATE: picker; SECONDARY: note + Skip; CONTEXTUAL: Save |
| `WF-005` | Notification Rationale | `FS-005` | `UC-004` | `EI-004` | `F-004` | Action | IMMEDIATE: reason; CONTEXTUAL: Continue; SECONDARY: Not now |
| `WF-006` | Analytics Consent | `FS-006` | `UC-005` | `EI-004` | `F-005` | Action | IMMEDIATE: consequence; CONTEXTUAL: Allow + Decline (tie) |
| `WF-007` | Today Home | `FS-007` | `UC-008`, `UC-018` | `EI-001`, `EI-002` | `F-008`, `F-009` | Action | IMMEDIATE: stage; CONTEXTUAL: Begin; SECONDARY: strip + entries |

---

## §3. Screen Inventory Summary

| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner FS-XXX | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |
|------------------|-------------|-----------|---------|--------|----------|----------|----------|-------------|----------------|
| `WF-001` | Launch | Consumption | Light | First-run | `FS-001` | `UC-001` | `EI-007` | `F-007` | (deferred to Stage 6) |
| `WF-002` | Value Intro | Action | Light | First-run | `FS-002` | `UC-001` | `EI-003` | `F-001` | (deferred to Stage 6) |
| `WF-003` | Local Profile Create | Action | Light | First-run | `FS-003` | `UC-002` | `EI-007` | `F-002`, `F-006` | (deferred to Stage 6) |
| `WF-004` | Reminder Window | Action | Light | First-run | `FS-004` | `UC-003` | `EI-007` | `F-003`, `F-006` | (deferred to Stage 6) |
| `WF-005` | Notification Rationale | Action | Light | First-run | `FS-005` | `UC-004` | `EI-004` | `F-004` | (deferred to Stage 6) |
| `WF-006` | Analytics Consent | Action | Light | First-run | `FS-006` | `UC-005` | `EI-004` | `F-005` | (deferred to Stage 6) |
| `WF-007` | Today Home | Action | Medium | Home | `FS-007` | `UC-008`, `UC-018` | `EI-001`, `EI-002` | `F-008`, `F-009` | (deferred to Stage 6) |

---

## §4. UX Direction Gate Results

| WF | Walkthrough coverage | Check status | Approved composition |
|----|---------------------|--------------|----------------------|
| `WF-001` | routing path + safe-default recovery | check complete, research laws cited | Approve (§F in `01-launch.md`) |
| `WF-002` | view → read → tap path | check complete, research laws cited | Approve (§F in `02-value-intro.md`) |
| `WF-003` | form path + redisplay + inline recovery | check complete, research laws cited | Approve (§F in `03-local-profile-create.md`) |
| `WF-004` | choice path + default + retry | check complete, research laws cited | Approve (§F in `04-reminder-window.md`) |
| `WF-005` | verdict path + soft-block recovery | check complete, research laws cited | Approve (§F in `05-notification-rationale.md`) |
| `WF-006` | tied-verdict path + held-verdict recovery | check complete, research laws cited | Approve (§F in `06-analytics-consent.md`) |
| `WF-007` | home paths + read-failure recovery | check complete, research laws cited | Approve (§F in `07-today-home.md`) |

---

## §5. Checklist status

`validate_wireframe.py` BARE: **0 failures** (run recorded in `state.validator_runs`). All per-screen files carry §§A–G, 7 states, touch-target rows, the 4 machine-checked §G labels, `**Screen**: WF-XXX` markers, and law-cited §F Approve decisions. Registry: 6/6 `AST-XXX` blocks valid, all carriers briefed.

## §6. Document Version

**Version**: 2.0 (split from the start)
**Last Updated**: 2026-10-15
**Status**: In Review
**Dependencies**: `PRD.md` (§5 Product Truth), `Design_Direction.md` §§1–3 (approved Concept-A), `Feature_Screen.md` (`FS-001`–`FS-007`)
