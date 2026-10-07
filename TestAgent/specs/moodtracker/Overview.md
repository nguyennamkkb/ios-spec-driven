# MoodTracker — Product Overview

> **Standalone companion to `PRD.md`.** Produced in Step 1 for `size = medium|large` (skipped when `small` after user confirmation). Holds vision, architecture direction, tech stack, and execution notes — split out of PRD so PRD stays requirements-focused.
> Downstream readers: FR (Step 5, NFR derivation), Roadmap (Step 8, phase grouping).

---

## §1. Vision Summary

### Vision Statement
The mood companion that shows you why you feel the way you do — and helps you change it in two minutes a day.

### Goals (pointer)
[Full Goals & KPIs table lives in PRD §4. List here only the 2–3 goals that drive architecture/sequencing decisions.]

- D7 retention >= 25% — constrains the build: check-in must be sub-30s and fully offline, otherwise the habit loop dies on hectic days
- Free-to-paid conversion >= 4% — constrains the build: the free tier must deliver visible value (templated report) while the AI depth stays clearly gated behind StoreKit 2
- App Store rating >= 4.6 — constrains the build: privacy-first AI posture (on-device first, explicit consent) is a rating defense after Reflectly's generic-AI backlash

### Success Criteria (pointer)
[Measurable success criteria live in PRD §1 Executive Summary. Repeat here only the criteria with technical implications (e.g., launch-time, offline, scale).]

- Cold-start launch < 2s to interactive Home (SwiftData local-first, no network on launch path)
- Full check-in/journal/charts usable offline (sync is periodic, never blocking)
- AI weekly report < 8s background generation, $0 cost on free tier (templated)

---

## §2. Architecture Direction

### Key Architectural Decisions

| # | Decision | Rationale (Why X? Because Y.) | Trade-off |
|---|----------|-------------------------------|-----------|
| 1 | Local-first SwiftData as source of truth, Supabase Postgres as paid sync | Because D7 retention depends on instant offline check-in and privacy posture is a differentiator; server is a backup, not a dependency | Conflict resolution complexity (device-wins rule) + dual-write testing burden |
| 2 | MVVM + @Observable, no third-party DI/Rx framework at MVP | Because a 2-person team ships faster on vanilla SwiftUI and the domain (forms, charts, lists) needs no reactive graph beyond @Observable | Less structure for a large team later; migration cost if Phase 3 grows modules |
| 3 | On-device-first AI with server fallback behind explicit consent | Because journal privacy is the #1 trust risk (Reflectly precedent) and free-tier AI cost must be $0; aggregates-first context cuts tokens ~80% | Two insight pipelines to maintain (templated + LLM); on-device quality varies by device/iOS version |
| 4 | StoreKit 2 native, RevenueCat deferred to Phase 2 | Because two plans + trial need no external SDK at MVP and native keeps receipt logic auditable; RevenueCat added only if ops overhead proves out | Hand-rolled entitlement checks + server-side validation edge cases owned by us initially |

### Tech Stack

- **Platform**: iOS 17.0+, iPhone primary + Watch quick-log companion, Portrait — detail in PRD §7.1
- **UI Framework**: SwiftUI — detail in PRD §7.2
- **Architecture Pattern**: MVVM + @Observable — see decisions above
- **Backend**: Supabase (Auth + Postgres + Edge Functions for AI proxy and receipt validation) — detail in PRD §7.3
- **Authentication / Database / Storage**: Sign in with Apple (+ anonymous local mode); SwiftData local + Supabase sync (paid) + iCloud free sync; Supabase storage for PDF — detail in PRD §7.3
- **AI & ML** (if applicable): Apple Foundation Models on-device first, Claude Haiku-class via Edge Function fallback (paid, consented, aggregates-first) — detail in PRD §7.4
- **Third-Party Integrations**: PostHog (analytics), Sentry (crash), RevenueCat standby Phase 2 — detail in PRD §7.5

> Rule: this section is a SUMMARY. Full specifications stay in PRD §7. If a row here contradicts PRD §7, PRD §7 wins — fix this file, never the reverse.

---

## §3. Execution Notes

### Phasing Assumptions
- MVP (Phase 1, 6-8 wks): check-in matrix + tags + journal + correlation feed + charts + templated/AI weekly report + reminders + paywall — the habit loop + value proof must ship together, otherwise conversion has nothing to sell
- Post-MVP (Phase 2, 6-8 wks): burnout warning + breathing + Watch/widget + PDF export — needs Phase-1 data density (min-sample guards) to be meaningful
- Phase 3+: therapist share, voice journal, Android — each needs PMF evidence from prior phase
- Full timeline in PRD §13.

### Technical Risks (pointer)
[Full risk table lives in PRD §11. Repeat here only risks that change the build order.]

- Generic-AI backlash → build templated report FIRST, AI narrative second; beta-tone-test before launch (changes Phase-1 task order)
- Health/medical App Store rejection → "wellness, not medical" copy + crisis resources reviewed BEFORE submission (gates the release task)

### Open Assumptions
- AI server model choice (Haiku-class placeholder) + who resolves it (cost test at 1K paid users) + by when (Phase 2 kickoff)
- Yearly promo depth ($19.99 first-year vs $24.99 flat) + who resolves it (paywall A/B in TestFlight) + by when (submission)
- Watch scope (quick-log only vs full history) + who resolves it (beta feedback) + by when (Phase 2 planning)

---

## §4. Checklist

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
