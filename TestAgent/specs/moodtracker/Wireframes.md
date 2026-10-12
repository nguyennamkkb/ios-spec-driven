# MoodTracker — Wireframes

> **Master Index** — read first. Per-screen wireframes (1 FS = 1 WF, 52 screens) live in `./wireframes/NN-[slug].md`.
> Common component catalog: `./wireframes/_common-components.md`.
> App-wide patterns: `./wireframes/_app-wide-patterns.md`.

## §0. Document Conventions

| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `WF-XXX` | Wireframe Screen | Sequential 001–052, globally unique, never renumbered | WF-006 |
| **Archetype** | Discovery / Action / Consumption / Management / Social | Zone semantics per Archetype Zone Override Table | Discovery |
| **Density** | Dense (6+ zones) / Medium (3-5) / Light (1-2) | Drives variant requirement | Medium |
| **VH** | Visual Hierarchy | #1 / #2 / #3 / #4 — eye-priority order | #1 = hero |
| **Zone** | Content zone | A / B / C / D — semantics depend on archetype | Zone A |

**Stable IDs**: once assigned, never change. **Token paths**: Stage 6+ concern — wireframes stay neutral, no `${token.path}` here.

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | MoodTracker |
| Design System Selected | Derive `VD-001` (Design_Direction.md §5 VD Annex, approved 2026-10-12) |
| Primary Device Target | iPhone, iOS 17.0 |
| Secondary Device Targets | iPad (compatible layout), Apple Watch Series 6+ watchOS 10+ |
| Total Screens (auto-count) | 52 (WF-001 → WF-052) |
| Screen Archetype Distribution | 17 Discovery, 14 Action, 6 Consumption, 15 Management, 0 Social |
| Screen Density Distribution | 2 Dense, 22 Medium, 28 Light |
| Last Updated | 2026-10-12 |
| Status | Draft |

## §2. Domain Map

> One file per screen (user-directed 1 FS = 1 WF split); Domain column keeps the PRD feature-group slug so Stage 6 mirrors the order.

| # | File | Domain | Source PRD § | Screens Owned | Primary Archetype | Owner |
|---|------|--------|---------------|---------------|--------------------|-------|
| 01 | `wireframes/01-splash.md` | g8-privacy-lock-health | §5 | 1 (WF-001) | Action | Stage-5 lane A |
| 02 | `wireframes/02-onboarding-welcome.md` | g10-onboarding-premium | §5 | 1 (WF-002) | Action | Stage-5 lane A |
| 03 | `wireframes/03-onboarding-permissions.md` | g10-onboarding-premium | §5 | 1 (WF-003) | Action | Stage-5 lane A |
| 04 | `wireframes/04-onboarding-personalize.md` | g10-onboarding-premium | §5 | 1 (WF-004) | Action | Stage-5 lane A |
| 05 | `wireframes/05-home-today.md` | g1-quick-check-in | §5 | 1 (WF-005) | Discovery | Stage-5 lane A |
| 06 | `wireframes/06-check-in-sheet.md` | g1-quick-check-in | §5 | 1 (WF-006) | Action | Stage-5 lane A |
| 07 | `wireframes/07-context-editor.md` | g2-context-enrichment | §5 | 1 (WF-007) | Action | Stage-5 lane A |
| 08 | `wireframes/08-media-attach.md` | g2-context-enrichment | §5 | 1 (WF-008) | Action | Stage-5 lane A |
| 09 | `wireframes/09-entry-saved-toast.md` | g1-quick-check-in | §5 | 1 (WF-009) | Consumption | Stage-5 lane A |
| 10 | `wireframes/10-timeline-entries.md` | g7-history-and-export | §5 | 1 (WF-010) | Discovery | Stage-5 lane A |
| 11 | `wireframes/11-search-entries.md` | g7-history-and-export | §5 | 1 (WF-011) | Discovery | Stage-5 lane A |
| 12 | `wireframes/12-entry-detail.md` | g7-history-and-export | §5 | 1 (WF-012) | Consumption | Stage-5 lane A |
| 13 | `wireframes/13-edit-entry.md` | g7-history-and-export | §5 | 1 (WF-013) | Action | Stage-5 lane A |
| 14 | `wireframes/14-stats-dashboard.md` | g3-charts-and-insights | §5 | 1 (WF-014) | Discovery | Stage-5 lane B |
| 15 | `wireframes/15-mood-chart-weekly.md` | g3-charts-and-insights | §5 | 1 (WF-015) | Discovery | Stage-5 lane B |
| 16 | `wireframes/16-mood-chart-monthly.md` | g3-charts-and-insights | §5 | 1 (WF-016) | Discovery | Stage-5 lane B |
| 17 | `wireframes/17-mood-chart-yearly.md` | g3-charts-and-insights | §5 | 1 (WF-017) | Discovery | Stage-5 lane B |
| 18 | `wireframes/18-year-in-pixels.md` | g3-charts-and-insights | §5 | 1 (WF-018) | Consumption | Stage-5 lane B |
| 19 | `wireframes/19-mood-count-detail.md` | g3-charts-and-insights | §5 | 1 (WF-019) | Discovery | Stage-5 lane B |
| 20 | `wireframes/20-monthly-activity-count.md` | g3-charts-and-insights | §5 | 1 (WF-020) | Discovery | Stage-5 lane B |
| 21 | `wireframes/21-correlation-insight.md` | g3-charts-and-insights | §5 | 1 (WF-021) | Discovery | Stage-5 lane B |
| 22 | `wireframes/22-weekly-report.md` | g3-charts-and-insights | §5 | 1 (WF-022) | Discovery | Stage-5 lane B |
| 23 | `wireframes/23-calendar-monthly.md` | g7-history-and-export | §5 | 1 (WF-023) | Discovery | Stage-5 lane B |
| 24 | `wireframes/24-day-detail-from-calendar.md` | g7-history-and-export | §5 | 1 (WF-024) | Consumption | Stage-5 lane B |
| 25 | `wireframes/25-habit-list.md` | g4-habits-and-streaks | §5 | 1 (WF-025) | Management | Stage-5 lane B |
| 26 | `wireframes/26-habit-detail-weekly.md` | g4-habits-and-streaks | §5 | 1 (WF-026) | Management | Stage-5 lane B |
| 27 | `wireframes/27-habit-detail-monthly.md` | g4-habits-and-streaks | §5 | 1 (WF-027) | Management | Stage-5 lane C |
| 28 | `wireframes/28-habit-create.md` | g4-habits-and-streaks | §5 | 1 (WF-028) | Action | Stage-5 lane C |
| 29 | `wireframes/29-habit-edit.md` | g4-habits-and-streaks | §5 | 1 (WF-029) | Management | Stage-5 lane C |
| 30 | `wireframes/30-tag-manager.md` | g2-context-enrichment | §5 | 1 (WF-030) | Management | Stage-5 lane C |
| 31 | `wireframes/31-sleep-stress-log.md` | g2-context-enrichment | §5 | 1 (WF-031) | Action | Stage-5 lane C |
| 32 | `wireframes/32-reminders-list.md` | g5-widgets-and-reminders | §5 | 1 (WF-032) | Management | Stage-5 lane C |
| 33 | `wireframes/33-reminder-create-edit.md` | g5-widgets-and-reminders | §5 | 1 (WF-033) | Action | Stage-5 lane C |
| 34 | `wireframes/34-streak-view.md` | g4-habits-and-streaks | §5 | 1 (WF-034) | Discovery | Stage-5 lane C |
| 35 | `wireframes/35-achievements-wall.md` | g9-motivation-system | §5 | 1 (WF-035) | Discovery | Stage-5 lane C |
| 36 | `wireframes/36-achievement-detail.md` | g9-motivation-system | §5 | 1 (WF-036) | Consumption | Stage-5 lane C |
| 37 | `wireframes/37-quote-card-detail.md` | g9-motivation-system | §5 | 1 (WF-037) | Consumption | Stage-5 lane C |
| 38 | `wireframes/38-quote-library.md` | g9-motivation-system | §5 | 1 (WF-038) | Discovery | Stage-5 lane C |
| 39 | `wireframes/39-export-center.md` | g7-history-and-export | §5 | 1 (WF-039) | Management | Stage-5 lane C |
| 40 | `wireframes/40-settings-root.md` | g10-onboarding-premium | §5 | 1 (WF-040) | Management | Stage-5 lane D |
| 41 | `wireframes/41-appearance.md` | g10-onboarding-premium | §5 | 1 (WF-041) | Management | Stage-5 lane D |
| 42 | `wireframes/42-privacy-lock.md` | g8-privacy-lock-health | §5 | 1 (WF-042) | Management | Stage-5 lane D |
| 43 | `wireframes/43-backup-status.md` | g8-privacy-lock-health | §5 | 1 (WF-043) | Management | Stage-5 lane D |
| 44 | `wireframes/44-health-connect.md` | g8-privacy-lock-health | §5 | 1 (WF-044) | Management | Stage-5 lane D |
| 45 | `wireframes/45-notifications-settings.md` | g5-widgets-and-reminders | §5 | 1 (WF-045) | Management | Stage-5 lane D |
| 46 | `wireframes/46-premium-paywall.md` | g10-onboarding-premium | §5 | 1 (WF-046) | Action | Stage-5 lane D |
| 47 | `wireframes/47-watch-onboarding.md` | g6-watch-companion | §5 | 1 (WF-047) | Action | Stage-5 lane D |
| 48 | `wireframes/48-watch-log.md` | g6-watch-companion | §5 | 1 (WF-048) | Action | Stage-5 lane D |
| 49 | `wireframes/49-watch-history.md` | g6-watch-companion | §5 | 1 (WF-049) | Management | Stage-5 lane D |
| 50 | `wireframes/50-widget-gallery-help.md` | g5-widgets-and-reminders | §5 | 1 (WF-050) | Management | Stage-5 lane D |
| 51 | `wireframes/51-monthly-report.md` | g3-charts-and-insights | §5 | 1 (WF-051) | Discovery | Stage-5 lane D |
| 52 | `wireframes/52-ai-insight-sheet.md` | g3-charts-and-insights | §5 | 1 (WF-052) | Discovery | Stage-5 lane D |

**Reading order** = WF number order (1 FS = 1 WF bijection).

### State Crosswalk

> FS (Stage 4) uses 6 terms; WF (this stage) uses 7. This table is the only bridge — read it before writing states.

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

## §3. Screen Inventory Summary

> Compact table: every WF names Owner FS + UC + EI + F (FR back-filled at Stage 6).

| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner FS-XXX | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |
|------------------|-------------|-----------|---------|--------|----------|----------|----------|-------------|----------------|
| WF-001 | Splash | Action | Light | g8-privacy-lock-health | FS-001 | UC-025 | EI-007 | F-044 | (deferred to Stage 6) |
| WF-002 | Onboarding Welcome | Action | Light | g10-onboarding-premium | FS-002 | UC-031 | EI-008 | F-054 | (deferred to Stage 6) |
| WF-003 | Onboarding Permissions | Action | Light | g10-onboarding-premium | FS-003 | UC-031 | EI-008 | F-055 | (deferred to Stage 6) |
| WF-004 | Onboarding Personalize | Action | Light | g10-onboarding-premium | FS-004 | UC-031 | EI-008 | F-056 | (deferred to Stage 6) |
| WF-005 | Home Today | Discovery | Dense | g1-quick-check-in | FS-005 | UC-001 UC-030 | EI-001 EI-002 | F-053 | (deferred to Stage 6) |
| WF-006 | Check-in Sheet | Action | Medium | g1-quick-check-in | FS-006 | UC-001 UC-016 | EI-002 | F-001 | (deferred to Stage 6) |
| WF-007 | Context Editor | Action | Medium | g2-context-enrichment | FS-007 | UC-004 UC-005 UC-006 | EI-002 | F-003 | (deferred to Stage 6) |
| WF-008 | Media Attach | Action | Light | g2-context-enrichment | FS-008 | UC-007 | EI-006 | F-005 | (deferred to Stage 6) |
| WF-009 | Entry Saved Toast | Consumption | Light | g1-quick-check-in | FS-009 | UC-001 UC-015 | EI-001 | F-062 | (deferred to Stage 6) |
| WF-010 | Timeline Entries | Discovery | Medium | g7-history-and-export | FS-010 | UC-022 | EI-006 | F-039 | (deferred to Stage 6) |
| WF-011 | Search Entries | Discovery | Light | g7-history-and-export | FS-011 | UC-022 | EI-006 | F-040 | (deferred to Stage 6) |
| WF-012 | Entry Detail | Consumption | Medium | g7-history-and-export | FS-012 | UC-023 UC-003 | EI-008 | F-041 | (deferred to Stage 6) |
| WF-013 | Edit Entry | Action | Light | g7-history-and-export | FS-013 | UC-003 | EI-006 | F-006 | (deferred to Stage 6) |
| WF-014 | Stats Dashboard | Discovery | Dense | g3-charts-and-insights | FS-014 | UC-008 UC-035 | EI-004 | F-063 | (deferred to Stage 6) |
| WF-015 | Mood Chart Weekly | Discovery | Medium | g3-charts-and-insights | FS-015 | UC-008 | EI-004 | F-010 | (deferred to Stage 6) |
| WF-016 | Mood Chart Monthly | Discovery | Medium | g3-charts-and-insights | FS-016 | UC-008 | EI-004 | F-011 | (deferred to Stage 6) |
| WF-017 | Mood Chart Yearly | Discovery | Medium | g3-charts-and-insights | FS-017 | UC-009 | EI-004 | F-012 | (deferred to Stage 6) |
| WF-018 | Year in Pixels | Consumption | Medium | g3-charts-and-insights | FS-018 | UC-009 | EI-008 | F-013 | (deferred to Stage 6) |
| WF-019 | Mood Count Detail | Discovery | Medium | g3-charts-and-insights | FS-019 | UC-010 | EI-004 | F-014 | (deferred to Stage 6) |
| WF-020 | Monthly Activity Count | Discovery | Medium | g3-charts-and-insights | FS-020 | UC-011 | EI-004 | F-016 | (deferred to Stage 6) |
| WF-021 | Correlation Insight | Discovery | Medium | g3-charts-and-insights | FS-021 | UC-011 | EI-004 | F-018 | (deferred to Stage 6) |
| WF-022 | Weekly Report | Discovery | Medium | g3-charts-and-insights | FS-022 | UC-012 | EI-004 | F-019 | (deferred to Stage 6) |
| WF-023 | Calendar Monthly | Discovery | Medium | g7-history-and-export | FS-023 | UC-002 | EI-003 | F-009 | (deferred to Stage 6) |
| WF-024 | Day Detail from Calendar | Consumption | Light | g7-history-and-export | FS-024 | UC-002 | EI-003 | F-008 | (deferred to Stage 6) |
| WF-025 | Habit List | Management | Medium | g4-habits-and-streaks | FS-025 | UC-013 | EI-005 | F-022 | (deferred to Stage 6) |
| WF-026 | Habit Detail Weekly | Management | Medium | g4-habits-and-streaks | FS-026 | UC-013 UC-014 | EI-005 | F-023 | (deferred to Stage 6) |
| WF-027 | Habit Detail Monthly | Management | Medium | g4-habits-and-streaks | FS-027 | UC-014 | EI-005 | F-064 | (deferred to Stage 6) |
| WF-028 | Habit Create | Action | Light | g4-habits-and-streaks | FS-028 | UC-013 | EI-005 | F-025 | (deferred to Stage 6) |
| WF-029 | Habit Edit | Management | Light | g4-habits-and-streaks | FS-029 | UC-013 UC-014 | EI-005 | F-026 | (deferred to Stage 6) |
| WF-030 | Tag Manager | Management | Light | g2-context-enrichment | FS-030 | UC-004 | EI-006 | F-060 | (deferred to Stage 6) |
| WF-031 | Sleep Stress Log | Action | Light | g2-context-enrichment | FS-031 | UC-005 | EI-008 | F-061 | (deferred to Stage 6) |
| WF-032 | Reminders List | Management | Light | g5-widgets-and-reminders | FS-032 | UC-017 | EI-006 | F-030 | (deferred to Stage 6) |
| WF-033 | Reminder Create Edit | Action | Light | g5-widgets-and-reminders | FS-033 | UC-017 | EI-008 | F-029 | (deferred to Stage 6) |
| WF-034 | Streak View | Discovery | Medium | g4-habits-and-streaks | FS-034 | UC-015 UC-018 | EI-001 EI-005 | F-027 | (deferred to Stage 6) |
| WF-035 | Achievements Wall | Discovery | Medium | g9-motivation-system | FS-035 | UC-028 | EI-005 | F-048 | (deferred to Stage 6) |
| WF-036 | Achievement Detail | Consumption | Light | g9-motivation-system | FS-036 | UC-028 | EI-005 | F-049 | (deferred to Stage 6) |
| WF-037 | Quote Card Detail | Consumption | Light | g9-motivation-system | FS-037 | UC-029 UC-030 | EI-008 | F-050 | (deferred to Stage 6) |
| WF-038 | Quote Library | Discovery | Light | g9-motivation-system | FS-038 | UC-029 | EI-006 | F-052 | (deferred to Stage 6) |
| WF-039 | Export Center | Management | Medium | g7-history-and-export | FS-039 | UC-024 | EI-004 | F-042 | (deferred to Stage 6) |
| WF-040 | Settings Root | Management | Light | g10-onboarding-premium | FS-040 | UC-033 | EI-008 | F-058 | (deferred to Stage 6) |
| WF-041 | Appearance | Management | Light | g10-onboarding-premium | FS-041 | UC-033 | EI-008 | F-059 | (deferred to Stage 6) |
| WF-042 | Privacy Lock | Management | Light | g8-privacy-lock-health | FS-042 | UC-025 | EI-008 | F-045 | (deferred to Stage 6) |
| WF-043 | Backup Status | Management | Light | g8-privacy-lock-health | FS-043 | UC-026 | EI-006 | F-046 | (deferred to Stage 6) |
| WF-044 | Health Connect | Management | Light | g8-privacy-lock-health | FS-044 | UC-027 | EI-008 | F-047 | (deferred to Stage 6) |
| WF-045 | Notifications Settings | Management | Light | g5-widgets-and-reminders | FS-045 | UC-017 | EI-008 | F-031 | (deferred to Stage 6) |
| WF-046 | Premium Paywall | Action | Medium | g10-onboarding-premium | FS-046 | UC-032 | EI-006 | F-057 | (deferred to Stage 6) |
| WF-047 | Watch Onboarding | Action | Light | g6-watch-companion | FS-047 | UC-019 UC-020 | EI-006 | F-033 | (deferred to Stage 6) |
| WF-048 | Watch Log | Action | Light | g6-watch-companion | FS-048 | UC-019 UC-020 UC-021 | EI-002 | F-034 | (deferred to Stage 6) |
| WF-049 | Watch History | Management | Light | g6-watch-companion | FS-049 | UC-019 | EI-006 | F-037 | (deferred to Stage 6) |
| WF-050 | Widget Gallery Help | Management | Light | g5-widgets-and-reminders | FS-050 | UC-016 | EI-006 | F-038 | (deferred to Stage 6) |
| WF-051 | Monthly Report | Discovery | Medium | g3-charts-and-insights | FS-051 | UC-034 | EI-004 | F-020 | (deferred to Stage 6) |
| WF-052 | AI Insight Sheet | Discovery | Medium | g3-charts-and-insights | FS-052 | UC-035 | EI-004 | F-021 | (deferred to Stage 6) |

**Owner UC / EI / F-XXX** cite split paths: `PRD.md §5` + `Design_Direction.md §2` + `feature-screens/_function-map.md` + `feature-screens/FS-NNN-[slug].md §1` (exactly one FS per WF).

## §4. Reading Order

1. `./wireframes/_common-components.md` — component catalog (read once)
2. `./wireframes/_app-wide-patterns.md` — a11y / responsive / dark mode (read once)
3. `./wireframes/NN-[slug].md` — the one file matching your screen (1 FS = 1 WF)
4. Cross-ref inputs from `PRD.md §5` (UC flows)

## §5. Checklist

- [x] **[REQUIRED]** Master file ≤ 200 lines (§5)
- [x] **[REQUIRED]** §0 conventions: WF-XXX, Archetype (5), Density (3), VH #1–#4, Zones A/B/C/D (§5)
- [x] **[REQUIRED]** §1 meta: Design System (VD-001 Derive), targets, totals, distributions (§5)
- [x] **[REQUIRED]** §2 Domain Map: one row per wireframe file (§5)
- [x] **[REQUIRED]** §3 inventory: Owner UC + EI + F-XXX + FS-XXX per row, FR back-filled at Stage 6 (§5)
- [x] **[REQUIRED]** Every PRD §8 screen has a WF-XXX entry (52/52 bijection) (§5)
- [x] **[REQUIRED]** Upstream Anchor trace emitted before §B: WF↔FS 1:1 with Source UC + EI + Owner F (§5)
- [x] **[REQUIRED]** §F Gate record per file cites a research law (§5)
- [x] **[REQUIRED]** Wireframe gate ran clean BARE + run in state (§5)
- [ ] **[REQUIRED]** UX_Flows (Step 7) mirrors file names (§5)
- [ ] **[REQUIRED]** Roadmap (Step 8) uses WF-XXX in spec §C (§5)
- [x] **[REQUIRED]** §6 Document Version 2.0 (§5)

## §6. Document Version

**Version**: 2.0 (per-screen split: 1 FS = 1 WF, user-directed)
**Last Updated**: 2026-10-12
**Status**: Draft
**Dependencies**: `PRD.md` (§5), `Design_Direction.md` §§1–3, `Feature_Screen.md` (`FS-XXX`)
