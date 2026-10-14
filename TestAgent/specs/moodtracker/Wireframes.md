# MoodTracker — Wireframes

> **Master Index** — read first.
> Per-screen wireframes live in `./wireframes/` (1 FS = 1 WF).
> Common component catalog: `./wireframes/_common-components.md`.
> App-wide patterns (a11y / responsive / dark mode / assets / Figma): `./wireframes/_app-wide-patterns.md`.
> Asset registry (image briefs, `AST-XXX`): `./wireframes/_asset-registry.md` (1 app-wide row `AST-001` + Coverage mapping every FS §3 imagery role; no per-screen image slots drawn).

## §0. Document Conventions

| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `WF-XXX` | Wireframe Screen | Sequential, globally unique, never renumbered | WF-005 |
| **Archetype** | One of: Discovery / Action / Consumption / Management / Social | Defines zone semantics per the skill Archetype Zone Override Table | Action |
| **Density** | Dense (6+ zones) / Medium (3-5) / Light (1-2) | Drives variant requirement | Medium |
| **VH** | Visual Hierarchy | #1 / #2 / #3 / #4 — eye-priority order | #1 = stamp surface |
| **Zone** | Content zone | A / B / C / D — semantics depend on archetype | Zone B |

**Stable IDs**: once assigned, never change. **Token paths**: bound when the Stage-3 VD-001 record is applied downstream; no paths invented here, no hardcoded hex anywhere in this set.

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | MoodTracker |
| Design System Selected | VD-001 Quiet Clinical Reel (derive, `Design_Direction.md` §5 VD Annex) |
| Primary Device Target | iPhone, iOS 17.0+ |
| Secondary Device Targets | iPad (optimized portrait/landscape) |
| Total Screens (auto-count) | 34 (WF-001..WF-034) |
| Screen Archetype Distribution | 19 Action, 5 Discovery, 6 Consumption, 4 Management, 0 Social |
| Screen Density Distribution | 0 Dense, 23 Medium, 11 Light |
| Last Updated | 2026-10-14 |
| Status | Draft |

## §2. Domain Map

| # | File | Domain | Source PRD § | Screens Owned | Primary Archetype | Owner |
|---|------|--------|---------------|---------------|--------------------|-------|
| 01 | `wireframes/01-splash.md` | (system) | §5 | 1 (WF-001) | Consumption | FS-001 |
| 02 | `wireframes/02-onboarding-welcome.md` | (system) | §5 | 1 (WF-002) | Action | FS-002 |
| 03 | `wireframes/03-onboarding-first-check-in.md` | Onboarding | §5 | 1 (WF-003) | Action | FS-003 |
| 04 | `wireframes/04-onboarding-notification.md` | Onboarding | §5 | 1 (WF-004) | Action | FS-004 |
| 05 | `wireframes/05-home-today.md` | Logging Core | §5 | 1 (WF-005) | Action | FS-005 |
| 06 | `wireframes/06-mood-picker.md` | Logging Core | §5 | 1 (WF-006) | Action | FS-006 |
| 07 | `wireframes/07-note-composer.md` | Logging Core | §5 | 1 (WF-007) | Action | FS-007 |
| 08 | `wireframes/08-history-calendar.md` | History & Calendar | §5 | 1 (WF-008) | Discovery | FS-008 |
| 09 | `wireframes/09-day-detail.md` | History & Calendar | §5 | 1 (WF-009) | Consumption | FS-009 |
| 10 | `wireframes/10-trends.md` | History & Calendar | §5 | 1 (WF-010) | Consumption | FS-010 |
| 11 | `wireframes/11-insights.md` | Insights & Correlations | §5 | 1 (WF-011) | Discovery | FS-011 |
| 12 | `wireframes/12-correlation-detail.md` | Insights & Correlations | §5 | 1 (WF-012) | Consumption | FS-012 |
| 13 | `wireframes/13-insights-empty.md` | Insights & Correlations | §5 | 1 (WF-013) | Action | FS-013 |
| 14 | `wireframes/14-export-report-config.md` | Export & Sharing | §5 | 1 (WF-014) | Action | FS-014 |
| 15 | `wireframes/15-therapist-pdf-preview.md` | Export & Sharing | §5 | 1 (WF-015) | Consumption | FS-015 |
| 16 | `wireframes/16-settings.md` | Settings & Data | §5 | 1 (WF-016) | Management | FS-016 |
| 17 | `wireframes/17-data-management.md` | Settings & Data | §5 | 1 (WF-017) | Management | FS-017 |
| 18 | `wireframes/18-subscription-paywall.md` | (system) | §5 | 1 (WF-018) | Action | FS-018 |
| 19 | `wireframes/19-premium-unlocked-success.md` | Subscription & Paywall | §5 | 1 (WF-019) | Consumption | FS-019 |
| 20 | `wireframes/20-reminder-config.md` | Engagement & Reminders | §5 | 1 (WF-020) | Action | FS-020 |
| 21 | `wireframes/21-theme-picker.md` | Settings & Data | §5 | 1 (WF-021) | Discovery | FS-021 |
| 22 | `wireframes/22-language-picker.md` | Settings & Data | §5 | 1 (WF-022) | Management | FS-022 |
| 23 | `wireframes/23-privacy-lock-setup.md` | Privacy & Security | §5 | 1 (WF-023) | Action | FS-023 |
| 24 | `wireframes/24-apple-health-connect.md` | Integrations & Widgets | §5 | 1 (WF-024) | Management | FS-024 |
| 25 | `wireframes/25-widget-config.md` | Integrations & Widgets | §5 | 1 (WF-025) | Discovery | FS-025 |
| 26 | `wireframes/26-notification-landing.md` | Engagement & Reminders | §5 | 1 (WF-026) | Action | FS-026 |
| 27 | `wireframes/27-error-offline.md` | Settings & Data | §5 | 1 (WF-027) | Action | FS-027 |
| 28 | `wireframes/28-empty-home.md` | Logging Core | §5 | 1 (WF-028) | Action | FS-028 |
| 29 | `wireframes/29-value-reel.md` | Onboarding | §5 | 1 (WF-029) | Action | FS-029 |
| 30 | `wireframes/30-goal-select.md` | Onboarding | §5 | 1 (WF-030) | Action | FS-030 |
| 31 | `wireframes/31-reminder-time.md` | Onboarding | §5 | 1 (WF-031) | Action | FS-031 |
| 32 | `wireframes/32-theme-teaser.md` | Onboarding | §5 | 1 (WF-032) | Discovery | FS-032 |
| 33 | `wireframes/33-paywall-entry.md` | Subscription & Paywall | §5 | 1 (WF-033) | Action | FS-033 |
| 34 | `wireframes/34-onboarding-done.md` | Onboarding | §5 | 1 (WF-034) | Action | FS-034 |

**Reading order** = PRD §8 screen order (WF number order).

### State Crosswalk

| FS §6 (6) | WF §G (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

## §3. Screen Inventory Summary

| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner FS-XXX | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |
|------------------|-------------|-----------|---------|--------|----------|----------|----------|-------------|----------------|
| WF-001 | Splash | Consumption | Light | (system) | FS-001 | UC-011 | EI-004 | F-001 | (deferred to Stage 6) |
| WF-002 | Onboarding Welcome | Action | Light | (system) | FS-002 | UC-011, UC-017 | EI-004 | F-002, F-003 | (deferred to Stage 6) |
| WF-003 | Onboarding First Check-In | Action | Medium | Onboarding | FS-003 | UC-011, UC-001, UC-002 | EI-001, EI-004 | F-004, F-005 | (deferred to Stage 6) |
| WF-004 | Onboarding Notification | Action | Light | Onboarding | FS-004 | UC-011, UC-010 | EI-004 | F-006, F-007 | (deferred to Stage 6) |
| WF-005 | Home Today | Action | Medium | Logging Core | FS-005 | UC-001, UC-006, UC-007 | EI-001 | F-008, F-011, F-012 | (deferred to Stage 6) |
| WF-006 | Mood Picker | Action | Medium | Logging Core | FS-006 | UC-001, UC-002, UC-003 | EI-001 | F-009, F-010, F-061 | (deferred to Stage 6) |
| WF-007 | Note Composer | Action | Light | Logging Core | FS-007 | UC-004 | EI-001 | F-013, F-014 | (deferred to Stage 6) |
| WF-008 | History Calendar | Discovery | Medium | History & Calendar | FS-008 | UC-005, UC-001 | EI-002 | F-015, F-016, F-017 | (deferred to Stage 6) |
| WF-009 | Day Detail | Consumption | Medium | History & Calendar | FS-009 | UC-005 | EI-002 | F-018, F-019, F-020 | (deferred to Stage 6) |
| WF-010 | Trends | Consumption | Medium | History & Calendar | FS-010 | UC-006 | EI-002 | F-021, F-022 | (deferred to Stage 6) |
| WF-011 | Insights | Discovery | Medium | Insights & Correlations | FS-011 | UC-007, UC-008 | EI-003 | F-023, F-024 | (deferred to Stage 6) |
| WF-012 | Correlation Detail | Consumption | Medium | Insights & Correlations | FS-012 | UC-008, UC-013 | EI-003 | F-025, F-026 | (deferred to Stage 6) |
| WF-013 | Insights Empty | Action | Light | Insights & Correlations | FS-013 | UC-007, UC-001 | EI-003 | F-027, F-028, F-029 | (deferred to Stage 6) |
| WF-014 | Export Report Config | Action | Medium | Export & Sharing | FS-014 | UC-009 | EI-006 | F-030, F-031 | (deferred to Stage 6) |
| WF-015 | Therapist PDF Preview | Consumption | Medium | Export & Sharing | FS-015 | UC-009 | EI-006 | F-032, F-033 | (deferred to Stage 6) |
| WF-016 | Settings | Management | Medium | Settings & Data | FS-016 | UC-016, UC-012, UC-017 | EI-005 | F-034, F-035 | (deferred to Stage 6) |
| WF-017 | Data Management | Management | Medium | Settings & Data | FS-017 | UC-016 | EI-005 | F-036, F-037 | (deferred to Stage 6) |
| WF-018 | Subscription Paywall | Action | Medium | (system) | FS-018 | UC-015 | EI-007 | F-038, F-039, F-040 | (deferred to Stage 6) |
| WF-019 | Premium Unlocked Success | Consumption | Light | Subscription & Paywall | FS-019 | UC-015 | EI-007 | F-041, F-042 | (deferred to Stage 6) |
| WF-020 | Reminder Config | Action | Medium | Engagement & Reminders | FS-020 | UC-010 | EI-004 | F-043, F-044 | (deferred to Stage 6) |
| WF-021 | Theme Picker | Discovery | Medium | Settings & Data | FS-021 | UC-016, UC-015 | EI-007 | F-045, F-046 | (deferred to Stage 6) |
| WF-022 | Language Picker | Management | Medium | Settings & Data | FS-022 | UC-016, UC-015 | EI-005 | F-047, F-048 | (deferred to Stage 6) |
| WF-023 | Privacy Lock Setup | Action | Medium | Privacy & Security | FS-023 | UC-012 | EI-005 | F-049, F-050 | (deferred to Stage 6) |
| WF-024 | Apple Health Connect | Management | Medium | Integrations & Widgets | FS-024 | UC-013 | EI-005 | F-051, F-052 | (deferred to Stage 6) |
| WF-025 | Widget Config | Discovery | Medium | Integrations & Widgets | FS-025 | UC-014 | EI-001 | F-053, F-054 | (deferred to Stage 6) |
| WF-026 | Notification Landing | Action | Light | Engagement & Reminders | FS-026 | UC-010, UC-001 | EI-001 | F-055, F-056 | (deferred to Stage 6) |
| WF-027 | Error Offline | Action | Light | Settings & Data | FS-027 | UC-005, UC-009 | EI-005 | F-057, F-058 | (deferred to Stage 6) |
| WF-028 | Empty Home | Action | Light | Logging Core | FS-028 | UC-001, UC-005 | EI-004, EI-002 | F-059, F-060 | (deferred to Stage 6) |
| WF-029 | Value Reel | Action | Medium | Onboarding | FS-029 | UC-011 | EI-004 | F-062, F-063 | (deferred to Stage 6) |
| WF-030 | Goal Select | Action | Light | Onboarding | FS-030 | UC-018 | EI-004 | F-064, F-065 | (deferred to Stage 6) |
| WF-031 | Reminder Time | Action | Medium | Onboarding | FS-031 | UC-010, UC-018 | EI-004 | F-066, F-067 | (deferred to Stage 6) |
| WF-032 | Theme Teaser | Discovery | Medium | Onboarding | FS-032 | UC-016 | EI-007 | F-068, F-069 | (deferred to Stage 6) |
| WF-033 | Paywall Entry | Action | Medium | Subscription & Paywall | FS-033 | UC-015 | EI-007 | F-070, F-071 | (deferred to Stage 6) |
| WF-034 | Onboarding Done | Action | Light | Onboarding | FS-034 | UC-011 | EI-004 | F-072 | (deferred to Stage 6) |

## §4. Reading Order + P8 Consistency Audit

1. `./wireframes/_common-components.md` — component catalog (read once).
2. `./wireframes/_app-wide-patterns.md` — a11y / responsive / dark mode (read once).
3. `./wireframes/_asset-registry.md` — 1 app-wide row (`AST-001` empty-state illustration) + Coverage mapping every FS §3 imagery role to its disposition.
4. `./wireframes/NN-[slug].md` — the one matching the target screen.
5. Cross-ref inputs from `PRD.md` §5; FR cites arrive at Stage 6.

P8 audit (Primary Button §3.1 → WF-002/004/005/006/011/013/014/018/019/020/021/022/023/025/027/028/029/030/031/032/033/034, single size/behavior; List Row §7.1 → WF-008/009/010/011/016/021/022/023/024/030, single row grammar; Tab Bar §2 → WF-005/008/011, single host variant; link color → single app-wide color, commitment/navigation behavior only, never decorative — no deviation found; touch ladder 44–48pt honored on all rows; contrast 4.5:1/3:1 + Dynamic Type 200% cited per screen).

## §5. Checklist

- [x] **[REQUIRED]** Master file ≤ 200 lines (this file) (§5)
- [x] **[REQUIRED]** §0 conventions: WF-XXX, Archetype (5), Density (3), VH #1-#4, Zones A/B/C/D (§5)
- [x] **[REQUIRED]** §1 Project Meta filled (VD-001, iPhone/iPad targets, 28 screens, distributions) (§5)
- [x] **[REQUIRED]** §2 Domain Map: one row per file with Screens Owned + Archetype + Owner (§5)
- [x] **[REQUIRED]** §3 Inventory: Owner UC + EI + F + FS cites with split paths; FR deferred (§5)
- [x] **[REQUIRED]** §6 Document Version 2.0 (§5)
- [x] **[REQUIRED]** Design system in DD §5 VD Annex (VD-001 derive, Stage 3) + state `design_system` set (§5)
- [x] **[REQUIRED]** Every per-screen file declares **Design System** (VD-001, matches state) (§5)
- [x] **[REQUIRED]** PRD §8 coverage: all 28 screens have WF rows; system screens WF-001/002/018 present (§5)
- [x] **[REQUIRED]** Owner UC + EI + F cites on every non-system row (system rows cited too) (§5)
- [x] **[REQUIRED]** Slug alignment `wireframes/NN-[slug]` 1:1 with FS; FR mirror reserved (§5)
- [x] **[REQUIRED]** Upstream Anchor trace emitted (§3 doubles as the trace table: WF↔FS↔UC↔EI↔F) (§5)
- [x] **[REQUIRED]** §F Gate records cite research laws (Fitts/Hick/Cowan/Doherty/Gestalt/WCAG/Apple HIG/Material) (§5)
- [x] **[REQUIRED]** Wireframe gate ran clean BARE + run in `state.validator_runs` (§5)
- [x] **[REQUIRED]** All 7 sections A→G populated in every per-screen file (§5)
- [x] **[REQUIRED]** 15-item §G block per screen with the 4 machine-checked labels (§5)
- [x] **[REQUIRED]** 7 States per screen + a11y direct numbers + entry/exit + touch rows + thumb zone + group cap + link color (§5)
- [x] **[REQUIRED]** WF-XXX sequential 001–028, globally unique (§5)
- [x] **[REQUIRED]** No hardcoded hex; components cite `_common-components.md`; a11y cites `_app-wide-patterns.md` (§5)
- [x] **[REQUIRED]** Every image slot in `wireframes/NN-[slug].md §C`/`§D` has exactly one row in `_asset-registry.md`; `aspect` ∈ the DD §5 set (`3:4 · 4:3 · 16:9 · 9:16 · 1:1`); every row carries `alt` text or `decorative` and cites `Design_Direction.md §5 imagery` — holds: zero slots drawn, 1 app-wide row `AST-001` fully compliant (§5)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX_Flows (Step 7) will mirror `NN-[slug]` file names (slug 1:1) (§5)
- [x] **[REQUIRED]** UX_Flows will reference every WF-XXX from §3 (§5)
- [x] **[REQUIRED]** Roadmap (Step 8) will use WF-XXX references in spec §C Covers (§5)

## §6. Document Version

**Version**: 2.0 (split-per-screen from the start)
**Last Updated**: 2026-10-14
**Status**: Draft
**Dependencies**: `PRD.md` (§5), `Design_Direction.md` §§1–3 (Concept-B), `Feature_Screen.md` (`FS-XXX`)
**Sister files**: `./wireframes/_common-components.md`, `./wireframes/_app-wide-patterns.md`, `./wireframes/_asset-registry.md`, `./wireframes/NN-*.md`
