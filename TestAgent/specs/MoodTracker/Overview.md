# MoodTracker — Product Overview

> **Standalone companion to `PRD.md`.** Produced in Step 1 for `size = medium|large` (skipped when `small` after user confirmation). Holds vision, architecture direction, tech stack, and execution notes — split out of PRD so PRD stays requirements-focused.
> Downstream readers: FR (Step 5, NFR derivation), Roadmap (Step 8, phase grouping).

---

## §1. Vision Summary

### Vision Statement
The fastest path from "how do I feel" to "why do I feel this way, and what helps".

### Goals (pointer)
> Full Goals & KPIs table lives in PRD §4. Only the goals driving architecture and sequencing decisions are listed here.

- D7 retention at least 25% — forces offline-first logging with sub-1.5-second launch; no login wall before first check-in.
- Free-to-paid conversion at least 4% — forces a clean entitlement seam (RevenueCat) with full free-tier function kept local-only.
- App rating at least 4.7 — forces privacy-first AI (on-device first, aggregates-only fallback) to avoid the trust complaints competitors receive.

### Success Criteria (pointer)
> Measurable success criteria live in PRD §1 Executive Summary. Only criteria with technical implications are repeated here.

- Cold launch to interactive Today tab in under 1.5 seconds (drives SwiftData + lazy chart rendering).
- Full offline logging, history, and charts (drives local-first store; AI features queue while offline).
- AI weekly insight in under 8 seconds on Wi-Fi (drives aggregate-first context budgeting).

---

## §2. Architecture Direction

### Key Architectural Decisions

| # | Decision | Rationale (Why X? Because Y.) | Trade-off |
|---|----------|-------------------------------|-----------|
| 1 | SwiftData local-first + CloudKit private database, no custom server | Because MVP must work fully offline and keep mental-health data out of vendor servers, which is the top trust complaint against competitors. | No server-side jobs; weekly-report scheduling and insight caching must run on-device via background tasks. |
| 2 | MVVM + feature modules (CheckIn, History, Insights, AI, Engagement, Account) with a Factory container | Because 6 PRD feature groups map 1:1 to modules, so two developers can build charts and AI in parallel without merge conflicts. | Small upfront container boilerplate instead of zero-setup singletons. |
| 3 | Apple Foundation Models on-device first, Claude Haiku fallback via privacy proxy | Because raw notes must never leave the device by default, while iPhone 12-14 devices lack on-device models and still need paid AI value. | Two prompt paths to maintain; fallback answers carry an explicit "server-processed aggregate" label. |
| 4 | Swift Charts + lazy per-screen computation, no chart image caching | Because 2 years of entries must render 7/30/90-day ranges in under 1 second on iPhone 12. | First open of a 90-day range computes synchronously (budgeted under 800ms); no pre-rendered thumbnails for widgets beyond timeline entries. |

### Tech Stack

- **Platform**: iOS 17.0 minimum, iPhone primary, portrait-first — detail in PRD §7.1
- **UI Framework**: SwiftUI with Swift Charts — detail in PRD §7.2
- **Architecture Pattern**: MVVM + feature modules — see decisions above
- **Backend**: CloudKit private database, no custom server — detail in PRD §7.3
- **Authentication / Database / Storage**: Sign in with Apple optional; SwiftData + CloudKit sync — detail in PRD §7.3
- **AI & ML** (if applicable): Apple Foundation Models primary, Claude Haiku fallback — detail in PRD §7.4
- **Third-Party Integrations**: TelemetryDeck, Sentry, RevenueCat — detail in PRD §7.5

> Rule: this section is a SUMMARY. Full specifications stay in PRD §7. If a row here contradicts PRD §7, PRD §7 wins — fix this file, never the reverse.

---

## §3. Execution Notes

### Phasing Assumptions
- Phase 1 (MVP, 6-8 weeks): Check-In + History + basic Trends + Reminders/Streaks + Paywall/Settings land first because they form the habit loop that retention depends on.
- Phase 1 late: AI Insight Feed, Ask-AI Chat, Pattern Alerts, Weekly Report, Tag Correlation follow because they need 2+ weeks of real user entries to be verifiable.
- Phase 2 (6-8 weeks): Watch quick-log, therapist share pack, accountability circles — each needs the MVP loop proven first.
- HealthKit sync ships in MVP as P1 because HKStateOfMind differentiation is cheap (one permission + one writer) and review-safe.

### Technical Risks (pointer)
> Full risk table lives in PRD §11. Only risks that change the build order are repeated here.
- AI insight quality disappoints payers → build aggregate-first prompts and entry-citation UI before paywall goes live, so quality is testable in TestFlight.
- CloudKit sync conflicts → build soft-delete buffer and export before enabling cross-device sync in settings.

### Open Assumptions
- Annual USD 34.99 price elasticity is untested — owner: founder, resolve by TestFlight pricing survey before 2026-11-16.
- On-device model availability across iPhone 12-15 for insight drafts — owner: iOS engineer, resolve by device-matrix spike before 2026-10-19.

---

## §4. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

- [x] **[REQUIRED]** §1 Vision Statement matches PRD §4 verbatim in meaning (no drift) (§4)
- [x] **[REQUIRED]** §2 has ≥ 3 architectural decisions, each with rationale + trade-off (§4)
- [x] **[REQUIRED]** §2 Tech Stack rows all point to PRD §7 detail (no orphan claims) (§4)
- [x] **[REQUIRED]** No contradiction with PRD §7 (PRD wins on conflict) (§4)
- [x] **[REQUIRED]** §3 lists phasing assumptions + open assumptions with owners (§4)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere (§4)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** Functional Requirements (Step 5) will use §2 decisions to derive NFRs (§4)
- [x] **[REQUIRED]** Roadmap (Step 8) will use §3 phasing assumptions for phase grouping (§4)
