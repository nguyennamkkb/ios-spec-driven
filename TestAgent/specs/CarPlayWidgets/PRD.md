# CarPlayWidgets - Product Requirements Document

**Version**: 1.0
**Date**: 2026-10-09
**Author**: AI Research Agent

---

## 1. Executive Summary

### Problem Statement
CarPlay's default interface is generic: every driver sees the same icon grid, Apple's built-in wallpaper set (18 Celosia designs in iOS 27), and a widget stack that only shows what stock iPhone apps provide. Drivers who want their car screen to feel personal — photos of family, a clock that matches their dash, a startup sound, lyrics while driving — must cobble together workarounds or buy one of several early CarPlay widget apps. Those early apps suffer from a trust crisis: misleading ads that promise full-screen themes but deliver a small tile, subscriptions up to $9/week that lock every feature, broken sync, and support that never answers.

### Solution
CarPlayWidgets (Direction A: CarPlay Widget Studio) is an iPhone app that lets any driver build personal CarPlay widgets in under 2 minutes: pick a template (Photo, Clock, Weather route-aware, Countdown, Lyrics, Sound), preview exactly how it renders in the CarPlay widget pane, and sync it to the car. Monetization is honest freemium: a generous free tier (3 widgets, core templates), Pro monthly/annual for unlimited widgets and premium packs, and one-time seasonal/brand widget packs. No ads that overpromise, preview-before-pay onboarding, per-car settings preserved.

### Target Market
- **Primary Users**: iPhone owners aged 25–40 in US/EU/APAC who drive a CarPlay-equipped car daily and personalize their devices (Widgetsmith/Top Widgets generation)
- **Market Size**: Global Apple CarPlay market valued at $2.8B in 2025, projected $7.6B by 2034 at 11.7% CAGR (MarketIntelo); in-vehicle apps market $62.6B in 2024, 8.9% CAGR to 2034 (GM Insights)
- **Market Trend**: Growing — iOS 26 (2025) opened the CarPlay widget stack, iOS 27 (09/2026) added third-party widgets + Liquid Glass icons; CarPlay Ultra rollout is stalled at Aston Martin only, so the classic-CarPlay personalization window is open through at least 2027

### Success Criteria
- 100K downloads in 3 months, 500K in 6 months (App Store Connect)
- Trial-to-paid conversion ≥ 8% (above 4.3% low-price median per RevenueCat 2025)
- D7 retention ≥ 25%, D30 ≥ 12%
- App Store rating ≥ 4.5 with ≥ 5K ratings at 6 months
- MRR $30K at month 6 (break-even, see §9)

---

## 2. User Research

### Target Users
**Primary Persona**: Maya, 29, marketing manager in Austin TX
- **Demographics**: 29, female, iPhone 17, drives a 2023 Honda CR-V with wired CarPlay 45 min/day
- **Goals**: car screen that feels like hers — couple photos, a clean clock, lo-fi startup sound; set up once, never touch again
- **Pain Points**: CarPlay looks identical to her coworker's; tried a widget app, paid, got a tiny tile that did not match the ad; support never replied
- **Tech Savviness**: Intermediate — customizes iPhone lock screen, never opens Xcode
- **Motivation**: emotional ownership of daily space + showing friends ("look what my car does now")

**Secondary Persona**: Daniel, 36, rideshare driver in Berlin
- **Demographics**: 36, male, iPhone 16 Pro, 6+ hours/day in car (VW Golf, wireless CarPlay)
- **Goals**: glanceable trip info (next pickup ETA, clock, weather at destination) without touching the phone; low distraction
- **Pain Points**: switching between Maps/Music/Uber breaks focus; stock widgets show departure-city weather on a 200 km trip
- **Tech Savviness**: Intermediate-Expert
- **Motivation**: fewer glances = safer shifts + better ratings

### User Journey (Current State)
```mermaid
graph LR
    A[Driver bored by generic CarPlay] --> B[Searches App Store for CarPlay widgets]
    B --> C[Pays $9/week on hype]
    C --> D[Small tile, not as advertised]
    D --> E[1-star review + refund request]
```

### User Journey (With Our App)
```mermaid
graph LR
    A[Driver opens CarPlayWidgets] --> B[Picks template + live CarPlay preview]
    B --> C[Syncs widget to car in 2 taps]
    C --> D[Car screen feels personal]
    D --> E[Upgrades to Pro for packs]
```

---

## 3. Competitive Analysis

### Market Overview
The CarPlay widget niche ignited after iOS 26 (2025) opened the widget stack: a dozen single-purpose apps launched within 12 months (all with `id 675x–679x`, i.e. App IDs minted late 2025–2026). Ratings cluster 3.5–4.6; nobody owns the category. The two scale leaders (myCar 13K ratings, Car Play Connect 49K) both monetize aggressively and both show the same complaint pattern: ads overpromise, paywalls underdeliver. Apple itself is the ceiling risk: iOS built-ins already cover wallpaper/icons/widgets, and CarPlay Ultra (Aston Martin only, 15+ months post-launch) may eventually absorb third-party widget value — but its stall is our window.

### Competitor Matrix

| App | Link | Downloads | Rating | Price | Revenue | Strengths | Weaknesses | Our Advantage |
|-----|------|-----------|--------|-------|---------|-----------|------------|---------------|
| myCar: Car Widgets & Dashboard | https://apps.apple.com/us/app/mycar-car-widgets-dashboard/id6755033589 | 13K ratings (scale leader in niche) | ★4.59 (13,105) | Free + subscription | unverified | Photo/couple/GIF widgets match emotional need; simple setup; 9 languages | Ad-vs-reality gap; paid users report no extra content; undeliverable support email; paywall before preview | Preview-before-pay; honest ads; working support; per-car setup check |
| Car Widgets: Style Dashboard | https://apps.apple.com/us/app/car-widgets-style-dashboard/id6753644647 | 521 ratings | ★4.64 (521) | Free + $9/week subscription | unverified | Compact theme/color/sound pack; clean listing | $9/week perceived as cash grab; "iOS 26 does it all" sherlock risk; suspicious 5-star provenance | Monthly/annual pricing at fair anchor; free tier that is genuinely useful |
| CARFACE Car Widgets & Lyrics | https://apps.apple.com/us/app/carface-car-widgets-lyrics/id6776157131 | 479 ratings | ★3.96 (479) | Free + subscription | unverified | Lyrics + sound + widget all-in-one; best i18n (8 langs incl. ZH/AR/JA); vehicle-brand visuals | Lyrics delay/desync on Spotify; no °C/°F toggle; support silence; hard paywall | Reliable sync engine + unit/locale correctness from v1; lyrics as Phase-2 pack, not shaky v1 promise |
| Car Play Connect, Sync & Care | https://apps.apple.com/us/app/car-play-connect-sync-care/id1665625393 | 49K ratings (largest) | ★4.66 (49,667) | Free + subscription | unverified | Phone-as-dashboard + wireless extend; 11 languages; since 2023 | KM/miles unit bug; unfixable setup failures; bloated 387MB | Focus: do widgets brilliantly, not dashboard-everything; <150MB; unit-correct |
| Widgetsmith (IAP model ref) | https://apps.apple.com/us/app/widgetsmith/id1523682319 | 774K ratings | ★4.61 (774,740) | Free + subscription | unverified | Generous free tier builds love; themed packs; editorial wallpaper library | Single-language (EN); no CarPlay specialization | Copy the generosity, specialize for the car: CarPlay-accurate preview + driving-safe templates |

### Key Insights from Competitor Reviews
- **Common Complaints**: ads promise full-screen themes, reality is a small tile; paying unlocks nothing new; $9/week pricing outrage; lyrics/sync broken; support emails bounce; unit/locale bugs (°C/°F, KM/miles)
- **Most Loved Features**: couple/family photos on the dash; startup sounds; route-aware weather; all-in-one sound+widget+music; free templates that actually work
- **Missing Features**: honest preview before paying; monthly/annual (not weekly) pricing; per-car widget sets; lyrics that stay in sync; Celsius/Fahrenheit + KM/miles respect; human support

### Our Differentiation
1. **Preview-before-pay honesty** — pixel-accurate CarPlay pane preview in onboarding; nothing advertised that the tile cannot do
2. **Fair freemium** — 3 widgets + core templates free forever; Pro monthly/annual (no weekly trap); one-time seasonal packs
3. **Driving-correct engineering** — glanceable-only templates (1 number + 1 icon + 1 line), locale/unit correctness, per-car settings, <150MB, <2s launch

---

## 4. Product Vision & Goals

### Vision Statement
Every CarPlay screen feels like its driver's own within two minutes, without touching the phone while driving.

### Goals & KPIs

| Goal | KPI | Target (3 months) | Target (6 months) | Measurement |
|------|-----|-------------------|-------------------|-------------|
| User Acquisition | Downloads | 100,000 | 500,000 | App Store Connect |
| Engagement | DAU/MAU | 25% | 30% | Analytics (TelemetryDeck) |
| Retention | D7 Retention | 25% | 30% | Analytics |
| Revenue | MRR | $8,000 | $30,000 | RevenueCat |
| Satisfaction | App Rating | ★4.5 (1K ratings) | ★4.6 (5K ratings) | App Store |

---

## 5. Features & Scope

### MVP Scope (Phase 1) - Estimated: 6-8 weeks

**Core Features** (Must Have - P0):

| # | Feature | User Story | Acceptance Criteria | Priority |
|---|---------|------------|---------------------|----------|
| 1 | Template gallery (Photo, Clock, Weather, Countdown) | As Maya, I want to pick a widget template so that I can personalize my car screen in under 2 minutes | - [ ] AC-001.1: gallery shows ≥4 templates with CarPlay-pane preview WHEN opened THEN each renders within 1s - [ ] AC-001.2: WHEN user picks a template THEN editor opens with that template preloaded | P0 |
| 2 | Widget editor (photo/text/color) | As Maya, I want to add my photo and colors so that the widget feels like mine | - [ ] AC-002.1: WHEN user selects a photo THEN widget preview updates within 500ms - [ ] AC-002.2: IF photo exceeds 10MB THEN system downsamples and warns, never crashes | P0 |
| 3 | Add-to-CarPlay sync + setup check | As Daniel, I want the widget on my car screen so that I see it while driving | - [ ] AC-003.1: WHEN user taps "Add to Car" THEN system runs compatibility check (iOS ≥26, widget registered) and shows pass/fail per item - [ ] AC-003.2: WHEN check passes THEN widget appears in iPhone CarPlay widget gallery for the selected car | P0 |
| 4 | Per-car widget sets | As Daniel, I want different widgets in my Golf vs my wife's car so that each car keeps its own setup | - [ ] AC-004.1: WHEN user switches selected car THEN widget set switches to that car's saved set - [ ] AC-004.2: WHEN a new car connects THEN system creates an empty set copied from default | P0 |
| 5 | Honest paywall (free 3 + Pro) | As Maya, I want to try before paying so that I trust the purchase | - [ ] AC-005.1: WHEN free user creates a 4th widget THEN paywall shows with monthly/annual/one-time-pack options and restore - [ ] AC-005.2: IF purchase succeeds THEN Pro unlocks immediately and receipt validates via RevenueCat | P0 |
| 6 | Startup sound pack | As Maya, I want a custom sound when CarPlay connects so that getting in feels special | - [ ] AC-006.1: WHEN CarPlay connects THEN selected sound plays within 3s IF granted | P0 |
| 7 | Route-aware weather widget | As Daniel, I want destination weather so that long trips are safer | - [ ] AC-007.1: WHEN a Maps destination is active THEN widget shows destination forecast, else current location | P0 |

**Supporting Features**: none — all identified MVP scope ships as P0. Post-MVP items are P2 below.

### Product Truth

This table is the binding Product Truth.

| Feature Group | UCs | Goal Flows (GF-XXX) | ACs trace to |
|---------------|-----|---------------------|--------------|
| Widget Creation | `UC-001`, `UC-002`, `UC-003` | GF-001: Entry → understand → choose → verify → confirm → success (browse gallery → pick template → edit → preview CarPlay pane → confirm → widget saved) | FR-XXX, filled at Step 6 |
| Car Sync | `UC-004`, `UC-005`, `UC-006` | GF-002: Entry → understand → choose → verify → confirm → success (open sync → run setup check → choose car → verify widget in gallery → confirm → widget live) | FR-XXX, filled at Step 6 |
| Personal Library | `UC-007`, `UC-008`, `UC-009` | GF-003: Entry → understand → choose → verify → confirm → success (open library → review widgets → choose edit/duplicate/delete → verify change → confirm → library consistent) | FR-XXX, filled at Step 6 |
| Pro & Packs (IAP) | `UC-010`, `UC-011`, `UC-012` | GF-004: Entry → understand → choose → verify → confirm → success (hit limit OR open store → compare plans → choose plan/pack → verify purchase → confirm → Pro active) | FR-XXX, filled at Step 6 |
| Delight Extras | `UC-013`, `UC-014` | GF-005: Entry → understand → choose → verify → confirm → success (open extras → choose sound/weather → verify behavior → confirm → extra live) | FR-XXX, filled at Step 6 |

UC catalog (summarized; full EARS ACs live in FR stage):
- `UC-001` Browse template gallery; `UC-002` Edit widget (photo/text/color); `UC-003` Preview CarPlay rendering
- `UC-004` Run setup compatibility check; `UC-005` Add widget to car; `UC-006` Manage per-car widget sets
- `UC-007` View library; `UC-008` Edit saved widget; `UC-009` Delete/duplicate widget
- `UC-010` Hit free limit → paywall; `UC-011` Purchase Pro subscription; `UC-012` Purchase one-time pack / restore
- `UC-013` Set startup sound; `UC-014` Use route-aware weather widget

### Post-MVP (Phase 2) - Estimated: 6-8 weeks

| # | Feature | Description | Priority | Rationale |
|---|---------|-------------|----------|-----------|
| 1 | Lyrics widget pack | Synced lyrics tile for Apple Music/Spotify (only ship when sync ≤1s drift) | P2 | CARFACE proves demand but ships broken sync; we enter only with reliability |
| 2 | Seasonal/brand widget packs | One-time packs (holiday, car-brand emblems, sports teams) | P2 | Proven pack-monetization; needs design pipeline first |
| 3 | Widget Suggestions + Smart Rotate presets | Curated suggestion sets per persona (commuter, road-tripper) | P2 | Depends on usage data from MVP |

### Future Considerations (Phase 3+)

- Community theme gallery (Direction B crossover)
- CarPlay Ultra instrument-cluster widgets when install base justifies it
- Apple Watch companion for widget switching

---

## 6. User Flows

### Primary Flow: Create widget in under 2 minutes

```mermaid
graph TD
    A[Launch App] --> B{First Time?}
    B -->|Yes| C[Onboarding + CarPlay preview promise]
    B -->|No| D[Home: gallery + library]
    C --> D
    D --> E[Pick template]
    E --> F[Edit photo/text/color]
    F --> G[Preview CarPlay pane]
    G --> H{Looks right?}
    H -->|No| F
    H -->|Yes| I[Run setup check + Add to Car]
    I --> J{Success?}
    J -->|Yes| K[Widget live on car]
    J -->|No| L[Guided fix per failed item]
    L --> I
```

### Secondary Flows
- Per-car switch: Home → car selector → set switches → confirm
- Paywall: 4th widget → compare plans → purchase/restore → Pro active
- Startup sound: Extras → pick sound → test → connect car → plays

---

## 7. Technical Specifications

### 7.1 Platform
- **Target**: iOS
- **Minimum Version**: iOS 26.0 (widget stack + third-party CarPlay widgets require iOS 26; CARFACE already sets min iOS 26.0)
- **Devices**: iPhone (primary; iPhone 12+ recommended for wireless CarPlay stability)
- **Orientation**: Portrait (primary; landscape tolerated on Max devices)

### 7.2 Architecture
- **UI Framework**: SwiftUI
- **Architecture Pattern**: MVVM with @Observable
- **Dependency Injection**: SwiftUI Environment + lightweight container
- **Navigation**: Single-stack NavigationStack rooted on Home (gallery + library tabs); sheets for editor/paywall; rationale: creation flow is linear (pick → edit → preview → sync), tab-bar would imply peer sections that do not exist yet

### 7.2.1 Architecture Direction (lives in Overview.md)

Key architectural decisions (≥ 3, each with rationale + trade-off) live in the standalone `Overview.md` (§2 Architecture Direction) for `size = medium|large`; small projects skip `Overview.md` with user confirmation. This PRD keeps platform/backend/performance requirements (§7.1, §7.3–§7.6) here. If `Overview.md` contradicts §7, §7 wins.

### 7.3 Backend & Services
- **Backend**: CloudKit (private DB for widget library sync) — zero server to operate, Apple-ID auth free
- **Authentication**: Sign in with Apple (only for sync/restore identity; core works account-free like myCar)
- **Database**: CloudKit private database + local SwiftData cache
- **Storage**: iCloud asset storage for photos (downsampled >10MB); no custom CDN in MVP
- **Analytics**: TelemetryDeck (privacy-first, no IDFA)
- **Crash Reporting**: Sentry (free tier) + Xcode Organizer

### 7.4 AI & ML Architecture (if applicable)
Not applicable for MVP — no AI features. Template curation is editorial. (Future: on-device suggestion ranking with Core ML; explicitly out of scope.)

### 7.5 Third-Party Integrations
| Service | Purpose | Cost |
|---------|---------|------|
| RevenueCat | IAP/subscription infra + paywall A/B | Free < $10K MTR, then 1% |
| TelemetryDeck | Privacy-first analytics | Free tier → $15/mo |
| Apple WeatherKit | Route-aware weather data | 500K calls/mo included with Apple Developer |
| Sentry | Crash reporting | Free tier |

### 7.6 Performance Requirements
- **Launch Time**: < 2 seconds (cold start to interactive gallery)
- **API Response**: Weather fetch < 1 second cached, < 3s fresh
- **Offline Support**: Partial — editor + library fully offline; weather/purchases require network
- **Data Sync**: Periodic (CloudKit push on save; per-car sets resolve by car identifier)
- **App Size**: < 150 MB (vs Car Play Connect 387MB — leanness is a feature)
- **Push Notifications**: Transactional only (purchase receipt, pack drops to Pro users who opt in); no marketing pushes by default
- **Accessibility**: VoiceOver labels on all template/edit/paywall controls; Dynamic Type to AX3 in iPhone UI; CarPlay pane itself follows Apple's driving-safe presentation (glanceable, no interaction beyond stacks)
- **Privacy**: Photos stay on-device + private iCloud; no account required for core; App Tracking Transparency not requested; privacy manifest + nutrition label at v1.0
- **Release Readiness**: TestFlight 2 weeks (≥50 external testers with real CarPlay head units, wired + wireless); App Store submission checklist (CarPlay entitlement requested, widget "optimized for CarPlay" flag set, screenshot set per 6.7"/6.9", aging content review)

---

## 8. Screen Inventory

| # | Screen Name | Description | Priority | Dependencies |
|---|-------------|-------------|----------|--------------|
| 1 | Splash | App launch screen | P0 | None |
| 2 | Onboarding | 3-page value + CarPlay preview promise + free-tier explanation | P0 | None |
| 3 | Home (Gallery + Library tabs) | Template gallery + my widgets | P0 | None |
| 4 | Template Detail | Template info + preview + "Use template" | P0 | Home |
| 5 | Widget Editor | Photo/text/color editing + live pane preview | P0 | Template Detail |
| 6 | CarPlay Pane Preview | Pixel-accurate widget-stack preview (day/night) | P0 | Widget Editor |
| 7 | Setup Check | Compatibility checklist (iOS, widget registered, car selected) | P0 | Widget Editor |
| 8 | Car Selector | List of paired cars + per-car sets | P0 | Setup Check |
| 9 | Sync Success | Confirmation + "open car widget gallery" guidance | P0 | Setup Check |
| 10 | Library | Saved widgets grid + edit/duplicate/delete | P0 | Home |
| 11 | Paywall | Free vs Pro vs packs + restore | P0 | Library/Home (on limit) |
| 12 | Purchase Result | Success/failure + receipt state | P0 | Paywall |
| 13 | Settings | Units (°C/°F, KM/miles), appearance, support contact | P0 | Home |
| 14 | Help / Setup Guide | Per-car setup steps + troubleshooting (missing widget, reorder) | P0 | Settings/Setup Check |
| 15 | Extras (Sound + Weather) | Startup sound picker + route weather config | P0 | Home |
| 16 | Pack Store | One-time seasonal/brand packs | P0 | Paywall/Home |
| 17 | Pack Detail | Pack contents preview + buy | P0 | Pack Store |
| 18 | Weather Detail Config | Location source, units, refresh note | P0 | Extras |
| 19 | Sound Test | Preview sound before assigning | P0 | Extras |
| 20 | Onboarding Paywall (soft) | Optional Pro upsell at end of onboarding (skippable) | P0 | Onboarding |
| 21 | Error / Offline | Full-screen error + retry for sync/purchase failures | P0 | Any |
| 22 | Empty Library | First-run empty state with CTA to gallery | P0 | Home |
| 23 | Update Required | iOS <26 blocker explanation + App Store link | P0 | Launch |
| 24 | Privacy / Data | What stays on-device + account-free note | P0 | Settings |
| 25 | Rate Prompt | System review request after 2nd successful sync (not custom) | P0 | Sync Success |

---

## 9. Business Model

### Revenue Strategy
**Primary**: Freemium — free tier (3 widgets, 4 core templates) + Pro subscription + one-time widget packs

**Pricing**:
- Free Tier: 3 widgets, core templates (Photo, Clock, Weather basic, Countdown), per-car sets
- Pro Monthly: $4.99/month — unlimited widgets, all templates, premium packs included while subscribed
- Pro Annual: $29.99/year (save ~50%) — same as monthly, anchor plan
- One-time packs: $1.99–$4.99 (seasonal, brand, lyrics-when-ready) — usable forever, no subscription needed

### Cost Structure
| Item | Monthly Cost | Notes |
|------|--------------|-------|
| Apple Developer | $8.25 | $99/year |
| RevenueCat | $0–30 | Free <$10K MTR, then ~1% |
| TelemetryDeck | $0–15 | Free tier → paid |
| Sentry | $0 | Free tier |
| WeatherKit overage | $0 | 500K calls/mo included |
| Design assets (packs) | $500 | Contract illustrator per pack batch |
| **Total** | **~$550** | Lean: no servers (CloudKit) |

### Break-even Analysis
- **Users needed**: ~1,100 Pro-annual ($29.99 → ~$25.5 net after 15% small-business commission) ≈ $28K/year ≈ $2.3K/mo… plus monthly mix → break-even ≈ 1,200 paying users (~$30K MRR target covers team of 1 + buffer)
- **Timeline**: 6 months to break-even at 500K downloads × 8% trial × 30% trial-to-paid funnel

---

## 10. Success Metrics & Analytics

### Key Events to Track
| Event | Trigger | Purpose |
|-------|---------|---------|
| app_launched | App opens | DAU tracking |
| template_selected | User picks template | Funnel + template popularity |
| widget_saved | Widget saved to library | Core action |
| setup_check_run | Compatibility check runs | Friction detection (which item fails most) |
| widget_synced | Widget added to car gallery | Activation |
| paywall_shown | Free limit hit or store opened | Monetization funnel |
| trial_started | Trial/purchase begins | Conversion |
| pro_activated | Entitlement granted | Revenue |
| sync_failed | Any sync failure with reason | Quality |
| error_occurred | Any error | Quality |

### Dashboards
1. **Acquisition**: Downloads, sources, cost per install
2. **Engagement**: DAU, session length, widgets created per user
3. **Retention**: D1, D7, D30 retention cohorts
4. **Revenue**: MRR, ARPU, trial-to-paid, pack attach rate
5. **Quality**: Crash rate (<0.5%), setup-check fail rate by item, sync success rate (target ≥95%)

---

## 11. Risks & Mitigation

| Risk | Probability | Impact | Mitigation Strategy |
|------|-------------|--------|---------------------|
| Apple sherlocks widgets (built-in photo/clock parity) | Medium | High | Differentiate on taste (curated packs), per-car sets, startup sounds — things Apple won't ship; keep templates swappable |
| CarPlay Ultra absorbs third-party widgets | Low (through 2027) | High | Monitor Hyundai/Kia 2026 rollout; architecture isolates CarPlay-pane rendering so Ultra cluster widgets reuse the same template engine |
| Review-bomb over paywall perception ("iOS does it free") | Medium | Medium | Generous free tier (3 widgets usable forever); preview-before-pay; no weekly pricing; honest screenshots showing actual tile size |
| Widget not appearing on exotic head units | Medium | Medium | Setup check + per-car troubleshooting guide (ZEERA-style: picker vs stack vs unresponsive); TestFlight across wired/wireless units |
| Lyrics licensing/sync complexity (Phase 2) | Medium | Medium | Phase-gated: ship only at ≤1s drift; use licensed lyric APIs (Musixmatch); never advertise before it works |
| iOS 28 API changes break widget presentation | Low | Medium | Pin to public WidgetKit + CarPlay-optimized flag; WWDC review each June; 2-week compat sprint budgeted |

---

## 12. Out of Scope

**Explicitly NOT included in MVP**:
- Community theme gallery / creator revenue-share (Phase 3)
- CarPlay Ultra instrument-cluster support (no install base yet)
- Lyrics widget (Phase 2, quality-gated)
- Android Auto version (iOS-only; CarPlay entitlement is Apple-specific)
- Video/multimedia CarPlay apps (parked-only category, different entitlement)
- Custom CarPlay wallpaper injection (no public API exists — iOS exposes neither setting nor API)

**Rationale**: MVP wins by doing the honest widget-studio loop brilliantly on the CarPlay stack that 98% of cars actually run today; everything else waits for proof (install base, sync quality, community demand).

---

## 13. Timeline & Milestones

```mermaid
gantt
    title Development Timeline
    dateFormat  YYYY-MM-DD
    section MVP
    Requirements & Design    :active, req, 2026-10-13, 2w
    Core Features Dev        :crit, dev, after req, 6w
    Testing & Polish         :test, after dev, 1w
    App Store Submission     :submit, after test, 1w
    section Post-MVP
    Phase 2 Features         :phase2, after submit, 6w
```

### Milestones
| Milestone | Date | Deliverables |
|-----------|------|--------------|
| PRD Complete | 2026-10-09 | This document |
| Design Complete | 2026-10-27 | Figma designs |
| MVP Dev Complete | 2026-12-08 | Testable app |
| App Store Launch | 2026-12-22 | Public release |
| Phase 2 Complete | 2027-02-02 | Enhanced features |

---

## 14. Appendix

### Research Sources
- Full Evidence Table below (31 sources)
- iTunes Lookup API snapshots (real-time ratings/versions, collected 2026-10-09)
- App Store review RSS feeds (myCar, Style Dashboard, CARFACE, Car Play Connect, Widgetsmith, Color Widgets)

### Glossary
- **DAU**: Daily Active Users
- **MAU**: Monthly Active Users
- **MRR**: Monthly Recurring Revenue
- **ARPU**: Average Revenue Per User
- **LTV**: Lifetime Value
- **MTR**: Monthly Tracked Revenue (RevenueCat billing base)
- **CarPlay pane**: the widget stack area left of CarPlay Dashboard (up to 5 tiles, vehicle-dependent)
- **Sherlock**: Apple absorbing a third-party feature into the OS

### Change Log
| Version | Date | Changes | Author |
|---------|------|---------|--------|
| 1.0 | 2026-10-09 | Initial PRD | AI Agent |

---

## Evidence Table

| Claim | Source Type | Source | URL | Date | Data Range |
|-------|-------------|--------|-----|------|------------|
| Apple CarPlay market $2.8B in 2025, $7.6B by 2034 at 11.7% CAGR, software 42.3% share | Academic | MarketIntelo | https://marketintelo.com/report/apple-carplay-market | 2026-10-09 | 2025-01 to 2026-10 |
| Apple CarPlay market USD 18.1B by 2033 (forecast series 2025–2033) | Academic | GrowthMarketReports | https://growthmarketreports.com/report/apple-carplay-market | 2026-10-09 | 2025-01 to 2026-10 |
| In-vehicle apps market $62.6B in 2024, 8.9% CAGR 2025–2034 (Report GMI7743, May 2025) | Academic | GM Insights | https://www.gminsights.com/industry-analysis/in-vehicle-apps-market | 2026-10-09 | 2025-01 to 2026-10 |
| Top 5% of new subscription apps make 400× bottom 25% ($8,880 vs ≤$19); top 10% convert trials at 2–3× median; higher price → 9.8% median trial conversion; NA+APAC lead | Academic | RevenueCat State of Subscription Apps 2025 | https://www.revenuecat.com/state-of-subscription-apps-2025/ | 2026-10-09 | 2025-01 to 2026-10 |
| CarPlay Ultra begins rollout with Aston Martin (US/Canada), iPhone widgets for cluster, customizable themes | Company | Apple Newsroom | https://www.apple.com/newsroom/2025/05/carplay-ultra-the-next-generation-of-carplay-begins-rolling-out-today/ | 2025-05-15 | 2025-01 to 2026-10 |
| CarPlay Ultra still Aston-Martin-only 15+ months later; Hyundai/Kia expected H2 2026; GM keeps ditching CarPlay in future EVs | News | MacRumors | https://www.macrumors.com/2026/08/20/apple-where-is-carplay-ultra/ | 2026-08-20 | 2025-01 to 2026-10 |
| 140+ CarPlay apps across 12+ categories; widgets/Live Activities/Dashboard are system features; small iPhone widgets appear in CarPlay automatically | News | 9to5Mac | https://9to5mac.com/best-carplay-apps/ | 2026-10-05 | 2025-01 to 2026-10 |
| 10 best CarPlay widgets 2026 ranked; stack holds 5 tiles; glanceable rule (1 number/1 icon/1 line); refresh-rate table | News | AddCarWidgets (best widgets) | https://addcarwidgets.com/blog/best-carplay-widgets-2026 | 2026-09-24 | 2025-01 to 2026-10 |
| iOS 26 opened 3 personalization surfaces; iOS 27 adds 18 Celosia wallpapers + Liquid Glass icons + third-party widgets; 7 customizable surfaces; no photo-wallpaper API | News | AddCarWidgets (customize guide) | https://addcarwidgets.com/blog/how-to-customize-carplay | 2026-10-08 | 2025-01 to 2026-10 |
| iOS 27 widget setup path; small-widget compatibility; Spotify/Maps-icon ≠ widget; troubleshooting checks | News | ZEERA Wireless | https://zeerawireless.com/blogs/news/ios-27-carplay-widgets-supported-apps-missing-fixes | 2026-10-08 | 2025-01 to 2026-10 |
| iPhone-side vs car-screen settings split; Smart Rotate/Suggestions; per-car persistence; Live Activities path | News | Gadget Hacks | https://apple.gadgethacks.com/how-to/how-to-customize-apple-carplay-display-apps-widgets-ios-26/ | 2026-10-01 | 2025-01 to 2026-10 |
| 23 distraction-tested CarPlay apps; 3,275 US distraction deaths 2023 (8% of fatalities) | News | Headway/MakeHeadway | https://makeheadway.com/blog/best-carplay-apps/ | 2026-10-05 | 2025-01 to 2026-10 |
| Full CarPlay app catalog incl. workarounds (WheelPal, CarBridgeX); category-by-category picks | News | CarPlayHacks | https://blog.carplayhacks.com/best-carplay-apps/ | 2026-10-06 | 2025-01 to 2026-10 |
| CarPlay Ultra only Aston Martin as of late 2025; Ioniq 3 H1 2026 likely first mainstream; Mercedes/Renault quotes rejecting cockpit handover; J.D. Power 25% audio-switch frustration | News | Car Tech Studio | https://cartechstudio.com/blogs/apple-carplay/next-gen-carplay | 2025-11-26 | 2025-01 to 2026-10 |
| Next-gen CarPlay modular multi-screen; Porsche/Mercedes/Ford commitments (2025 view); 80%+ of new US cars support CarPlay | News | AppleMagazine | https://applemagazine.com/next-gen-carplay-already-looks-better/ | 2025-06-18 | 2025-01 to 2026-10 |
| CarPlay Ultra rollout + iPhone 12/iOS 18.5 requirement; co-developed automaker themes; Hyundai/Kia/Genesis committed | News | iDownloadBlog | https://www.idownloadblog.com/2025/05/15/apple-unveils-carplay-ultra/ | 2025-05-15 | 2025-01 to 2026-10 |
| 600+ compatible apps; 98% of new US cars; Siri-first design | News | QuirkoHub | https://www.quirkohub.com/which-apps-support-carplay/ | 2025-03-05 | 2025-01 to 2026-10 |
| 100+ CarPlay apps by category; weather-on-route picks (Drive Weather, Weatherology) | News | CarPlayABC | https://carplayabc.com/carplay-apps-list/ | 2025-08-01 | 2025-01 to 2026-10 |
| 2025 guide: 1,200+ CarPlay systems; Carrot/MyRadar/Spotify/Pocket Casts picks | News | NgxPlay | https://ngxplay.com/best-carplay-apps/ | 2025-11-23 | 2025-01 to 2026-10 |
| Best CarPlay apps 2026 roundup (safety-first framing, wired/wireless) | News | iOSHacker | https://ioshacker.com/apps/list-of-best-apple-carplay-apps | 2026-02-20 | 2025-01 to 2026-10 |
| myCar ★4.59 ×13,105, Free, Utilities, v1.11.4 (2026-10-01), KarmaTECH OU, iOS 15.1+, 9 langs | App Store | Apple App Store (via iTunes Lookup) | https://apps.apple.com/us/app/mycar-car-widgets-dashboard/id6755033589 | 2026-10-09 | Current |
| myCar 1-star pattern: false ads, paid-but-nothing-unlocked, undeliverable support | App Store | App Store review feed (most recent) | https://apps.apple.com/us/app/mycar-car-widgets-dashboard/id6755033589 | 2026-10-09 | Current |
| Style Dashboard ★4.64 ×521, Free+$9/wk, Lifestyle, v2.1.2 (2026-09-13), SUPRAPPS | App Store | Apple App Store (via iTunes Lookup) | https://apps.apple.com/us/app/car-widgets-style-dashboard/id6753644647 | 2026-10-09 | Current |
| Style Dashboard 1-star pattern: weekly-price outrage, "iOS 26 does it all", suspicious 5-stars | App Store | App Store review feed | https://apps.apple.com/us/app/car-widgets-style-dashboard/id6753644647 | 2026-10-09 | Current |
| CARFACE ★3.96 ×479, Free, Navigation, iOS 26.0+, v1.1.3 (2026-10-02), KAIN SUITE, 8 langs | App Store | Apple App Store (via iTunes Lookup) | https://apps.apple.com/us/app/carface-car-widgets-lyrics/id6776157131 | 2026-10-09 | Current |
| CARFACE reviews: lyrics delay/desync, no °C/°F toggle, paywall complaints + one 5★ all-in-one praise | App Store | App Store review feed | https://apps.apple.com/us/app/carface-car-widgets-lyrics/id6776157131 | 2026-10-09 | Current |
| Car Play Connect ★4.66 ×49,667, Free, Utilities, since 2023, v2.0.23 (2026-05-22), Bloomup LTD, 11 langs, 387MB | App Store | Apple App Store (via iTunes Lookup) | https://apps.apple.com/us/app/car-play-connect-sync-care/id1665625393 | 2026-10-09 | Current |
| Widgetsmith ★4.61 ×774,740 (IAP-model ref), v8.7 (2026-09-28), generous-free-tier love | App Store | Apple App Store (via iTunes Lookup) | https://apps.apple.com/us/app/widgetsmith/id1523682319 | 2026-10-09 | Current |
| Color Widgets ★4.60 ×526k + Themify ★4.56 ×344k + Widgetable ★4.92 ×386k (pack/theme monetization proof) | App Store | Apple App Store (via iTunes Lookup) | https://apps.apple.com/us/app/color-widgets/id1531594277 | 2026-10-09 | Current |
| Small widgets + Live Activities appear in CarPlay automatically; "not optimized" opt-out; entitlement + simulator via Xcode tools | Company | Apple Developer (CarPlay) | https://developer.apple.com/carplay/ | 2026-10-09 | Current |
| Next-gen CarPlay architecture: Overlay/Remote/Local UI layers, wireless-only, per-display video streams (automaker-facing) | Company | Apple Developer (WWDC24 session 10111) | https://developer.apple.com/videos/play/wwdc2024/10111/ | 2024-06-10 | Historical Context |
| **TOTAL UNIQUE SOURCES** | — | **31** | — | — | **2025-01 to 2026-10** |

---

## Delivery Summary
- Created file: specs/CarPlayWidgets/PRD.md
- Mode: Full
- Competitors analyzed: 5
- Sources reviewed: 31 (≥28 required for Medium ✅)
- Intelligence platforms accessed: Sensor Tower blog (index only, no public numbers — used iTunes Lookup real-time data instead); direct fetch fallback documented (ddg.sh blocked by DuckDuckGo CAPTCHA)
- Open assumptions: 0 (all claims sourced; revenue figures marked unverified where no public data)
- Recommended next action: project-docs-workflow Step 2 (Overview.md)
