# CarPlayWidgets — Product Overview

> **Standalone companion to `PRD.md`.** Produced in Step 1 for `size = medium`. Holds vision, architecture direction, tech stack, and execution notes — split out of PRD so PRD stays requirements-focused.
> Downstream readers: FR (Step 6, NFR derivation), Roadmap (Step 8, phase grouping).

---

## §1. Vision Summary

### Vision Statement
Every CarPlay screen feels like its driver's own within two minutes, without touching the phone while driving.

### Goals (pointer)
[Full Goals & KPIs table lives in PRD §4. List here only the 2–3 goals that drive architecture/sequencing decisions.]

- Trial-to-paid ≥ 8% + MRR $30K at month 6 → IAP infrastructure (RevenueCat + receipt validation + paywall A/B) is a Phase-1 architectural citizen, not a bolt-on
- Setup-check pass + sync success ≥ 95% → compatibility-check service and per-car set storage shape the data model from day one
- <150MB app, <2s launch → CloudKit-only backend (no custom server), downsampled assets, no ML SDKs in MVP

### Success Criteria (pointer)
[Measurable success criteria live in PRD §1 Executive Summary. Repeat here only the criteria with technical implications (e.g., launch-time, offline, scale).]
- Cold launch to interactive gallery < 2s (shapes asset pipeline + lazy template loading)
- Editor + library fully offline (SwiftData local-first, CloudKit as sync — not source of truth)
- Scale assumption: 500K users / 6 months on CloudKit private DB (no shared public data → no hotspot partitions)

---

## §2. Architecture Direction

### Key Architectural Decisions

| # | Decision | Rationale (Why X? Because Y.) | Trade-off |
|---|----------|-------------------------------|-----------|
| 1 | MVVM + @Observable, single NavigationStack root | Because the creation flow is strictly linear (gallery → edit → preview → check → sync); a tab-first model would imply peer sections that do not exist yet and complicate the 2-minute funnel | Less flexibility for future peer sections (community, store) — they arrive as pushed stacks in Phase 2/3 |
| 2 | SwiftData local-first + CloudKit private sync (no custom backend) | Because widget data is per-user, low-volume, and must work offline in parking garages; operating zero servers keeps monthly cost ~$550 and removes a backend team dependency | No server-side A/B targeting or cross-user features (community gallery needs a backend later — Phase 3) |
| 3 | WidgetKit small-widget family only, flagged CarPlay-optimized | Because Apple auto-surfaces small widgets + Live Activities in CarPlay with no extra code (per Apple Developer CarPlay page); building custom CarPlay templates is impossible (no public API), so the product IS a WidgetKit-template studio | Feature ceiling is Apple's widget surface (up to 5 tiles, vehicle-dependent stacks); differentiation moves to taste, preview fidelity, and sync UX |
| 4 | RevenueCat for entitlements + paywall | Because trial/annual/pack/restore edge cases (refunds, family sharing, grace periods) are where 1-star reviews come from; RevenueCat handles receipt validation + win-back + A/B so v1 doesn't hand-roll StoreKit 2 logic | Vendor dependency + 1% fee above $10K MTR; mitigated by thin `PaywallService` protocol so StoreKit 2 direct is a swap, not a rewrite |

### Tech Stack

- **Platform**: iOS 26.0+, iPhone (12+ recommended); portrait primary — detail in PRD §7.1
- **UI Framework**: SwiftUI — detail in PRD §7.2
- **Architecture Pattern**: MVVM + @Observable — see decisions above
- **Backend**: CloudKit private DB + SwiftData cache (zero custom server) — detail in PRD §7.3
- **Authentication / Database / Storage**: Sign in with Apple (sync identity only) / CloudKit private + SwiftData / iCloud assets — detail in PRD §7.3
- **AI & ML** (if applicable): none in MVP (editorial curation) — detail in PRD §7.4
- **Third-Party Integrations**: RevenueCat, TelemetryDeck, WeatherKit, Sentry — detail in PRD §7.5

> Rule: this section is a SUMMARY. Full specifications stay in PRD §7. If a row here contradicts PRD §7, PRD §7 wins — fix this file, never the reverse.

---

## §3. Execution Notes

### Phasing Assumptions
- Phase 1 (MVP, 8 weeks): GF-001–GF-004 (Widget Creation, Car Sync, Personal Library, Pro & Packs infra) — the honest paid loop must exist at launch or free users never convert
- Phase 1 ships GF-005 Delight Extras as P0 (startup sound + route weather in MVP) + lyrics pack only if sync ≤1s drift proven in TestFlight
- CarPlay Ultra work is explicitly NOT phased until Hyundai/Kia ship real install base (track via MacRumors roundup quarterly)
- TestFlight (2 weeks, ≥50 testers on real wired+wireless head units) sits between dev-complete and submission — sync success ≥95% is the ship gate

### Technical Risks (pointer)
[Full risk table lives in PRD §11. Repeat here only risks that change the build order.]
- Apple sherlocks templates → build template engine data-driven (JSON-defined templates) so new packs ship without app update
- Exotic head-unit widget failures → setup-check service + troubleshooting guide built in Phase 1, not as post-launch patch

### Open Assumptions
- WeatherKit 500K calls/mo suffices for 500K users (route-weather is opt-in per trip, cached) — owner: dev, resolve by TestFlight metrics
- CloudKit private-DB throughput holds for launch spike — owner: dev, resolve by load estimate in Design stage

---

## §4. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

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
