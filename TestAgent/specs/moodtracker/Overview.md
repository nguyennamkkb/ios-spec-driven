# MoodTracker — Product Overview

> **Standalone companion to `PRD.md`.** Produced in Step 1 for `size = medium` (skipped when `small` after user confirmation). Holds vision, architecture direction, tech stack, and execution notes — split out of PRD so PRD stays requirements-focused.
> Downstream readers: FR (Step 6, NFR derivation), Roadmap (Step 8, phase grouping).

---

## §1. Vision Summary

### Vision Statement

Become the mood journal people open on their worst days — a private, 3-second habit that quietly turns into the clearest picture of their own emotional life, and the first thing they hand their therapist.

### Goals (pointer)

Full Goals & KPIs table lives in PRD §4. The three goals that drive architecture/sequencing:

- **Median check-in ≤5 seconds** — forces a tag-first, no-typed-text default flow and an interactive widget; it rules out a text-first journaling core.
- **Free tier genuinely durable for life** — rules out server-side personalization in the core path; all persistence and basic insights must be on-device, with no account.
- **≥4% free-to-paid conversion by month 6** — Premium value must be derivable from a long on-device history, so data portability (HealthKit, CSV/PDF export, iCloud sync) is a Premium feature, not an upsell bolt-on.

### Success Criteria (pointer)

Measurable success criteria live in PRD §1 Executive Summary. Criteria with technical implications: cold start <1.5s, check-in median ≤5s, offline full support, crash-free sessions ≥99.5%, widget load p95 <1s.

---

## §2. Architecture Direction

### Key Architectural Decisions

| # | Decision | Rationale (Why X? Because Y.) | Trade-off |
|---|----------|-------------------------------|-----------|
| 1 | Local-first persistence with SwiftData + CryptoKit-at-rest encryption; no accounts | Privacy promise + offline full support + no backend cost at MVP scale; all mood content stays on device | Sync is Premium-only via iCloud private DB; cross-platform portability deferred |
| 2 | On-device ML classifier first, cloud LLM narrative opt-in only (Premium) | Cost/privacy: classify emotions and run correlations locally; reserve cloud for heavy weekly narrative only | Two code paths (Core ML + LLM); model bundle ≤25 MB limits accuracy |
| 3 | RevenueCat over StoreKit 2 directly | A/B paywalls, receipt validation, Restore across devices, analytics — removes a 3-4 week build | Revenue share %; vendor dependency (mitigated by protocol abstraction + migration plan) |
| 4 | TabView with 3 tabs (Today/History/Insights) + NavigationStack per tab | Matches the 3 primary information architectures; no "more" tab; deep-links from notifications land on Today's entry sheet | Settings reached via toolbar gear, slightly less discoverable, acceptable for v1 |
| 5 | HealthKit as data source **and** export target (State of Mind write on Premium) | Positions app as companion to (not competitor of) Apple Health; Premium correlation value grows with HealthKit data | HealthKit entitlement + review scrutiny; read permissions must be requested granularly |

### Tech Stack

- **Platform**: iOS 17.0+, iPhone primary + iPad optimized; portrait primary — detail in PRD §7.1
- **UI Framework**: SwiftUI + @Observable — detail in PRD §7.2
- **Architecture Pattern**: MVVM with protocol-based service container (no third-party DI) — detail in PRD §7.2
- **Backend**: None required for MVP; privacy-preserving analytics only — detail in PRD §7.3
- **Authentication / Database / Storage**: Apple ID-based iCloud sync (Premium); SwiftData (SQLite) on-device; encrypted local containers — detail in PRD §7.3
- **AI & ML**: Core ML on-device classifier ≤25 MB + heuristic local correlation engine; opt-in cloud LLM for Premium weekly narrative — detail in PRD §7.4
- **Third-Party Integrations**: Apple HealthKit, RevenueCat, TelemetryDeck, Sentry, iCloud private DB, Apple WeatherKit — detail in PRD §7.5

> Rule: this section is a SUMMARY. Full specifications stay in PRD §7. If a row here contradicts PRD §7, PRD §7 wins — fix this file, never the reverse.

---

## §3. Execution Notes

### Phasing Assumptions

- All 15 MVP features (P0 + promoted P1) ship in Phase 1; Phase 1 estimate extended to 9–11 weeks (from 5–7) due to the promotion decision (2026-10-14).
- Phase 2 (post-launch, ~6–8 weeks): iPad/Mac Catalyst landscape, Apple Watch companion, AI weekly narrative hardening, and hook-up of B2B feasibility.
- Lifetime IAP ($74.99) and regional PPP pricing ship with Phase 1 paywall; weekly plan A/B-tested in soft launch (R2 evidence favors annual in Health & Fitness).
- 5 launch locales (en, es, pt-BR, fr, de); remaining 3 (ja, ko, vi) deferred to Phase 2 with dedicated translation budget.
- HealthKit correlation launches Premium-only; free tier keeps its weekly insight to protect free value.

### Technical Risks (pointer)

Full risk table lives in PRD §11. Risks that change build order:

- On-device classification <100 ms on iPhone 13-class devices is a gate for the check-in flow; if it misses, fall back to a simpler rules-based tagger in MVP and upgrade post-launch.
- iCloud conflict resolution (last-write-wins per entry, field-level merge) must land before any Premium sync testing; schedule it before App Store submission.

### Open Assumptions

- A1 — Onboarding screen count (3 vs 4): Owner = UX (design-direction skill, Stage 3); resolve at UX Direction Gate before wireframes.
- A2 — ARPU blended assumption of $5.00/month: Owner = Growth; resolve at soft launch (month 1) with actuals.
- A3 — Localization quality for emotion vocabulary: Owner = localization partner; resolve before store submission in each locale.

---

## §4. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

- [ ] **[REQUIRED]** §1 Vision Statement matches PRD §4 verbatim in meaning (no drift) (§4)
- [ ] **[REQUIRED]** §2 has ≥ 3 architectural decisions, each with rationale + trade-off (§4)
- [ ] **[REQUIRED]** §2 Tech Stack rows all point to PRD §7 detail (no orphan claims) (§4)
- [ ] **[REQUIRED]** No contradiction with PRD §7 (PRD wins on conflict) (§4)
- [ ] **[REQUIRED]** §3 lists phasing assumptions + open assumptions with owners (§4)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere (§4)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** Functional Requirements (Step 6) will use §2 decisions to derive NFRs (§4)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use §3 phasing assumptions for phase grouping (§4)