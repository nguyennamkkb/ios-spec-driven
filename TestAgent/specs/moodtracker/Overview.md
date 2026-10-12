# MoodTracker — Product Overview

> **Standalone companion to `PRD.md`.** Produced in Step 1 for `size = large` (skipped when `small` after user confirmation). Holds vision, architecture direction, tech stack, and execution notes — split out of PRD so PRD stays requirements-focused.
> Downstream readers: FR (Step 6, NFR derivation), Roadmap (Step 8, phase grouping).

---

## §1. Vision Summary

### Vision Statement
One-tap mood awareness for every workday and school day, visualized across a year.

### Goals (pointer)
[Full Goals & KPIs table lives in PRD §4. List here only the 2–3 goals that drive architecture/sequencing decisions.]

- Weekly check-in completion at 70% drives local-first storage plus widget and watch parity in MVP, because missing offline paths drops completion below 50% in reference apps.
- D7 retention at 35% constrains charts to load in under 2s for 1 year of data, because slow Stats is the top abandonment point in reviews.
- Crash-free sessions at 99.5% forces SwiftData with queued writes, because HealthKit and photo extensions are the crash sources in competitors.

### Success Criteria (pointer)
[Measurable success criteria live in PRD §1 Executive Summary. Repeat here only the criteria with technical implications (e.g., launch-time, offline, scale).]
- Cold start under 1.8s on iPhone 13.
- Local save under 500ms, search under 300ms for 5,000 entries.
- Watch queue of 50 entries via WatchConnectivity; no cloud sync in MVP.

---

## §2. Architecture Direction

### Key Architectural Decisions

| # | Decision | Rationale (Why X? Because Y.) | Trade-off |
|---|----------|-------------------------------|-----------|
| 1 | SwiftUI plus MVVM plus Repository with SwiftData store | Because 50 screens share one entry model across phone, widget, and watch, so a single repository with @Observable view models keeps chart recompute under 2s. | Abandons UIKit chart libraries with richer gestures; custom Swift Charts interactions take 1 extra week. |
| 2 | On-device-first, local-only in MVP, no custom server | Because journaling and Health data require GDPR deletion within 30 days and zero text egress, so SwiftData local-only gives encryption without operating a backend or cloud account. | Gives up multi-device sync in MVP (iCloud deferred to Phase 2); export via CSV/PDF is the portability path. |
| 3 | WidgetKit plus AppIntent plus WatchConnectivity queue | Because Lock Screen one-tap and watch offline log are the primary acquisition loops for workers and students, so timeline refresh plus 50-entry watch queue are MVP-critical. | Increases QA matrix to 4 widget families plus 2 complications; timeline throttling needs explicit last-sync labeling. |
| 4 | HealthKit State of Mind two-way sync with timestamp merge | Because iOS 17 users already log in Apple Health, so duplicate logging without merge drops weekly completion by double-entry friction. | Adds permission branching and Disabled-state handling when revoked; review needs precise usage strings. |
| 5 | Local notification scheduler with quiet hours, no remote push | Because streak nudges at 20:00 lift D7 without a server, so 3 local slots plus quiet hours 22:00-07:00 cover workers and students. | No re-engagement for uninstalled or opted-out users; email win-back deferred to Phase 2. |

### Tech Stack

- **Platform**: iOS 17.0 minimum, iPhone primary, Apple Watch Series 6+ watchOS 10+, portrait — detail in PRD §7.1
- **UI Framework**: SwiftUI plus Swift Charts — detail in PRD §7.2
- **Architecture Pattern**: MVVM plus Repository — see decisions above
- **Backend**: SwiftData on-device only, no custom server — detail in PRD §7.3
- **Authentication / Database / Storage**: Device passcode plus Face ID; SwiftData local only; media stored on-device — detail in PRD §7.3
- **AI & ML** (if applicable): On-device rules engine plus "AI Phân tích" button via local model, no network inference — detail in PRD §7.4
- **Third-Party Integrations**: RevenueCat, aggregate analytics — detail in PRD §7.5

> Rule: this section is a SUMMARY. Full specifications stay in PRD §7. If a row here contradicts PRD §7, PRD §7 wins — fix this file, never the reverse.

---

## §3. Execution Notes

### Phasing Assumptions
- MVP ships G1-G10 groups together because charts without check-in and habits have no data, and widgets without watch leave commuters uncovered.
- HealthKit sync ships in MVP, not Phase 2, because State of Mind duplication is a day-one complaint in reviews.
- iCloud sync deferred to Phase 2; MVP is local-only with WatchConnectivity transfer only.
- Weekly + monthly insight reports and the "AI Phân tích" local-model button ship in MVP (#19-#21 P0).
- CBT thought record and year-over-year compare wait for Phase 2 because they need 6 months of taxonomy data plus clinical copy review.
- White-background theme with measured 4.5:1 text contrast ships in MVP because students named daylight legibility as a download reason.

### Technical Risks (pointer)
[Full risk table lives in PRD §11. Repeat here only risks that change the build order.]
- HealthKit review strings block submission, so Health Connect screen plus fallback read-only mode are built in week 2, not week 8.
- Widget throttling hides fresh mood, so AppIntent refresh plus last-sync label are part of widget MVP scope.

### Open Assumptions
- Annual price elasticity for students in Vietnam and Japan pending RevenueCat test by 2027-01-15, owner Product.
- Watch Series 6 performance for Year in Pixels PNG share validated on device by 2026-11-10, owner iOS lead.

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

- [x] **[REQUIRED]** Functional Requirements (Step 6) will use §2 decisions to derive NFRs (§4)
- [x] **[REQUIRED]** Roadmap (Step 8) will use §3 phasing assumptions for phase grouping (§4)
