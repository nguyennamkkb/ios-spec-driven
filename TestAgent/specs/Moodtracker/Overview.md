# Moodtracker — Product Overview

> **Standalone companion to `PRD.md`.** Produced at Stage 2 for `size = large`. Holds vision, architecture direction, tech stack, and execution notes — split out of PRD so PRD stays requirements-focused.
> Downstream readers: Feature Screens (Stage 4), Functional Requirements (Stage 6, NFR derivation), UX Flows (Stage 7), Roadmap (Stage 8, phase grouping).

---

## §1. Vision Summary

### Vision Statement

To become the default 15-second daily habit for people aged 18-30 who want to know what their days are doing to them — and to do one thing differently as a result.

*(Identical in meaning to PRD §4 Vision Statement.)*

### Goals (pointer)

Full Goals & KPIs table lives in PRD §4. Only the goals that constrain build decisions are repeated here.

- **Sub-15-second check-in, every day.** *Why it constrains the build:* this is not a UI polish target, it is an architectural ceiling. It forces the entire daily loop to be local, synchronous and pre-computable — no network round-trip may sit between the first tap and the save confirmation, at any point in the product's design.
- **Insight must be trustworthy enough to act on.** *Why it constrains the build:* a hallucinated or spurious insight destroys retention faster than having no insight at all, and it is the specific failure documented in competitor reviews. This forces a hard separation between the component that *computes* a finding and the component that *writes* it.
- **Monetise without corrupting the habit.** *Why it constrains the build:* because competitor category reviews are dominated by paywall resentment, and because Health & Fitness trials convert overwhelmingly on Day 0, the paywall boundary must be drawn at the capability level and enforced in architecture — not left to per-screen product judgement at the end of the build.

### Success Criteria (pointer)

Measurable success criteria live in PRD §1. Only the criteria with direct technical implications are repeated here.

| Criterion | Target | Technical implication |
|---|---|---|
| Median check-in duration | ≤ 15 s | Daily loop must be fully local and synchronous; no spinner may ever appear on the check-in path |
| Cold launch to interactive | ≤ 1.5 s on iPhone 11 | No blocking network work at launch; insight recompute must be deferred to after first paint |
| Insight recompute | < 400 ms | Statistics must run on a pre-aggregated daily table, not a full-history scan |
| Offline completeness | Full, for all core capability | Every screen except AI Coach must render from the local store with no network attempt |
| Check-in completion rate | ≥ 92% | The check-in path must never branch on network, entitlement or consent state |

---

## §2. Architecture Direction

### Key Architectural Decisions

| # | Decision | Rationale (Why X? Because Y.) | Trade-off |
|---|----------|-------------------------------|-----------|
| 1 | **Local-first persistence with no server-side copy.** SwiftData is the system of record. No CloudKit sync, no account, no check-in data ever written to a server. | Competitor reviews make privacy a buying criterion, not a feature — How We Feel's entire review presence is people praising it for *not* being a subscription, and Daylio leads its listing with "data never leaves your device". More importantly, a server-side copy is the thing users refuse to hand over, so there is nothing to sync and no reconciliation problem to solve. It also means the product is structurally free to run: no backend is on the critical path of the daily loop. | No cross-device continuity at launch, which competitors will use against us ("your data is trapped on one phone"). Mitigated by JSON export and by shipping encrypted iCloud backup of the local store in Phase 2. We also give up a growth loop: no server means no viral or cross-user features without new infrastructure. |
| 2 | **Deterministic statistics compute findings; the on-device language model only phrases them.** Pattern detection is classic statistics (effect size, weekday grouping, tag co-occurrence). The Apple Foundation Models model receives an already-computed finding plus its evidence and returns prose. It is never permitted to compute, infer or extend a finding. | This is the only architecture that makes AC-009 (minimum 7 check-ins), AC-011 (suppress below 0.20 effect size) and AC-012 (list the supporting days) actually enforceable. If the model computes the finding, those three guarantees are unenforceable promises. The separation also means the product still works, at full fidelity, on a device where the model is unavailable. | Insights are only as good as the statistics we choose, and the statistical surface is a smaller design space than a language model's apparent range. The prose can occasionally be flatter than a model free-generating would be. In exchange, the "AI insight" claim becomes auditable — which is what the category is missing. |
| 3 | **Core is offline-complete; AI Coach is the single networked feature, gated behind a per-feature consent capability.** Every screen renders from the local store. AI Coach is one feature module behind one consent gate; if consent is absent the module does not exist rather than showing an upsell. | PRD §1 shows 58% of Gen Z report regular digital fatigue, which is a hard ceiling on app count. A product that quietly phones home is the fastest way to lose a user who installed it precisely because it does not. Separating "offline" from "AI disabled" means declining AI costs the user nothing in the core loop — which is also exactly what AC-019 and AC-022 require, and what makes the free tier defensible. | Two consent states and two failure modes to test instead of one. A user who wants AI must grant it before they can evaluate it, which costs some trial conversion. We accept the retention over the conversion. |
| 4 | **Single-root stack navigation, no persistent tab bar.** One root screen ("Today"); every other destination is pushed or presented as a sheet. | The product has exactly one daily verb — check in — and a tab bar would dilute it while permanently occupying the lower third of the screen that the check-in controls need in the thumb zone. A daily-verb product should spend its chrome on the verb. It also keeps the door open for Home Screen widgets and, in Phase 2, a Watch complication, which are the right home for persistent navigation affordances — a tab bar only makes sense inside the app. | Deeper navigation requires a back affordance everywhere and costs more taps to reach secondary destinations than a tab bar would. Reachability of History and Insights suffers, which Stage 5 must solve with deliberate entry points rather than a persistent bar. |
| 5 | **Entitlement and consent are capability gates, not screen-level checks.** The paywall boundary and the AI consent boundary are resolved once, at the capability layer, and each screen declares what it needs rather than deciding whether to charge. | PRD §9 fixes the commercial rule that the daily check-in, the on-device insight engine and 30 days of history are permanently free. If that rule is enforced per screen it will erode — some screen will paywall something it should not. Capability gates make AC-019 structurally true rather than a review finding. | Indirection cost: a screen author must declare capabilities correctly or the gate will silently admit or block. Requires a code-level test asserting the daily loop resolves to zero gated capabilities. |
| 6 | **Insight recompute is pre-aggregated, incremental and deferred past first paint.** A per-day aggregate table is maintained on every write; recompute reads the aggregate, never the raw history. Recompute runs on foreground and on background refresh, never during launch. | AC-013 requires the app to open onto something useful, and the cold-launch budget is 1.5 s on the oldest supported device. Scanning raw history at launch would spend the entire budget on a screen the user cannot yet see. The aggregate table is also what makes the 400 ms recompute target reachable as history grows to years rather than months. | The aggregate is a second source of truth that must stay consistent with raw history. Back-fill and erase both need to invalidate and rebuild it; those are the paths most likely to drift and need explicit tests. |

### Tech Stack

- **Platform**: iOS 26.0 minimum; iPhone 11 and later; portrait primary with landscape supported for report reading — detail in PRD §7.1
- **UI Framework**: SwiftUI — detail in PRD §7.2
- **Architecture Pattern**: MVVM with a feature-module split (`Core`, `CheckIn`, `Insights`, `Reports`, `Planning`, `History`, `AI`, `Subscription`, `Privacy`) — detail in PRD §7.2, decisions 1–6 above
- **Backend**: Minimal stateless API for subscription receipt validation and the AI Coach proxy only. No user account system. No check-in data server-side — detail in PRD §7.3
- **Authentication / Database / Storage**: No authentication; StoreKit 2 receipt identifies the entitlement. SwiftData local store as system of record; optional encrypted iCloud backup of that store in Phase 2 — detail in PRD §7.3
- **AI & ML**: Apple Foundation Models framework on device for phrasing pre-computed findings; cloud LLM behind a first-party proxy for AI Coach only, behind per-feature consent — detail in PRD §7.4
- **Third-Party Integrations**: TelemetryDeck (opt-in analytics), Sentry (crash reporting, redacted breadcrumbs), StoreKit 2 — detail in PRD §7.5

> Rule: this section is a SUMMARY. Full specifications stay in PRD §7. If a row here contradicts PRD §7, PRD §7 wins — fix this file, never the reverse.

---

## §3. Execution Notes

### Phasing Assumptions

Which PRD §5 scope lands in which roadmap phase and why. Full timeline in PRD §13.

- **P0 check-in engine before anything else.** Feature group G2 (UC-006–UC-012) is the only thing in the product with a hard numeric target attached (≤ 15 s) and the only thing every other group depends on. Building it first means the aggregate table (§2 decision 6) exists before Insights needs it.
- **Consent framework (G1, G9) ships with the feature it gates, not before it.** A consent framework built ahead of the thing it governs is untestable. Notification consent ships with check-in; AI consent ships with AI Coach; biometric lock ships with the local store.
- **Insight engine (G3) ships before reports (G4).** Reports are a presentation of the same aggregate the insight engine reads. Shipping G4 first would produce charts without findings — which is precisely the failure mode that made Daylio's reviewer say "why pay for another subscription?"
- **Subscription (G8) ships before AI Coach (G5).** AI Coach has a metered, paid capability with a real cost line. Charging for it requires the entitlement and metering system to already exist; shipping AI first would mean either absorbing the cost or hand-rolling a second paywall.
- **Phase 2 (widgets, Watch, HealthKit, Siri) is entirely additive.** None of it changes the local store schema in a breaking way, which is the point of taking Decision 1 now.

### Technical Risks (pointer)

Full risk table lives in PRD §11. Only the risks that change build order are repeated here.

- **Insight engine produces confident nonsense** (PRD §11) — this is a build-order risk, not a polish risk. Decision 2's compute/phrase separation must be enforced by a test that asserts the model is never invoked with raw history, or every downstream claim of trustworthiness is false.
- **iOS 26 minimum version caps the market** (PRD §11) — affects whether a second, statistics-only build for older devices is ever needed. Resolved empirically by monitoring conversion by OS version, so it must be instrumented from Day 1 rather than added later.
- **Note content accidentally reaches the cloud** (PRD §11) — requires the payload-redaction test in PRD §7.7 to be written with the AI module, not reviewed into it afterwards.

### Open Assumptions

| Assumption | Owner | Resolve by |
|---|---|---|
| Launch language set of 12 and 16 launch storefronts (PRD §7.1) are the right scope for the first release. | Product owner, confirmed at Stage 3 UI-direction approval | Stage 3 approval |
| Competitor IAP tier prices for stoic. and Balance remain unverified (PRD Evidence Table) — not blocking, our own pricing is already fixed in PRD §9. | Product owner | Stage 8, only if a competitive-pricing slide is required |
| Blended ARPU of $24 annualised (PRD §4) is achievable at a $4.99/mo · $29.99/yr · $59.99 lifetime price mix. | Finance/Product, using Adapty and RevenueCat category benchmarks at Day 90 | Month 3 |
| 17-day trial length (PRD §9) is the right window. RevenueCat data shows 17–32 day trials converting at 42.5% versus 25.5% for trials under 4 days, but the comparison is across all categories, not Health & Fitness specifically. | Product owner, reviewed at first trial cohort readout | Month 2 |
| Cost per AI Coach exchange ≤ $0.004 (PRD §7.4) holds at the model and prompt design selected during implementation. | Engineering lead | End of AI Coach build |

---

## §4. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

- [x] **[REQUIRED]** §1 Vision Statement matches PRD §4 verbatim in meaning (no drift)
- [x] **[REQUIRED]** §2 has ≥ 3 architectural decisions, each with rationale + trade-off — 6 provided (Decision 1–6), each with a named cost
- [x] **[REQUIRED]** §2 Tech Stack rows all point to PRD §7 detail (no orphan claims) — every row names its PRD §7 subsection
- [x] **[REQUIRED]** No contradiction with PRD §7 — every §2 claim restates or summarises PRD §7; the navigation model, the iOS 26 minimum, the persistence choice and the AI split all match PRD §7.2, §7.1, §7.3 and §7.4 respectively. No row asserts anything PRD §7 does not.
- [x] **[REQUIRED]** §3 lists phasing assumptions + open assumptions with owners — 5 phasing assumptions, 5 open assumptions each with a named owner and a resolution date
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** Functional Requirements (Stage 6) will use §2 decisions to derive NFRs — Decisions 1, 2, 3 and 6 each carry an explicit measurable target that becomes an NFR; Decision 4 becomes a navigation and reachability constraint; Decision 5 becomes a paywall-boundary NFR
- [x] **[REQUIRED]** Roadmap (Stage 8) will use §3 phasing assumptions for phase grouping — the 5 assumptions above define the build order within and across the 4+ required phases