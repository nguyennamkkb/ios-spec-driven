# MoodTracker — Wireframes

> **Master Index** — read first.
> Per-screen wireframes live in `./wireframes/` (1 FS = 1 WF).
> Common component catalog: `./wireframes/_common-components.md`.
> App-wide patterns (a11y / responsive / dark mode / assets / Figma): `./wireframes/_app-wide-patterns.md`.
> Asset registry (image briefs, `AST-XXX`): `./wireframes/_asset-registry.md`.

---

## §0. Document Conventions

| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `WF-XXX` | Wireframe Screen | Sequential 001–027, globally unique, never renumbered | WF-005 |
| **Archetype** | One of: Discovery / Action / Consumption / Management / Social | Defines zone semantics per `Archetype Zone Override Table` | Action |
| **Density** | Dense (6+ zones) / Medium (3-5) / Light (1-2) | Drives variant requirement | Medium |
| **VH** | Visual Hierarchy | #1 / #2 / #3 / #4 — eye-priority order | #1 = instrument |
| **Zone** | Content zone | A (Hero) / B (Engagement) / C (Discovery) / D (Utility) — semantics depend on archetype | Zone A |

**Stable IDs**: once assigned, never change. WF numbers run 001–027 consecutive (FS numbers have deferred gaps, so WF follows allocation order = PRD §8 order, not FS digits).

**Token aliases (Stage-5 declared openly):** per-screen files cite component tokens ONLY in this closed form — `${action.primary}`, `${surface.page}`, `${surface.card}`, `${surface.section}`, `${text.primary}`, `${text.secondary}`, `${border.hairline}`, `${type.body}`, `${type.headline}`, `${radius.card}`, `${mood.scale}` — each alias resolves to its `Design_Direction.md` §5 VD Annex token (VD-001, derive). Never hardcode hex. Never invent an alias outside this list.

**Design System**: VD-001 / Thumb Instrument (derive) — matches state `design_system`.

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | MoodTracker |
| Design System Selected | VD-001 / Thumb Instrument (derive, `Design_Direction.md` §5 VD Annex) |
| Primary Device Target | iPhone, iOS 17.0+ |
| Secondary Device Targets | iPad (optimized portrait/landscape) |
| Total Screens (auto-count) | 27 |
| Screen Archetype Distribution | 13 Action, 5 Discovery, 5 Consumption, 4 Management, 0 Social |
| Screen Density Distribution | 0 Dense, 12 Medium, 15 Light |
| Last Updated | 2026-10-15 |
| Status | Draft |

---

## §2. Domain Map

> One wireframe file per FS screen (1:1). **Slug 1:1 with `functional-requirements/`, `ux-flows/`, `roadmap/`** (PRD feature-group order).

| # | File | Domain | Source PRD § | Screens Owned | Primary Archetype | Owner |
|---|------|--------|---------------|---------------|--------------------|-------|
| 01 | `wireframes/01-splash.md` | (system) | §5 | 1 (WF-001) | Consumption | orchestrator |
| 02 | `wireframes/02-onboarding-welcome.md` | onboarding | §5 | 1 (WF-002) | Action | batch-A |
| 03 | `wireframes/03-onboarding-first-check-in.md` | onboarding | §5 | 1 (WF-003) | Action | batch-A |
| 04 | `wireframes/04-onboarding-notification.md` | onboarding | §5 | 1 (WF-004) | Action | batch-A |
| 05 | `wireframes/05-home-today.md` | logging-core | §5 | 1 (WF-005) | Action | batch-A |
| 06 | `wireframes/06-history-calendar.md` | history-calendar | §5 | 1 (WF-006) | Discovery | batch-A |
| 07 | `wireframes/07-trends.md` | history-calendar | §5 | 1 (WF-007) | Consumption | batch-A |
| 08 | `wireframes/08-insights.md` | insights-correlations | §5 | 1 (WF-008) | Discovery | batch-B |
| 09 | `wireframes/09-correlation-detail.md` | insights-correlations | §5 | 1 (WF-009) | Consumption | batch-B |
| 10 | `wireframes/10-export-report-config.md` | export-sharing | §5 | 1 (WF-010) | Action | batch-B |
| 11 | `wireframes/11-settings.md` | settings-data | §5 | 1 (WF-011) | Management | batch-B |
| 12 | `wireframes/12-data-management.md` | settings-data | §5 | 1 (WF-012) | Management | batch-B |
| 13 | `wireframes/13-subscription-paywall.md` | subscription-paywall | §5 | 1 (WF-013) | Action | batch-C |
| 14 | `wireframes/14-premium-unlocked-success.md` | subscription-paywall | §5 | 1 (WF-014) | Consumption | batch-C |
| 15 | `wireframes/15-reminder-config.md` | engagement-reminders | §5 | 1 (WF-015) | Management | batch-C |
| 16 | `wireframes/16-theme-picker.md` | settings-data | §5 | 1 (WF-016) | Discovery | batch-C |
| 17 | `wireframes/17-language-picker.md` | settings-data | §5 | 1 (WF-017) | Discovery | batch-C |
| 18 | `wireframes/18-privacy-lock-setup.md` | privacy-security | §5 | 1 (WF-018) | Action | batch-C |
| 19 | `wireframes/19-apple-health-connect.md` | integrations-widgets | §5 | 1 (WF-019) | Action | batch-C |
| 20 | `wireframes/20-widget-config.md` | integrations-widgets | §5 | 1 (WF-020) | Management | batch-D |
| 21 | `wireframes/21-notification-landing.md` | engagement-reminders | §5 | 1 (WF-021) | Action | batch-D |
| 22 | `wireframes/22-onboarding-value-reel.md` | onboarding | §5 | 1 (WF-022) | Action | batch-D |
| 23 | `wireframes/23-onboarding-goal-select.md` | onboarding | §5 | 1 (WF-023) | Action | batch-D |
| 24 | `wireframes/24-onboarding-reminder-time.md` | onboarding | §5 | 1 (WF-024) | Action | batch-D |
| 25 | `wireframes/25-onboarding-theme-teaser.md` | onboarding | §5 | 1 (WF-025) | Action | batch-D |
| 26 | `wireframes/26-onboarding-paywall-entry.md` | onboarding | §5 | 1 (WF-026) | Action | batch-D |
| 27 | `wireframes/27-onboarding-done.md` | onboarding | §5 | 1 (WF-027) | Action | batch-D |

**Reading order** = PRD §8 screen order (WF number order).

### State Crosswalk

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

---

## §3. Screen Inventory Summary

| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner FS-XXX | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |
|------------------|-------------|-----------|---------|--------|----------|----------|----------|-------------|----------------|
| WF-001 | Splash | Consumption | Light | (system) | FS-001 | — | — | — | — |
| WF-002 | Onboarding Welcome (OB-1) | Action | Light | onboarding | FS-002 | UC-011 | EI-005 | F-024 | (deferred to Stage 6) |
| WF-003 | Onboarding First Check-In (OB-2) | Action | Light | onboarding | FS-003 | UC-011 | EI-001 | F-026 | (deferred to Stage 6) |
| WF-004 | Onboarding Notification (OB-3) | Action | Light | onboarding | FS-004 | UC-010 | EI-005 | F-027 | (deferred to Stage 6) |
| WF-005 | Home Today | Action | Medium | logging-core | FS-005 | UC-001 | EI-001 | F-001 | (deferred to Stage 6) |
| WF-006 | History Calendar | Discovery | Medium | history-calendar | FS-008 | UC-005 | EI-004 | F-007 | (deferred to Stage 6) |
| WF-007 | Trends | Consumption | Medium | history-calendar | FS-010 | UC-006 | EI-004 | F-012 | (deferred to Stage 6) |
| WF-008 | Insights | Discovery | Medium | insights-correlations | FS-011 | UC-007 | EI-004 | F-014 | (deferred to Stage 6) |
| WF-009 | Correlation Detail | Consumption | Medium | insights-correlations | FS-012 | UC-008 | EI-004 | F-016 | (deferred to Stage 6) |
| WF-010 | Export Report Config | Action | Medium | export-sharing | FS-014 | UC-009 | EI-008 | F-019 | (deferred to Stage 6) |
| WF-011 | Settings | Management | Medium | settings-data | FS-016 | UC-016 | EI-008 | F-041 | (deferred to Stage 6) |
| WF-012 | Data Management | Management | Medium | settings-data | FS-017 | UC-016 | EI-008 | F-044 | (deferred to Stage 6) |
| WF-013 | Subscription Paywall | Action | Medium | subscription-paywall | FS-018 | UC-015 | EI-007 | F-038 | (deferred to Stage 6) |
| WF-014 | Premium Unlocked Success | Consumption | Light | subscription-paywall | FS-019 | UC-015 | EI-007 | F-040 | (deferred to Stage 6) |
| WF-015 | Reminder Config | Management | Medium | engagement-reminders | FS-020 | UC-010 | EI-008 | F-021 | (deferred to Stage 6) |
| WF-016 | Theme Picker | Discovery | Light | settings-data | FS-021 | UC-016 | EI-008 | F-042 | (deferred to Stage 6) |
| WF-017 | Language Picker | Discovery | Light | settings-data | FS-022 | UC-016 | EI-008 | F-043 | (deferred to Stage 6) |
| WF-018 | Privacy Lock Setup | Action | Light | privacy-security | FS-023 | UC-012 | EI-008 | F-033 | (deferred to Stage 6) |
| WF-019 | Apple Health Connect | Action | Medium | integrations-widgets | FS-024 | UC-013 | EI-008 | F-035 | (deferred to Stage 6) |
| WF-020 | Widget Config | Management | Light | integrations-widgets | FS-025 | UC-014 | EI-001 | F-036 | (deferred to Stage 6) |
| WF-021 | Notification Landing | Action | Light | engagement-reminders | FS-026 | UC-010 | EI-010 | F-023 | (deferred to Stage 6) |
| WF-022 | Onboarding Value Reel (OB-4) | Action | Light | onboarding | FS-029 | UC-011 | EI-005 | F-025 | (deferred to Stage 6) |
| WF-023 | Onboarding Goal Select (OB-5) | Action | Light | onboarding | FS-030 | UC-018 | EI-005 | F-028 | (deferred to Stage 6) |
| WF-024 | Onboarding Reminder Time (OB-6) | Action | Light | onboarding | FS-031 | UC-010 | EI-005 | F-029 | (deferred to Stage 6) |
| WF-025 | Onboarding Theme Teaser (OB-7) | Action | Light | onboarding | FS-032 | UC-018 | EI-005 | F-030 | (deferred to Stage 6) |
| WF-026 | Onboarding Paywall Entry (OB-8) | Action | Light | onboarding | FS-033 | UC-015 | EI-005 | F-031 | (deferred to Stage 6) |
| WF-027 | Onboarding Done (OB-9) | Action | Light | onboarding | FS-034 | UC-011 | EI-005 | F-032 | (deferred to Stage 6) |

**Owner UC / EI / F** resolve to `PRD.md §5`, `Design_Direction.md` §2 EI Annex, `feature-screens/_function-map.md`. **FR (back-fill)** stays empty — Stage 6 writes it.

---

## §4. Reading Order + Gate Results

Designer/Developer/Agent order: `_common-components.md` → `_app-wide-patterns.md` → `_asset-registry.md` → one `NN-[slug].md` per target screen. Agents: `Wireframes.md` §1 + §2 only, then the single per-screen file. Do NOT load every per-screen file.

UX Direction Gate results: 27/27 Approve recorded in per-screen §F with research-law cites (batches A–D; 0 loop-backs). Machine gate: `validate_wireframe.py` BARE 0 failures, run recorded 2026-10-15.

---

## §5. Checklist

> Template checklist — ticked honestly after the gate run.

- [x] **[REQUIRED]** Master file ≤ 200 lines; §0–§6 present; §2 one row per file; §3 one row per WF with Owner FS/UC/EI/F (§5)
- [x] **[REQUIRED]** Design system VD-001 declared here, in state `design_system`, and atop every per-screen file (§5)
- [x] **[REQUIRED]** WF-001..WF-027 consecutive, globally unique; one FS per WF; all 27 FS covered; 9 onboarding rows named OB-1..OB-9 (§5)
- [x] **[REQUIRED]** All per-screen files carry §A–§G; §F cites a research law per decision; §G 15-item block with the 4 machine labels (§5)
- [x] **[REQUIRED]** Machine gate BARE clean + run recorded; FS §1 back-fill landed (handoff re-run `--allow-backfill` clean) (§5)

---

## §6. Document Version

**Version**: 2.0 (split from the start; 1 FS = 1 WF)
**Last Updated**: 2026-10-15
**Status**: Draft
**Dependencies**: `PRD.md` (§5), `Design_Direction.md` §§1–3, `Feature_Screen.md` (`FS-XXX`)
**Sister files**: `./wireframes/_common-components.md`, `./wireframes/_app-wide-patterns.md`, `./wireframes/_asset-registry.md`, `./wireframes/NN-*.md`
