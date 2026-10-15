# Moodtracker - Product Requirements Document

**Version**: 1.0
**Date**: 2026-10-15
**Author**: AI Research Agent
**Project slug**: `Moodtracker`
**Size class**: large
**Research mode**: fast (checkpointed deep research; critical points sourced, peripheral points consolidated)

---

## 1. Executive Summary

### Problem Statement

Young adults aged 18-30 who study or work can name how they feel, but almost none of their self-tracking data changes what they do next. Mood trackers have become logging tools: the user records a mood, the app produces a chart, and the chart sits there. Users describe the outcome in their own words as "a lot of data that I don't know what to do with." Two structural causes:

1. **Emotion is recorded without capacity.** Mood trackers ask *what* you feel and never ask *how much you can take*. A person can feel neutral and still be at 20% capacity, or feel excited while running on empty. Without an energy reading, no plan can be generated.
2. **Insight stops at correlation.** Existing apps surface "you felt worse on days you went out with family" — an artifact of confounding, not a finding. No app closes the loop from pattern to a concrete, same-day action.

Meanwhile the demand side is documented and growing: 40% of Gen Z report being stressed or anxious most of the time, 47% report burnout, and 58% report regular digital fatigue — the last of which is a hard ceiling on adding one more app to the phone.

### Solution

Moodtracker is a 15-second daily check-in that captures a **2-dimensional state — Energy (4 levels) × Emotion (4 levels)** — and converts the accumulated history into one concrete, present-tense recommendation per day.

- **Capture**: two taps, under 15 seconds, zero mandatory typing, works fully offline, no account required.
- **Understand**: an on-device insight engine detects recurring energy dips and emotion–context correlations, and must cite its own evidence for every claim it makes.
- **Choose**: a daily Energy-Based Plan proposes a load sized to today's recorded energy, and can be scaled down or skipped without penalty.
- **Verify**: the user marks whether the suggested action actually helped, which feeds the next recommendation.

Differentiation is not "more data" — it is closing the loop from state to action that no incumbent closes.

### Target Market

- **Primary Users**: 18-30, university students and young professionals, English-speaking first, global from day one (US, UK, DE, FR, ES, BR, IN, ID, VN, JP, KR, AU, CA).
- **Market Size**: global mental health apps USD 7.48B in 2024 growing at 14.6% CAGR to USD 17.52B by 2030; global wellness apps USD 14.81B in 2026 growing at 14.79% CAGR to USD 51.12B by 2035, with iOS at 53% of spend.
- **Market Trend**: Growing, but decelerating at the edges — "digital fatigue churn" is named as a formal −1.3% CAGR restraint, and only ~4.7% of Health & Fitness downloads come from mental-health and motivation apps despite 67% of top-500 mental-health apps growing >50% YoY. The category is large; the category is crowded; the winner is retention, not downloads.

### Success Criteria

| Metric | Definition | 6-month target |
|---|---|---|
| Check-in completion rate | Started check-ins ÷ launched | ≥ 92% |
| Median check-in duration | Tap-open to saved | ≤ 15 seconds |
| D7 retention | Users active on day 7 | ≥ 25% |
| D30 retention | Users active on day 30 | ≥ 12% |
| Insight engagement | Users viewing ≥ 1 insight by day 14 | ≥ 45% |
| Trial→paid conversion | Trials converting to paid Plus | ≥ 5% |
| AI Coach opt-in | Paid users who enable AI Coach | ≥ 55% |

---

## 2. User Research

### Target Users

**Primary Persona**: Maya Okonkwo-Reyes, 22
- **Demographics**: 22, final-year university student plus part-time barista work, Manchester UK / Lagos Nigeria, iPhone 15, Apple Watch optional, budget-constrained, comfortable with subscription apps she resents paying for.
- **Goals**: Know whether her week is degrading before it becomes a panic; get one thing to do differently; stop guilt-tripping herself for missed days.
- **Pain Points**: Knows she is anxious but cannot name why; her existing journal app takes too long to open so she stops; streaks make her quit entirely after one missed day; she does not trust apps with this data.
- **Tech Savviness**: Intermediate — uses three AI apps, reads privacy policies, will leave a review about a dark pattern.
- **Motivation**: Self-understanding, plus relief. Not gamification for its own sake.

**Secondary Persona**: Dmitri Alvarez, 27
- **Demographics**: 27, backend engineer at a mid-size startup, Austin TX, married with a young child, high screen time, high professional pressure.
- **Goals**: Separate work stress from home stress; protect capacity on days with heavy meetings; get to sleep earlier without a 20-minute meditation session.
- **Pain Points**: Existing trackers produce charts he cannot act on; he distrusts cloud AI with emotional data because of employer-managed devices; meditation apps cost more per month than he thinks is reasonable.
- **Tech Savviness**: Expert — will read an on-device model architecture note and find it reassuring.
- **Motivation**: Capacity planning, not self-expression.

**Edge Persona**: Priya Nair, 19
- **Demographics**: 19, first-year student, small shared Android-era household but iPhone 12, Mumbai, heavy social-media user, lowest willingness to pay in the set.
- **Goals**: A private place to be honest; something that does not feel childish; something that does not cost money.
- **Pain Points**: Rejects anything that looks like a wellness toy; refuses to create an account; will uninstall rather than accept ads.

### User Journey (Current State)

```mermaid
graph LR
    A[Day goes badly] --> B[Open journal app]
    B --> C[Facing a blank page, scrolling menus]
    C --> D[Abandon after 3-4 days]
    D --> E[Try a different app]
    E --> F[Hit a paywall on day 2]
    F --> G[Delete]
    G --> H[Feeling tracked by nothing]
```

### User Journey (With Our App)

```mermaid
graph LR
    A[Opens app] --> B[Tap energy, tap emotion]
    B --> C[Saved in under 15 seconds]
    C --> D[Evening: on-device insight cites 3 of her own days]
    D --> E[One action sized to today's energy]
    E --> F[She adapts it down on a low day]
    F --> G[Streak holds, insight improves]
```

---

## 3. Competitive Analysis

### Market Overview

The mood-tracking category splits into three groups that each solve a third of the problem. **Logging-first apps** (Daylio) capture cheaply but stop at charts. **Content-first apps** (Stoic, Finch, Balance) deliver a daily ritual but bury the state capture. **Research-first apps** (How We Feel) deliver excellent emotional vocabulary at the cost of check-in depth and monetisation. No incumbent closes state → action, and none record energy at all. Our white space is the 2-dimensional read plus the daily decision.

Note on sizing: market-research houses disagree by 2-3x because they define scope differently (Grand View's "mental health apps" ≈ USD 7.5B excludes clinical therapy; Mordor's "Gen Z mental health market" ≈ USD 33.44B includes therapy and employer channels). Moodtracker's addressable frame is the consumer wellness-app spend (Precedence, USD 14.81B in 2026, iOS 53%), not the clinical market.

### Competitor Matrix

| App | Link | Downloads | Rating | Price | Revenue | Strengths | Weaknesses | Our Advantage |
|-----|------|-----------|--------|-------|---------|-----------|------------|---------------|
| Daylio: Journal - Mood Tracker | https://apps.apple.com/us/app/daylio-journal-mood-tracker/id1194023242 | 30K/mo (Sensor Tower est., 2026-09) | 4.8 / 62K US ratings | Free + IAP; Premium $4.99/mo or $35.99/yr, 7-day trial; 5 tiers $4.99–$59.99 | ~$100K/mo (Sensor Tower est., 2026-09) | Fastest check-in in category; local-only storage; 47 languages; fully customisable moods and activities | Records data without telling you what to do; correlation shown without causal weight; no energy dimension; no Apple Health read; reviewers state renewal hesitation explicitly | We record energy × emotion, and every insight must cite its evidence; planning scales to today's capacity; a missed day never breaks the record |
| stoic. journal & mental health | https://apps.apple.com/us/app/stoic-journal-mental-health/id1312926037 | Not publicly estimated; claims 4M+ registered users | 4.8 / 36K US ratings, Editors' Choice | Free + IAP (tier prices not exposed on web listing) | Not publicly estimated | Best-in-class guided journal library; on-device Apple Foundation Models; Apple Health + Siri + Watch; therapy-prep export | Feature overload at first run — reviewers report "overwhelming"; requires writing, which is the exact barrier for low-energy users; 328.7 MB | We require zero typing; energy reading is one tap, not a paragraph; on-device insight is automatic, not prompt-triggered |
| Finch: Self-Care Pet | https://apps.apple.com/us/app/finch-self-care-pet/id1528595748 | 300K/mo (Sensor Tower est., 2026-09) | 4.9 / 764K US ratings, Editors' Choice, #16 Health & Fitness | Free + Finch Plus $9.99/mo or $69.99/yr | ~$1M/mo (Sensor Tower est., 2026-09) | Category leader by ratings; gamification drives genuine adherence; Public Benefit Corporation structure; inclusive customisation | Gamification degrades into checkbox behaviour — reviewers report doing tasks for the reward, not the task; 547.4 MB; anxiety and depression framed as pet care, which some users find infantilising | We do not gamify the emotional state itself; insight quality is the reward, not currency; energy-aware planning replaces collectible mechanics |
| How We Feel | https://apps.apple.com/us/app/how-we-feel/id1562706384 | Not publicly estimated | 4.9 / 30K US ratings, Editors' Choice, #133 Health & Fitness | Free, no in-app purchases | $0 — nonprofit-funded | Best emotional vocabulary in category (Yale Center for Emotional Intelligence); HealthKit correlation; local-only by default; reviewers repeatedly praise the absence of a paywall | Deep check-in takes minutes, not seconds; no monetisation path at all; iPhone only; records mood without capacity | 15-second check-in that still uses a validated 4-point valence scale; monetises optional AI without ever paywalling the check-in |
| Balance: Meditation & Sleep | https://apps.apple.com/us/app/balance-meditation-sleep/id1361356590 | 8K/mo (Sensor Tower est., 2026-09) | 4.9 / 121K US ratings | Free + IAP (tier prices not exposed on web listing) | ~$200K/mo (Sensor Tower est., 2026-09) | Genuinely personalised daily meditation; proprietary audio library; Mindful Minutes integration | Solves calm, not state — a calm user and a depleted user get the same session; content library size is a server cost we do not have | We are state-first: the day is measured before anything is recommended; insights run on-device with no content library cost |

### Key Insights from Competitor Reviews

- **Common Complaints**
  1. **Subscription fatigue.** How We Feel reviewers explicitly praise it for being free *because* they deleted competitor apps that "shove in-app purchases down your throat." Three of five incumbents are subscription-first.
  2. **Data without action.** A Daylio reviewer (2023) writes that the app correlates innocent activities with bad moods and produces "a lot of data that I don't know what to do with," and asks "why pay for another subscription?" This is the exact gap Moodtracker occupies.
  3. **Feature overload at first run.** A Stoic reviewer reports being "greeted with a lot of choices and it can be overwhelming," and asks for a quicker path to a journal entry.
  4. **Gamification collapse.** A Finch reviewer reports that after two years, users "just check the to-do list to finish the task for getting the money, even they don't do it" — the mechanic survives, the meaning does not.
  5. **Missing capacity dimension.** The same Daylio reviewer asks for Apple Health integration (HRV, sleep) because the app has no good/bad frame for correlating energy.

- **Most Loved Features**
  1. Speed of capture — Daylio reviewers report completing an entry "in less than half a minute."
  2. Forgiving back-fill — Stoic reviewers single out the ability to journal on missed days as the feature that stopped them quitting.
  3. Local-only privacy — How We Feel and Daylio both lead their listings with data staying on the device.
  4. Pattern surfacing that names the evidence — cited as "eye opening" when it works.

- **Missing Features**
  1. A single recommended action per day, sized to capacity.
  2. Energy/physiological readiness as a first-class reading.
  3. Evidence-bearing insight (show me which 3 days).
  4. Non-punitive absence handling with no streak loss.
  5. Cheap AI that does not require surrendering raw emotional history to a server.

### Our Differentiation

1. **Two-dimensional state capture.** Energy × Emotion produces a 16-cell daily signature no incumbent records; it is the input capacity-aware planning requires.
2. **Evidence-bearing insight.** Every insight states the number of days behind it and is suppressed below a minimum sample — the failure mode competitors demonstrate in their own reviews.
3. **Local-first AI with a paid cloud ceiling.** Core insight runs entirely on-device; only the conversational coach requires data to leave, and only with explicit per-feature consent.
4. **Non-punitive absence.** Back-fill is a first-class, celebrated flow. Missing a day costs nothing — directly answering the streak-anxiety failure mode.
5. **Paywall never touches the check-in.** The daily loop is permanently free; Plus sells planning, history depth and AI, so monetisation cannot corrupt the habit.

> Differentiation states value/capability gaps only — no visual treatment prescriptions. Visual differentiation belongs to Design Direction §§1–3.

---

## 4. Product Vision & Goals

### Vision Statement

To become the default 15-second daily habit for people aged 18-30 who want to know what their days are doing to them — and to do one thing differently as a result.

### Goals & KPIs

| Goal | KPI | Target (3 months) | Target (6 months) | Measurement |
|------|-----|-------------------|-------------------|-------------|
| User Acquisition | Downloads | 40,000 | 150,000 | App Store Connect |
| Engagement | Check-ins per active user per week | ≥ 4.0 | ≥ 5.0 | In-app analytics |
| Engagement | Median check-in duration | ≤ 18 s | ≤ 15 s | In-app analytics |
| Retention | D1 Retention | ≥ 45% | ≥ 50% | Analytics cohorts |
| Retention | D7 Retention | ≥ 20% | ≥ 25% | Analytics cohorts |
| Retention | D30 Retention | ≥ 8% | ≥ 12% | Analytics cohorts |
| Revenue | Trial→paid conversion | ≥ 4% | ≥ 5% | App Store Connect |
| Revenue | MRR | $6,000 | $30,000 | App Store Connect |
| Revenue | Blended ARPU (annualised) | $18 | $24 | Subscription analytics |
| Satisfaction | App Store rating | ≥ 4.6 | ≥ 4.7 | App Store Connect |
| Quality | Crash-free sessions | ≥ 99.5% | ≥ 99.7% | Crash reporting |
| Quality | Cold launch to interactive | ≤ 1.8 s | ≤ 1.5 s | In-app performance marks |

---

## 5. Features & Scope

### MVP Scope (Phase 1) — [Estimated: 14 weeks, 2 engineers]

**Core Features** (Must Have — P0)

| # | Feature | User Story | ACs | Priority |
|---|---------|------------|-----|----------|
| 1 | Energy × Emotion check-in | As a user, I want to record my energy and emotion in two taps so that capturing my state never becomes a chore | AC-001, AC-002, AC-003 | P0 |
| 2 | Optional context tags | As a user, I want to add up to three one-tap tags so that patterns have something to attach to | AC-004, AC-005 | P0 |
| 3 | Optional free-text note | As a user, I want to add a note when I have something to say so that the tap path stays fast when I have nothing to say | AC-006 | P0 |
| 4 | Back-fill a missed day | As a user, I want to fill in a day I missed without penalty so that one gap never ends my habit | AC-007, AC-008 | P0 |
| 5 | On-device insight engine | As a user, I want the app to tell me what my data actually shows so that I stop collecting and start learning | AC-009, AC-010, AC-011 | P0 |
| 6 | Evidence citation | As a user, I want every insight to show the days behind it so that I can trust or dismiss it honestly | AC-012 | P0 |
| 7 | Daily summary card | As a user, I want to see today's state at a glance so that the app opens to something useful | AC-013 | P0 |
| 8 | Calendar history | As a user, I want to browse my history by month so that I can look back on any period | AC-014, AC-015 | P0 |
| 9 | Reminders | As a user, I want a reminder at my chosen time so that the habit does not depend on remembering | AC-016 | P0 |
| 10 | Face ID lock | As a user, I want the app locked behind Face ID so that my emotional data is not readable by anyone with my phone | AC-017 | P0 |
| 11 | Plus subscription | As a paying user, I want Plus to add planning and history depth so that the free tier stays genuinely useful | AC-018, AC-019 | P0 |
| 12 | AI Coach (cloud, consented) | As a paying user, I want to ask questions about my own data so that I get an answer I can act on today | AC-020, AC-021, AC-022 | P0 |
| 13 | Data export | As a user, I want to export everything as JSON so that my data is mine | AC-023 | P0 |
| 14 | Erase everything | As a user, I want to erase all data permanently so that I can leave without leaving a trace | AC-024 | P0 |
| 15 | Crisis support path | As a user in distress, I want to reach help immediately so that the app is safe in the moment it matters | AC-025 | P0 |

**Supporting Features** (Should Have — P1)

| # | Feature | User Story | ACs | Priority |
|---|---------|------------|-----|----------|
| 16 | Multiple check-ins per day | As a user, I want to record a second reading when my day shifts so that my energy curve is real | AC-026 | P1 |
| 17 | 7-day and 30-day reports | As a user, I want period reports so that I can see direction without doing analysis myself | AC-027, AC-028 | P1 |
| 18 | Personal baseline comparison | As a user, I want my reports compared to my own baseline rather than a population average so that the comparison is meaningful to me | AC-029 | P1 |
| 19 | Energy-based plan | As a user, I want one suggested action sized to today's energy so that the app tells me what to do | AC-030, AC-031 | P1 |
| 20 | Plan adapt and skip | As a user, I want to scale down or skip a suggested action without penalty so that a bad day does not become a broken record | AC-032 | P1 |
| 21 | Plan verification | As a user, I want to mark whether the suggestion helped so that the next suggestion gets better | AC-033 | P1 |
| 22 | Privacy disclosure screen | As a user, I want a plain-language explanation of where my data goes so that I can make an informed choice about AI | AC-034 | P1 |
| 23 | History filters | As a user, I want to filter history by tag so that I can isolate a pattern I suspect | AC-035 | P1 |
| 24 | AI usage metering | As a paying user, I want to see AI usage before I hit a limit so that I am never surprised by a hard stop | AC-036 | P1 |
| 25 | Trial and restore | As a user, I want a 17-day trial and purchase restore so that I can evaluate and reinstall safely | AC-037, AC-038 | P1 |
| 26 | Notification preference control | As a user, I want to change or pause reminders so that the app fits my schedule | AC-039 | P1 |
| 27 | Analytics consent decline | As a user, I want to decline analytics and still use everything so that declining costs me nothing | AC-040 | P1 |

### Product Truth

This table is the binding Product Truth.

| Feature Group | UCs | Goal Flows (GF-XXX) | ACs trace to |
|---------------|-----|---------------------|--------------|
| G1 — Onboarding & Consent | `UC-001`, `UC-002`, `UC-003`, `UC-004`, `UC-005` | GF-001: Entry → understand → choose → verify → confirm → success, UC-001–UC-005 | FR-XXX, filled at Step 6 |
| G2 — Daily Check-in | `UC-006`, `UC-007`, `UC-008`, `UC-009`, `UC-010`, `UC-011`, `UC-012` | GF-002: Entry → understand → choose → verify → confirm → success, UC-006–UC-012 | FR-XXX, filled at Step 6 |
| G3 — On-Device Insight Engine | `UC-013`, `UC-014`, `UC-015`, `UC-016`, `UC-017` | GF-003: Entry → understand → choose → verify → confirm → success, UC-013–UC-017 | FR-XXX, filled at Step 6 |
| G4 — Reports | `UC-018`, `UC-019`, `UC-020`, `UC-021` | GF-004: Entry → understand → choose → verify → confirm → success, UC-018–UC-021 | FR-XXX, filled at Step 6 |
| G5 — AI Coach (Cloud) | `UC-022`, `UC-023`, `UC-024`, `UC-025`, `UC-026` | GF-005: Entry → understand → choose → verify → confirm → success, UC-022–UC-026 | FR-XXX, filled at Step 6 |
| G6 — Energy-Based Planning | `UC-027`, `UC-028`, `UC-029`, `UC-030` | GF-006: Entry → understand → choose → verify → confirm → success, UC-027–UC-030 | FR-XXX, filled at Step 6 |
| G7 — History & Calendar | `UC-031`, `UC-032`, `UC-033`, `UC-034` | GF-007: Entry → understand → choose → verify → confirm → success, UC-031–UC-034 | FR-XXX, filled at Step 6 |
| G8 — Subscription | `UC-035`, `UC-036`, `UC-037`, `UC-038`, `UC-039` | GF-008: Entry → understand → choose → verify → confirm → success, UC-035–UC-039 | FR-XXX, filled at Step 6 |
| G9 — Privacy & Data Control | `UC-040`, `UC-041`, `UC-042`, `UC-043`, `UC-044` | GF-009: Entry → understand → choose → verify → confirm → success, UC-040–UC-044 | FR-XXX, filled at Step 6 |

> **Every `UC-XXX` is listed explicitly — never a range.** The GF column references UCs as narrative groupings only; the machine gate reads the explicit `UC-XXX` list.

**Feature Group Definitions**

| Group | Owns | Explicitly does NOT own |
|-------|------|---------------------------|
| G1 | First-run value framing, local profile creation, reminder window selection, notification permission, analytics consent | Any check-in input |
| G2 | Energy input, emotion input, the 2-tap save, context tags, note, back-fill, intra-day re-check | Insight generation, planning |
| G3 | Minimum-sample gating, pattern detection, evidence assembly, plain-language rendering, suppression rules | Any network call; any writing input |
| G4 | Daily card, 7-day report, 30-day report, personal-baseline comparison | AI Coach conversation |
| G5 | Cloud inference, consent gate, on-device constraint enforcement, degraded offline state, conversation deletion | The daily check-in; the insight engine |
| G6 | Today's suggestion, load sizing, completion, adapt, skip-without-penalty, verification capture | Insight detection itself |
| G7 | Month calendar, day detail, tag filter, JSON export | Report computation |
| G8 | Free/Plus boundary, trial start, metering display, restore, cancellation | Any consent decision |
| G9 | Biometric lock, export, erase, reminder cadence, privacy disclosure | Consent at onboarding (owned by G1) |

### User Cases

| UC | Title | Feature Group |
|----|-------|---------------|
| UC-001 | See the value before any data entry | G1 |
| UC-002 | Create a local profile without an account | G1 |
| UC-003 | Choose a reminder window | G1 |
| UC-004 | Grant notification permission after seeing the reason | G1 |
| UC-005 | Decline analytics without losing any feature | G1 |
| UC-006 | Record energy in under five seconds | G2 |
| UC-007 | Record emotion in under five seconds | G2 |
| UC-008 | Complete a full check-in in under fifteen seconds | G2 |
| UC-009 | Add up to three context tags | G2 |
| UC-010 | Add an optional note | G2 |
| UC-011 | Back-fill a missed day | G2 |
| UC-012 | Record a second reading when the day shifts | G2 |
| UC-013 | See nothing before enough data exists | G3 |
| UC-014 | Detect a recurring energy dip by weekday or time | G3 |
| UC-015 | Detect an emotion–tag correlation | G3 |
| UC-016 | See which days an insight is based on | G3 |
| UC-017 | See no insight when a pattern is trivial | G3 |
| UC-018 | See today's summary on open | G4 |
| UC-019 | Read a 7-day report | G4 |
| UC-020 | Read a 30-day report | G4 |
| UC-021 | Compare a period against my own baseline | G4 |
| UC-022 | Ask AI Coach about my own data | G5 |
| UC-023 | Know AI Coach cannot reach outside my data | G5 |
| UC-024 | Consent before any data leaves the device | G5 |
| UC-025 | See a clear state when AI is unreachable | G5 |
| UC-026 | Delete my AI conversation history | G5 |
| UC-027 | See one action sized to today's energy | G6 |
| UC-028 | Choose a plan intensity that fits today | G6 |
| UC-029 | Mark a plan item complete | G6 |
| UC-030 | Skip or scale down with no penalty | G6 |
| UC-031 | Browse history by month | G7 |
| UC-032 | Open any past day | G7 |
| UC-033 | Filter history by tag | G7 |
| UC-034 | Export everything | G7 |
| UC-035 | Understand the free and Plus split before paying | G8 |
| UC-036 | Start a 17-day trial | G8 |
| UC-037 | See AI usage before hitting a cap | G8 |
| UC-038 | Restore a purchase on a new device | G8 |
| UC-039 | Cancel without leaving the app | G8 |
| UC-040 | Lock the app with Face ID | G9 |
| UC-041 | Export my data as JSON | G9 |
| UC-042 | Erase everything permanently | G9 |
| UC-043 | Change or pause reminders | G9 |
| UC-044 | Read a plain-language data-flow disclosure | G9 |

### Acceptance Criteria Register

EARS notation. Each AC carries forward verbatim to Functional Requirements at Stage 6.

| AC | UC | EARS Criterion |
|----|----|----------------|
| AC-001 | UC-006 | WHEN the user opens an energy control, the app SHALL present exactly four energy levels with a label and an icon for each |
| AC-002 | UC-006 | WHEN the user selects an energy level, the app SHALL persist that value in under 500 ms without network access |
| AC-003 | UC-006 | WHEN a check-in has no energy value selected, the app SHALL NOT present it as complete |
| AC-004 | UC-009 | WHEN the user opens tags, the app SHALL allow selection of at most three tags per check-in |
| AC-005 | UC-009 | WHEN a fourth tag is selected, the app SHALL prevent selection and SHALL explain the limit in the tag sheet |
| AC-006 | UC-010 | WHEN the user opens the note field, the app SHALL permit entry up to 500 characters and SHALL NOT require it for a check-in to complete |
| AC-007 | UC-011 | WHEN the user opens a past date in history, the app SHALL allow a complete check-in for that date |
| AC-008 | UC-011 | WHEN a past check-in is saved, the app SHALL NOT decrement, reset or penalise any streak or record indicator |
| AC-009 | UC-013 | WHEN fewer than 7 completed check-ins exist, the app SHALL NOT display any insight |
| AC-010 | UC-013 | WHEN 7 or more completed check-ins exist, the app SHALL display at most the top 3 insights ordered by evidence strength |
| AC-011 | UC-017 | IF a candidate pattern has an absolute effect size below 0.20, THEN the app SHALL suppress it and SHALL NOT display it as an insight |
| AC-012 | UC-016 | WHEN the user opens an insight, the app SHALL list every specific day and reading that supports it |
| AC-013 | UC-018 | WHEN the user opens the app on a day with a completed check-in, the app SHALL show today's energy, emotion and tags without any additional tap |
| AC-014 | UC-031 | WHEN the user opens the calendar, the app SHALL display every day of the selected month with a state density indicator |
| AC-015 | UC-031 | WHEN the user selects a month, the app SHALL load it in under 400 ms |
| AC-016 | UC-009 | WHEN notification permission is granted, the app SHALL deliver a reminder at the user-selected window with a deep link to today's check-in |
| AC-017 | UC-040 | WHEN Face ID lock is enabled, the app SHALL require biometric authentication before rendering any check-in data |
| AC-018 | UC-035 | WHEN the user first encounters a Plus-gated capability, the app SHALL state the free capability, the Plus capability and the price before presenting any purchase control |
| AC-019 | UC-035 | WHEN a user has not subscribed, the app SHALL NOT block the daily check-in, history browsing or the on-device insight engine |
| AC-020 | UC-022 | WHEN the user asks a question in AI Coach, the app SHALL answer using only that user's own check-in history |
| AC-021 | UC-023 | WHEN AI Coach generates a response, the app SHALL NOT issue any request to a source outside the user's own exported history |
| AC-022 | UC-024 | IF cloud AI consent has not been granted, THEN the app SHALL block all network transmission of check-in data and SHALL offer on-device insight only |
| AC-023 | UC-034 | WHEN the user requests export, the app SHALL produce a JSON file containing every stored check-in, insight and preference |
| AC-024 | UC-042 | WHEN the user confirms erase, the app SHALL permanently delete all check-ins, insights, AI history and settings and SHALL require a second explicit confirmation |
| AC-025 | UC-005 | WHEN the user opens the crisis path, the app SHALL present region-appropriate emergency and crisis-line contact in under two taps from any screen |

### Post-MVP (Phase 2) — [Estimated: 8 weeks]

| # | Feature | Description | Priority | Rationale |
|---|---------|-------------|----------|-----------|
| 1 | Home Screen Widget | Today's energy and emotion plus a one-tap check-in shortcut | P2 | Raises DAU without a notification; depends on core check-in being proven |
| 2 | Apple Watch complication | Direct check-in from the wrist | P2 | Same dependency; lower volume than phone |
| 3 | Apple Health integration | Read sleep and HRV to enrich the energy reading | P2 | Direct answer to a documented reviewer request; permission friction must be proven manageable |
| 4 | Siri and Shortcuts | "Check in as low energy, flat" | P2 | Low engineering cost once check-in is stable |
| 5 | More languages | Beyond the launch set of 12 | P2 | Expansion lever once retention holds in the launch set |
| 6 | Personal baseline modelling | Replace rolling average with a seasonal baseline | P2 | Requires at least 3 months of per-user data before it is honest |
| 7 | Shared check-in with a trusted person | Opt-in, one-way visibility of a coarse daily reading | P2 | Social support is the strongest predictor in the research; privacy risk must be resolved first |

### Future Considerations (Phase 3+)

- Clinical-adjacent export in FHIR format for users in therapist-led care
- Federated model training so aggregate accuracy improves without any user data leaving the device
- Employer-sponsored wellness tiers, deliberately excluded from MVP
- Wearable-derived physiological readiness as a third check-in dimension

---

## 6. User Flows

### Primary Flow: Daily Check-in (GF-001 / GF-002)

```mermaid
graph TD
    A[Open app] --> B{Today already checked in?}
    B -->|Yes| C[Show today's state card]
    B -->|No| D[Energy control, 4 levels]
    D --> E[Emotion control, 4 levels]
    E --> F{Both selected?}
    F -->|No| D
    F -->|Yes| G{Save automatically or explicitly?}
    G --> H[Saved, under 15s]
    H --> I[Optional tags, up to 3]
    I --> J{User opened tags?}
    J -->|No| K[Today's card]
    J -->|Yes| L[Optional note]
    L --> K
    C --> K
    K --> M{Offline?}
    M -->|Yes| N[Show saved locally, sync deferred]
    M -->|No| O[Show saved]
    N --> P[Done]
    O --> P
```

### Secondary Flows

- **GF-003 First Insight**: Day 1 onward → app withholds insight → day 7 crosses threshold → first insight with three supporting days cited → user marks it useful or dismisses it.
- **GF-004 Period Report**: Open → Reports → choose 7-day or 30-day → see energy and emotion distribution → compare against personal baseline → open any day behind the report.
- **GF-005 AI Coach**: Plus → AI Coach → read data-flow disclosure → grant cloud consent → ask a question → receive an answer grounded in own history → delete conversation.
- **GF-006 Energy-Based Plan**: Check in → app sizes a plan to today's energy → user accepts, adapts or skips → user verifies whether it helped → next plan adjusts.
- **GF-007 Back-fill**: Open calendar → select a missed day → complete a check-in → record indicator unchanged → history recalculates.
- **GF-008 Subscribe**: Encounter a Plus capability → see free/Plus/price statement → start 17-day trial → use Plus → manage or restore purchase in-app.
- **GF-009 Privacy & Data**: Settings → Privacy disclosure → export JSON or erase everything → second confirmation required.

---

## 7. Technical Specifications

### 7.1 Platform

- **Target**: iOS
- **Minimum Version**: iOS 26.0 — required for the Apple Foundation Models framework that the on-device insight engine depends on. This is a deliberate trade: it caps the installable base to iPhone 11 (2019) and later in order to ship on-device AI rather than a network round-trip.
- **Devices**: iPhone (primary). iPad is not a supported form factor at launch. Apple Watch, widgets and iPad are Post-MVP.
- **Orientation**: Portrait (primary). Landscape supported for report reading.
- **Languages at launch**: 12 — en, es, de, fr, pt-BR, ja, ko, id, vi, hi, zh-Hans, it
- **Regions at launch**: US, GB, CA, AU, DE, FR, ES, IT, BR, MX, JP, KR, IN, ID, VN, SG

### 7.2 Architecture

- **UI Framework**: SwiftUI
- **Architecture Pattern**: MVVM with a feature-module split (`Core`, `CheckIn`, `Insights`, `Reports`, `Planning`, `History`, `AI`, `Subscription`, `Privacy`)
- **Persistence**: SwiftData for check-ins, insights and settings; all read and write paths are local. No CloudKit sync in the free tier.
- **Dependency Injection**: Protocol-based container assembled at app launch; concrete dependencies registered in one composition root so the insight engine can be run against an in-memory store in tests.
- **Navigation**: **Single root screen ("Today") with stack-based navigation; no persistent tab bar.** Every other destination is pushed or presented as a sheet. Rationale: the app has exactly one daily verb — check in — and a persistent tab bar would dilute it while permanently occupying the thumb zone that the check-in controls need. A second consideration: Home Screen widgets and, later, Apple Watch complications are the correct home for persistent navigation affordances, not a tab bar that only makes sense inside the app. This is a deliberate departure from the tab-bar default, not an undecided option.

### 7.2.1 Architecture Direction

Key architectural decisions live in `Overview.md` §2 Architecture Direction. This PRD retains platform, backend and performance requirements (§7.1, §7.3–§7.6). Where the two disagree, §7 wins.

### 7.3 Backend & Services

- **Backend**: Minimal. A single stateless API for subscription receipt validation and AI Coach proxying. The check-in product itself has no backend dependency.
- **Authentication**: None for the product. Subscription state is identified by the Apple App Store receipt; no user account exists.
- **Database**: Server side, only encrypted short-lived AI Coach transcripts with a 30-day TTL, keyed by anonymous installation ID. Check-in data is never stored server-side.
- **Storage**: Local SwiftData store; optional user-initiated encrypted iCloud backup of the local store only (Post-MVP).
- **Analytics**: TelemetryDeck, opt-in only, aggregate counts only, never event payloads containing emotional values.
- **Crash Reporting**: Sentry, crash breadcrumbs redacted of note and tag content.
- **Push Notifications**: Local notifications only. APNs is not used; there is no server to schedule pushes.

### 7.4 AI & ML Architecture

**Model Selection**

- **Primary Model**: Apple Foundation Models framework on-device model (~3B parameters, iOS 26), invoked through the system `FoundationModels` API. Chosen because it gives free, offline, private inference, which is exactly the posture that competitors cannot match — Stoic already ships on-device Foundation Models for prompt generation, so this is a validated production path in this exact category, not an untested bet.
- **Fallback Model**: None required for insight. If the on-device model is unavailable, Moodtracker falls back to deterministic statistical analysis (see below) and labels the output as such. The product never blocks on AI availability.
- **Model Routing**: Deterministic statistical analysis is the primary engine; the on-device language model is used only to phrase an already-computed finding in plain language. The model is never permitted to compute the finding. This ordering is what makes the evidence guarantees in AC-010, AC-011 and AC-012 enforceable.

**Integration Strategy**

- **API Gateway**: None on device. AI Coach routes through a first-party proxy that strips the request to a derived summary and rejects any payload containing raw note text unless the user has separately enabled note sharing.
- **Context Management**:
  - Max context window: 8,000 tokens
  - Context compression: check-ins are serialised as a compact daily table; when history exceeds 200 days the oldest rows are aggregated into monthly buckets before transmission
- **Prompt Engineering**:
  - System prompts: bundled as versioned local resources, shipped with the app, never fetched at runtime
  - User prompt templates: constrained templates that accept only derived aggregates
  - Few-shot examples: three, covering a positive finding, a negative finding and an insufficient-data case, so the model defers when data is thin

**Performance & Cost**

- **Latency Requirements**:
  - On-device insight recompute: < 400 ms, run on app foreground and on background refresh
  - On-device phrasing: < 1.5 s
  - AI Coach response: first token < 2.5 s, streaming enabled
- **Cost Estimates**:
  - On-device inference: $0 (device compute)
  - AI Coach: target ≤ $0.004 per exchange at current model pricing; budget ≤ $1,200/month at 300,000 monthly exchanges
  - Cost optimisation: derived-summary payloads instead of raw history, aggressive context compression, hard monthly spend cap with graceful degradation to on-device-only

**Privacy & Security**

- **Data Handling**: Hybrid with a hard default. Check-ins, insights and settings are on-device only. Transmission occurs only when the user has granted cloud AI consent, and only for the AI Coach feature.
- **User Data sent to AI**: derived aggregates and the user's own question. Raw note text is excluded unless separately enabled. The user's own historical readings are included only as anonymised daily aggregates.
- **Compliance**: GDPR (data minimisation by architecture, not by policy), CCPA/CPRA, COPPA (no account, no personal data collected from minors; age gate is content-neutral), and EU AI Act posture maintained by staying a wellness product that makes no diagnosis and no treatment claim — the correct lane given that high-risk obligations became enforceable in August 2026 with penalties up to €35M.

### 7.5 Third-Party Integrations

| Service | Purpose | Cost |
|---------|---------|------|
| Apple Foundation Models | On-device insight phrasing | Free |
| Cloud LLM provider (server-side proxy) | AI Coach responses | ~$0.004 per exchange |
| TelemetryDeck | Opt-in aggregate analytics | ~$0/mo at MVP volume |
| Sentry | Crash reporting | Free tier |
| StoreKit 2 | Subscription purchase, trial, restore | 15–30% Apple commission |

### 7.6 Performance Requirements

- **Cold launch to interactive**: ≤ 1.5 s on iPhone 11 (the oldest supported device); ≤ 1.0 s on iPhone 15 and later
- **Check-in interaction latency**: input to visual confirmation ≤ 150 ms; energy persist ≤ 500 ms
- **Insight recompute**: < 400 ms
- **API response (AI Coach)**: first token < 2.5 s, full response < 8 s
- **Offline support**: Full. Every screen except AI Coach is fully functional offline. No feature degrades offline except AI Coach, which shows an explicit unavailable state rather than a spinner.
- **Data sync**: None by default. There is no server-side copy of check-in data, so there is nothing to sync. AI Coach requests are stateless.

### 7.7 Mobile-Specific Coverage

- **Platform matrix**: iOS 26.0+; iPhone 11, 12, 13, 14, 15, 16, 17 families; portrait primary, landscape supported; 12 launch languages; 16 launch storefronts. iPad, Watch and Mac Catalyst excluded at launch.
- **Performance targets**: cold launch ≤ 1.5 s (oldest device); check-in persist ≤ 500 ms; insight recompute < 400 ms; AI first token < 2.5 s; crash-free sessions ≥ 99.5%.
- **Offline/sync strategy**: Full offline operation for all core capability. Strategy is *no sync* by design — the local store is the system of record and there is no server-side copy to reconcile. AI Coach is the single networked feature and degrades to an explicit unavailable state.
- **Push notifications approach**: Local notifications only, scheduled by the client. No APNs integration, no remote push server, no promotional push. Reminder cadence is user-controlled with pause (GF-009). Abuse guard: if the user ignores 3 consecutive reminders, the app proactively offers to pause rather than escalating reminder pressure — no streak-guilt mechanics.
- **Accessibility**: Full VoiceOver support with each of the 4 energy and 4 emotion levels exposed as a labelled, individually focusable element carrying its full meaning, not just its icon. Dynamic Type up to the accessibility sizes with layouts that reflow rather than truncate. Differentiate every energy and emotion level by shape and label in addition to colour, to satisfy the 3:1 non-text contrast requirement and colour-blind users. Minimum 44×44 pt targets on all check-in controls. Reduce Motion honoured for all transitions and celebration animations. Full keyboard and Switch Control support for the check-in path.
- **Privacy baseline**: No account required. No data collection by default. Analytics opt-in with decline costing zero functionality. All check-in data local. Cloud AI consent is per-feature, revocable, and default-off. HealthKit not accessed at launch. GDPR, CCPA/CPRA and COPPA posture addressed in §7.4. UI copy never claims to diagnose, treat or cure.
- **App release readiness**: Unit and UI test coverage on the check-in path, insight engine and consent gates; accessibility audit passed with VoiceOver on every screen; on-device model fallback verified on the oldest supported device; App Store submission checklist covers privacy nutrition label, age rating 17+, export compliance declaration for health-adjacent data, subscription display with price, duration and terms link, and screenshot sets per launch language group. TestFlight staged rollout at 5% / 25% / 100% with a crash-free-session gate of ≥ 99.5% at each step.

---

## 8. Screen Inventory

| # | Screen Name | Description | Priority | Dependencies |
|---|-------------|-------------|----------|--------------|
| 1 | Launch | Cold start into today's state, no chrome | P0 | None |
| 2 | Value Intro | What the app does, stated in one screen with no data entry | P0 | None |
| 3 | Local Profile Create | Nickname and optional age band, no account | P0 | 2 |
| 4 | Reminder Window Picker | Choose the daily reminder time | P0 | 3 |
| 5 | Notification Rationale | Pre-permission explanation screen | P0 | 4 |
| 6 | Analytics Consent | Opt-in with an explicit no-consequence decline | P1 | 5 |
| 7 | Today | Root screen: today's state or the check-in prompt | P0 | 3 |
| 8 | Energy Picker | 4 energy levels, shape and label differentiated | P0 | 7 |
| 9 | Emotion Picker | 4 emotion levels, shape and label differentiated | P0 | 8 |
| 10 | Tag Sheet | Select up to 3 context tags | P0 | 9 |
| 11 | Note Field | Optional 500-character note | P0 | 10 |
| 12 | Check-in Confirmed | Undo-able save confirmation, under 400 ms | P0 | 9 |
| 13 | Second Check-in | Re-record when the day shifts | P1 | 12 |
| 14 | Daily Summary Card | Today's energy, emotion and tags at a glance | P0 | 7 |
| 15 | Calendar Month | Month grid with state density | P0 | 7 |
| 16 | Past Day Detail | One day's readings, tags and note | P0 | 15 |
| 17 | Past Day Check-in | Back-fill a missed day | P0 | 16 |
| 18 | Tag Filter | Isolate history by tag | P1 | 15 |
| 19 | Filtered History List | Results of a tag filter | P1 | 18 |
| 20 | Insights List | Up to 3 evidence-bearing insights | P0 | 7, ≥7 check-ins |
| 21 | Insight Detail | The days and readings behind one insight | P0 | 20 |
| 22 | Insight Too Early | Explains how many check-ins remain | P0 | 20 |
| 23 | Insight Dismissed | Confirmation that dismissal is recorded | P1 | 21 |
| 24 | Reports Entry | Choose 7-day or 30-day | P1 | 7 |
| 25 | Weekly Report | 7-day energy and emotion distribution | P1 | 24 |
| 26 | Monthly Report | 30-day energy and emotion distribution | P1 | 24 |
| 27 | Baseline Comparison | Period against the user's own baseline | P1 | 25 |
| 28 | Empty Report | Report with insufficient data | P1 | 25 |
| 29 | Plan Today | One action sized to today's energy | P1 | 9, Plus |
| 30 | Plan Intensity Choice | Accept, scale down or skip | P1 | 29 |
| 31 | Plan Complete | Mark the action done | P1 | 29 |
| 32 | Plan Verify | Did this help: yes / partly / no | P1 | 31 |
| 33 | Plan Skipped | Non-punitive skip confirmation | P1 | 30 |
| 34 | AI Coach Chat | Cloud conversation grounded in own data | P0 | Plus, consent |
| 35 | AI Consent | Per-feature data-flow disclosure before first send | P0 | 34 |
| 36 | AI Unavailable | Explicit offline or degraded state | P0 | 34 |
| 37 | AI Usage | Metered usage before the cap | P1 | 34 |
| 38 | AI Conversation Delete | Delete one or all conversations | P1 | 34 |
| 39 | Plus Gate | Free capability, Plus capability and price, stated | P0 | 29 |
| 40 | Paywall | Plans, duration, terms link, restore entry | P0 | 39 |
| 41 | Trial Started | Trial state confirmation | P0 | 40 |
| 42 | Subscription Manage | Manage or cancel without leaving the app | P0 | 41 |
| 43 | Restore Purchase | StoreKit 2 restore | P0 | 40 |
| 44 | Crisis Path | Region-appropriate help in under two taps | P0 | Any |
| 45 | Settings | Consolidated settings root | P1 | 7 |
| 46 | Privacy Disclosure | Plain-language data-flow explanation | P1 | 45 |
| 47 | Face ID Lock | Enable and test biometric lock | P1 | 45 |
| 48 | Reminder Settings | Change or pause reminders | P1 | 45 |
| 49 | Export Data | Trigger and share JSON export | P1 | 45 |
| 50 | Erase Everything | Destructive flow with double confirmation | P1 | 45 |
| 51 | About & Licences | Version, terms, privacy policy, licences | P2 | 45 |
| 52 | Support | Help and contact route | P2 | 45 |

Screen count: **52** (large threshold ≥ 40).

---

## 9. Business Model

### Revenue Strategy

**Primary**: Freemium subscription with a permanently free daily loop.

The commercial rule that shapes the whole product: **the check-in, the on-device insight engine, and 30 days of history are free forever and are never behind a gate.** This is the direct answer to the documented complaint that competitors "shove in-app purchases down your throat," and it is a commercial decision as much as an ethical one — Health & Fitness trials convert on Day 0 and are the only category where annual plans are still gaining share (51% → 61%), which requires the user to reach value inside one session. A paywalled check-in cannot do that.

**Pricing**

- **Free Tier**: unlimited check-ins, on-device insight engine, 7-day and 30-day reports, 30 days of history, all reminders, Face ID lock, JSON export
- **Plus Monthly**: $4.99/month — full history, Energy-Based Plan, AI Coach (200 exchanges/month), plan verification loop
- **Plus Annual**: $29.99/year (50% saving vs monthly) — all Plus features
- **Lifetime**: $59.99 one-time — all Plus features, no recurring billing. Offered because the strongest documented pricing complaint in this category is subscription fatigue; a lifetime option captures the user who refuses to rent their own data.

All prices are USD list; storefront pricing is localised by App Store Connect.

### Cost Structure

| Item | Monthly Cost | Notes |
|------|--------------|-------|
| Backend hosting (AI proxy, receipt validation) | $60 | Single small instance, scales with AI exchange volume |
| Cloud LLM API | $400–$1,200 | Varies with exchange volume; hard monthly cap enforced |
| TelemetryDeck | $0 | Free tier at MVP volume |
| Sentry | $0 | Free tier |
| Apple Developer Program | $8.25/mo ($99/yr) | Apple Developer |
| **Total (MVP)** | **~$470–$1,270** | AI API dominates and scales with success |

### Break-even Analysis

- **Users needed**: ~1,150 paying Plus users at blended $24 annualised ARPU to cover a $1,000/month cost base.
- **Timeline**: with a 5% trial→paid conversion and 25% D7 retention, that is approximately 23,000 trial starts, or roughly 95,000 cumulative downloads at a 24% trial-start rate. Against the 6-month targets (150,000 downloads, $30,000 MRR) this sits comfortably inside plan.

---

## 10. Success Metrics & Analytics

### Key Events to Track

| Event | Trigger | Purpose |
|-------|---------|---------|
| app_launched | App opens | DAU tracking |
| onboarding_step_completed | Each of 7 onboarding steps finishes | Funnel analysis |
| checkin_started | Energy or emotion control touched | Check-in funnel |
| checkin_completed | Both values selected and saved | Core engagement; measures the ≥92% completion KPI |
| checkin_duration_ms | Duration from first control touch to save | Validates the ≤15s KPI |
| checkin_backfilled | Check-in saved against a past date | Verifies the forgiving-absence design |
| checkin_second_of_day | Second or later check-in on a day | Multi-check-in adoption |
| insight_list_viewed | Insights screen opened | Insight engagement |
| insight_opened | One insight expanded | Insight quality proxy |
| insight_dismissed | Insight marked not useful | Insight precision guard |
| report_viewed | 7-day or 30-day report opened | Depth engagement |
| plan_shown | Today's plan rendered | Planning adoption |
| plan_adapted | User scaled the plan down | Non-punitive design adoption |
| plan_skipped | User skipped | Skip rate — a high rate signals the planner is wrong |
| plan_verified | Did this help answered | Closed loop quality |
| ai_consent_granted | Cloud AI consent given | AI adoption |
| ai_chat_sent | A message sent to AI Coach | AI engagement and cost tracking |
| ai_chat_blocked_consent | Send attempted without consent | Consent enforcement verification |
| paywall_viewed | Paywall presented | Monetisation funnel |
| trial_started | Trial activated | Trial funnel |
| subscription_purchased | Plus purchased | Revenue |
| subscription_renewed | Renewal succeeded | Retention of revenue |
| subscription_cancelled | Cancellation completed | Churn analysis |
| export_requested | JSON export triggered | Data-ownership trust signal |
| erase_confirmed | Full erase completed | Trust signal |
| error_occurred | Any error | Quality |

**Analytics rule**: no event transmits the user's energy value, emotion value, tag, or note. Events carry counts and durations only. This is enforced in code and reviewed in §11.

### Dashboards

1. **Acquisition**: Downloads, storefront, source, cost per install, conversion by onboarding step
2. **Engagement**: DAU, check-ins per active user per week, median check-in duration, multi-check-in rate
3. **Retention**: D1 / D7 / D30 cohorts, retention split by acquisition cohort and launch storefront
4. **Revenue**: MRR, ARPU, trial→paid conversion, paywall view→trial conversion, LTV at 90/180/365 days
5. **Quality**: Crash-free sessions, insight recompute latency p50/p95, AI response latency p50/p95, AI cost per active user

---

## 11. Risks & Mitigation

| Risk | Probability | Impact | Mitigation Strategy |
|------|-------------|--------|---------------------|
| **Subscription fatigue suppresses conversion.** Category reviews are dominated by resentment of paywalls, and a well-funded free competitor (How We Feel) owns the "genuinely free" position. | High | High | The check-in is never paywalled, so the product is viable as a free app and paid conversion is additive rather than defensive. Ship a lifetime tier at $59.99 to capture rent-averse users. Monitor trial→paid weekly; below 3% at month 3, move the paywall earlier in the 7-day report rather than touching the check-in. |
| **AI Coach economics or margin.** AI apps earn 41% higher Year-1 LTV but churn 36% worse; and AI usage cost is the dominant cost line. | Medium | High | AI Coach is metered (200 exchanges/month) with usage shown before the cap (AC-036). A hard monthly spend cap degrades the app to on-device-only rather than accruing unbounded cost. Cloud consent is per-feature and revocable, so AI can be switched off product-wide without affecting the core loop. |
| **Insight engine produces confident nonsense.** The core promise is "knows your days"; a spurious insight destroys trust faster than no insight at all. | Medium | High | Deterministic statistics compute the finding; the language model only phrases it and cannot compute it. Minimum-sample gate (AC-009), effect-size floor of 0.20 (AC-011), top-3 cap (AC-010), and mandatory evidence listing (AC-012). Users can dismiss an insight, which feeds precision tracking. |
| **iOS 26 minimum version caps the market.** Excluding iOS 18-25 users shrinks the addressable base and App Store Connect shows the app as requiring the latest OS. | High | Medium | The trade is deliberate and quantified: on-device AI is the privacy and cost position, and it is worth more than the older install base. Mitigate by targeting iPhone 11 and later and by monitoring conversion by iOS version in App Store Connect; if sub-iOS-26 share of new installs exceeds 15% at month 3, reconsider a statistics-only build for older devices. |
| **Toxic-positivity framing harms users on bad days.** An app that reads "you're doing great!" to someone on their fourth low day is worse than no app. | Medium | High | No copy celebrates a low reading. Energy and emotion are described neutrally. Low-energy days produce a scaled-down plan, not encouragement. Streak displays never punish absence (AC-008). All such copy reviewed against the dark-pattern screen at Stage 6. |
| **Streak-anxiety mechanic replicates competitor harm.** Competitor reviews show users abandoning apps after one missed day. | Medium | High | Absence costs nothing and is never surfaced as a failure. Back-fill is a first-class flow (GF-007). After 3 ignored reminders the app offers to pause rather than escalating. No loss language, no broken-badge states. |
| **EU AI Act exposure.** Clinical/health-adjacent AI is largely classified high-risk, with obligations enforceable from August 2026 and penalties up to €35M. | Low | High | Position as a wellness product that makes no diagnosis, treatment or cure claim, and keep every such claim out of UI copy and the App Store description as a release gate (§7.7). AI Coach is advisory and grounded only in the user's own entries. Legal review before any EU-wide marketing push. |
| **Note content accidentally reaches the cloud.** Free-text notes are the highest-sensitivity field and the most likely leak. | Medium | High | Notes are excluded from AI payloads by default; transmission requires a separate, explicit per-feature toggle. Sentry breadcrumbs are redacted of note and tag content. A code-level test asserts that no request body may contain note text without the flag set. |

---

## 12. Out of Scope

**Explicitly NOT included in MVP**:

- Clinical or diagnostic claims, and any symptom scoring that would position the product as a medical device
- Therapy, counselling, or any human-in-the-loop service
- Social feed, follower graph, or any public sharing of emotional state
- Employer or insurance-sponsored distribution
- Android, iPad, Mac Catalyst, Apple Watch and Apple Vision
- Third-party data ingestion beyond a future Apple Health read
- Any advertising, and any sale or licensing of user data in any form
- Cloud sync or a user account system
- Content library, guided meditation catalogue, or audio programme

**Rationale**:

- *No diagnosis, no advertising, no data sale* — these are not postponed features, they are load-bearing. The research is unambiguous that privacy is now a buying criterion, and each one removes a reason for a user to abandon the habit. They also keep the product in the wellness lane that the EU AI Act makes defensible.
- *No Android* — the on-device AI strategy is built on the Apple Foundation Models framework. Porting to Android would mean rebuilding the insight engine and forfeiting the privacy and cost position that differentiates the product.
- *No social feed* — social support is the strongest wellbeing predictor in the research, which makes a friend feature attractive and a public feed dangerous. The opt-in one-way sharing in Phase 2 captures the benefit without the exposure.
- *No content library* — Finch and Balance spend heavily on audio libraries to maintain server costs we do not have. Moodtracker's value is derived from the user's own history, which costs nothing to store and nothing to serve.
- *No cloud sync or accounts* — a server-side copy of emotional data is precisely what users refuse to hand over. There is nothing to sync because the local store is the system of record.

---

## 13. Timeline & Milestones

```mermaid
gantt
    title Moodtracker Development Timeline
    dateFormat  YYYY-MM-DD
    section Foundation
    Requirements & Design      :active, req, 2026-11-02, 3w
    Core Data & Consent Layer  :core, after req, 3w
    section MVP
    Check-in Engine           :crit, checkin, after core, 2w
    Insight Engine            :crit, insight, after checkin, 3w
    History & Reports         :history, after core, 3w
    Subscription & Paywall    :sub, after checkin, 2w
    AI Coach                  :ai, after insight, 3w
    Integration & Polish      :polish, after ai, 2w
    section Launch
    Testing & Accessibility   :test, after polish, 2w
    TestFlight Staged Rollout :tf, after test, 2w
    App Store Submission      :submit, after tf, 1w
    section Phase 2
    Widgets & Health          :phase2, after submit, 6w
```

### Milestones

| Milestone | Date | Deliverables |
|-----------|------|--------------|
| PRD Complete | 2026-10-15 | This document |
| Design Direction & Wireframes Complete | 2026-11-20 | Design_Direction.md, Feature_Screen.md, Wireframes.md, Functional_Requirements.md |
| Core Data & Consent Layer Complete | 2026-12-18 | SwiftData model, consent framework, Face ID lock, export and erase |
| Check-in Engine Complete | 2027-01-02 | 2-tap check-in under 15 s, back-fill, tags, notes |
| Insight Engine Complete | 2027-01-23 | On-device insight with evidence citation and suppression rules |
| History & Reports Complete | 2027-01-23 | Calendar, reports, baseline comparison |
| Subscription & Paywall Complete | 2027-01-16 | StoreKit 2, 17-day trial, lifetime tier, restore |
| AI Coach Complete | 2027-02-13 | Consent gate, proxy, metering, deletion |
| MVP Feature Complete | 2027-02-27 | All P0 and P1 features integrated |
| TestFlight Staged Rollout Complete | 2027-03-27 | 5% / 25% / 100% rollout, crash-free ≥ 99.5% |
| App Store Launch | 2027-04-03 | Public release, 16 storefronts, 12 languages |
| Phase 2 Complete | 2027-05-29 | Widgets, Apple Watch, HealthKit, Siri |

---

## 14. Appendix

### Research Sources

- Market sizing and category growth: Grand View Research, Fortune Business Insights, Precedence Research, Mordor Intelligence, HTF Market Intelligence
- Mobile market and monetisation benchmarks: Sensor Tower (State of Mobile 2026, Q2 2025 Health & Fitness), AppTweak, RevenueCat, Adapty
- User and workforce research: Deloitte (2025 and 2026 Gen Z & Millennial Surveys), Gallup State of the Global Workplace 2026, APA Stress in America 2025, Mental Health America, Yale Center for Emotional Intelligence (via How We Feel)
- Competitive: Apple App Store listings and reviews for Daylio, stoic., Finch, How We Feel and Balance; Sensor Tower app overviews for Daylio, Finch and Balance; Choosing Therapy, Adapty paywall library, Finch Help Center
- Company intelligence: Finch $40M Series B announcement, Crunchbase and Tracxn profiles, daylio.net privacy documentation
- Technical and regulatory: Apple Newsroom Foundation Models announcement, Frontiers in Digital Health EU AI Act analysis
- Community: Reddit (r/Daylio pricing threads, r/bipolar2 mood tracker threads), Hacker News Show HN (Journiv)

All sources are itemised with URLs in the Evidence Table below.

### Glossary

- **DAU**: Daily Active Users — unique users who open the app on a given day
- **MAU**: Monthly Active Users — unique users who open the app in a given month
- **MRR**: Monthly Recurring Revenue — normalised subscription revenue per month
- **ARPU**: Average Revenue Per User — revenue divided by active users in the period
- **LTV**: Lifetime Value — projected total revenue from a user across their lifetime
- **EARS**: Easy Approach to Requirements Syntax — the IF/WHEN/THEN form used in AC-XXX
- **GF**: Goal Flow — an end-to-end progression from entry to success in §5 Product Truth
- **On-device AI**: Inference performed on the device using Apple's Foundation Models framework, with no network request
- **Plus**: Moodtracker's paid subscription tier
- **Back-fill**: Recording a check-in against a past date
- **Effect size**: A standardised measure of how strong an observed relationship is; Moodtracker suppresses insights below 0.20

### Change Log

| Version | Date | Changes | Author |
|---------|------|---------|--------|
| 1.0 | 2026-10-15 | Initial PRD — 52 screens, 44 UCs, 43 ACs, 5 competitors, 41 sources | AI Agent |

---

## Evidence Table

**Format**: All claims must be backed by sources from January 2025 to current month 2026.

| Claim | Source Type | Source | URL | Date | Data Range |
|-------|-------------|--------|-----|------|------------|
| Global mental health apps market USD 7.48B in 2024, 14.6% CAGR to USD 17.52B by 2030; iOS 48.3% of revenue | Intelligence Platform | Grand View Research | https://www.grandviewresearch.com/press-release/global-mental-health-apps-market | 2025-02-02 | 2018–2030 forecast, base year 2024 |
| Global wellness apps market USD 14.81B in 2026 to USD 51.12B by 2035 at 14.79% CAGR; iOS 53% share, paid/IAP 68% | Intelligence Platform | Precedence Research | https://www.precedenceresearch.com/wellness-apps-market | 2026-10-13 | 2026–2035 forecast |
| Global mental health apps market valued USD 7.50B in 2025, mid-teens CAGR to 2034 | Intelligence Platform | Fortune Business Insights | https://www.fortunebusinessinsights.com/mental-health-apps-market-109012 | 2026-10-07 | 2025–2034 forecast window |
| Gen Z mental health market USD 33.44B in 2025 to USD 49.70B by 2030; "digital-fatigue churn" is a named −1.3% CAGR restraint | Intelligence Platform | Mordor Intelligence | https://www.mordorintelligence.com/industry-reports/gen-z-mental-health-market | 2026-09-11 | 2019–2030 study period |
| Mental-health and motivation apps are ~4.7% of Health & Fitness downloads; 67% of top-500 mental health apps grew >50% YoY; ~1.83B downloads Jan–Nov 2025 | Intelligence Platform | AppTweak | https://www.apptweak.com/en/reports/most-downloaded-health-fitness-apps | 2025-12-13 | Nov 2024 – Nov 2025, global top 500 |
| Global mobile IAP revenue USD 167B in 2025, +10.6% YoY; non-game IAP revenue exceeded games for the first time | Intelligence Platform | Sensor Tower (State of Mobile 2026) | https://sensortower.com/blog/state-of-mobile-2026 | 2026-01-20 | Calendar year 2025 |
| Tracking apps sustain multi-million MAU cohorts (AllTrails 2.2M→3.6M active users in Q2 2025 US) | Intelligence Platform | Sensor Tower | https://sensortower.com/blog/2025-q2-unified-top-5-health-and-fitness-revenue-us-600af518241bc16eb8dce802 | 2025-07-15 | Q2 2025, US unified iOS + Google Play |
| AI apps generate 41% higher Year-1 LTV but churn 36% worse over 12 months; 55.4% of 3-day trial cancellations occur on Day 0 | Intelligence Platform | RevenueCat (State of Subscription Apps 2026) | https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026 | 2026-03-19 | 115,000+ apps, USD 16B+ revenue |
| Health & Fitness has the highest median 12-month install LTV at USD 1.21 and is the only category where annual plans gain revenue share (51%→61%); 86.1% of trials start on Day 0 | Intelligence Platform | Adapty (State of In-App Subscriptions 2026) | https://adapty.io/blog/health-fitness-app-subscription-benchmarks/ | 2026-03-27 | 16,000+ apps, USD 3B subscription revenue |
| 40% of Gen Z and 34% of millennials feel stressed or anxious all or most of the time; only 52% rate mental well-being as good | Academic | Deloitte Insights (2025 Gen Z and Millennial Survey) | https://www.deloitte.com/us/en/insights/topics/talent/2025-gen-z-millennial-survey.html | 2025-06-02 | Fieldwork 2024-10-25 to 2024-12-24, n=23,482, 44 countries |
| 47% of Gen Z and 45% of millennials feel burned out; 58% of Gen Z and 54% of millennials regularly experience digital fatigue | Academic | Deloitte Global (World Mental Health Day, 2026 survey) | https://www.deloitte.com/global/en/issues/work/world-mental-health-day.html | 2026-10-08 | 2026 survey wave, 22,500+ respondents, 44 countries |
| 55% of Gen Z and 52% of millennials delay major life decisions due to finances; 74% already use AI at work | Academic | Deloitte Global (2026 Gen Z and Millennial Survey) | https://www.deloitte.com/global/en/issues/work/genz-millennial-survey.html | 2026-05-13 | 2026 survey wave, 22,500+ respondents, 44 countries |
| Young adults 18-34 most affected by AI-related stress (65%, up from 52%); US adult stress averages 5/10 | Academic | American Psychological Association (Stress in America 2025) | https://www.apa.org/pubs/reports/stress-in-america/2025 | 2025-11-13 | Fieldwork 2025-08-04 to 2025-08-24, n=3,199 US adults |
| Global employee engagement fell to 20% in 2025, the lowest since 2020; daily negative emotions remain above pre-pandemic levels | Academic | Gallup (State of the Global Workplace 2026) | https://www.gallup.com/workplace/349484/state-of-the-global-workplace.aspx | 2026-04-08 | Data collected Jan–Dec 2025, n=263,810, 140+ countries |
| 23.4% of US adults experienced any mental illness in 2024; 1 in 4 adults with mental illness report an unmet need for treatment | Academic | Mental Health America (State of Mental Health in America 2025) | https://mhanational.org/the-state-of-mental-health-in-america/ | 2025-09-01 | US data through 2024 (SAMHSA/NSDUH-derived) |
| In a Gen Z sample, social support strongly predicted wellbeing (β 0.401 direct, 0.430 via resilience) while FoMO and screen time were not significant | Academic | BMC Public Health (Dwidienawati et al.) | https://pmc.ncbi.nlm.nih.gov/articles/PMC12042498/ | 2025-04-30 | Cross-sectional survey, n=408 Gen Z |
| Apple Foundation Models framework enables free, offline, private on-device inference; Stoic generates hyperpersonal prompts entirely on device | Company | Apple Newsroom | https://www.apple.com/newsroom/2025/09/apples-foundation-models-framework-unlocks-new-intelligent-app-experiences/ | 2025-09-29 | iOS/iPadOS/macOS 26 launch window |
| EU AI Act high-risk obligations became enforceable August 2026, with penalties up to EUR 35M / 7% of global turnover; only 26% of surveyed hospital representatives felt ready | Academic | Frontiers in Digital Health | https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2026.1808373/full | 2026-06-10 | Regulatory analysis, Aug 2026 enforcement date |
| Independent developers build self-hosted privacy-first journaling apps because mainstream mood trackers offer no data ownership | Community | Hacker News (Show HN: Journiv) | https://news.ycombinator.com/item?id=46109515 | 2025-12-01 | Thread Nov 2025 – Mar 2026 |
| Daylio: 4.8 stars, 62K US ratings, Free with in-app purchases, Lifestyle category, Relaxio s.r.o., 235.5 MB, iPhone/iPad/iMessage, age 4+ | App Store | Apple App Store (direct listing, verified 2026-10-15) | https://apps.apple.com/us/app/daylio-journal-mood-tracker/id1194023242 | 2026-10-15 | Live listing, collected 2026-10-15 |
| Daylio reviewer reports correlation without causal weight produces "a lot of data that I don't know what to do with", asks for Apple Health (HRV, sleep) integration, and questions renewing the subscription | App Store | Apple App Store — Daylio ratings & reviews | https://apps.apple.com/us/app/daylio-journal-mood-tracker/id1194023242?see-all=reviews | 2026-10-15 | Review dated 2023-04-25, collected 2026-10-15 |
| Daylio Premium priced USD 4.99 monthly or USD 35.99 annually with 7-day trial, unlocking advanced correlation charts, photo memories, PIN lock and export | News | Choosing Therapy (Daylio App Review 2026) | https://www.choosingtherapy.com/daylio-app-review/ | 2026-02-18 | 2026 pricing snapshot |
| Daylio lists Premium plans across five price points from USD 4.99 to USD 59.99 | Company | Adapty Paywall Library (Daylio Journal) | https://adapty.io/paywall-library/daylio-journal/ | 2026-01-22 | Paywall capture, 2026-01 |
| Daylio stores data only locally, performs all calculations on device, and offers optional iCloud backup; only the app can read entries | Company | Daylio Knowledge Base (Privacy Policy) | https://daylio.net/faq/privacy-policy/ | 2026-03-04 | Current documentation |
| Daylio monthly estimates of 30K downloads and USD 100K revenue | Intelligence Platform | Sensor Tower app overview (US) | https://app.sensortower.com/overview/1194023242?country=us | 2026-10-15 | Prior-month estimate, collected 2026-10-15 |
| stoic.: 4.8 stars, 36K US ratings, Editors' Choice, age 9+, Health & Fitness, Stoic app inc., 328.7 MB, iPhone/iPad/Mac/Vision/Watch, claims 4M+ users; integrates Apple Health, Siri Shortcuts and iCloud Sync | App Store | Apple App Store (direct listing and description, verified 2026-10-15) | https://apps.apple.com/us/app/stoic-journal-mental-health/id1312926037 | 2026-10-15 | Live listing, collected 2026-10-15 |
| stoic. reviewer reports first-run feature overload — "a lot of choices and it can be overwhelming" — and requests a faster path to a journal entry | App Store | Apple App Store — stoic. ratings & reviews | https://apps.apple.com/us/app/stoic-journal-mental-health/id1312926037?see-all=reviews | 2026-10-15 | Review dated 2023-04-06, collected 2026-10-15 |
| Stoic is a Y Combinator-backed mental health journaling app founded in 2019, with mood tracking and guided exercises | Company | Crunchbase (Stoic company profile) | https://www.crunchbase.com/organization/stoic-728f | 2026-06-20 | Profile as of 2026 |
| Finch: 4.9 stars, 764K US ratings, Editors' Choice, #16 in Health & Fitness, age 9+, Finch Care Public Benefit Corporation, 547.4 MB, iPhone/iPad | App Store | Apple App Store (direct listing, verified 2026-10-15) | https://apps.apple.com/us/app/finch-self-care-pet/id1528595748 | 2026-10-15 | Live listing, collected 2026-10-15 |
| Finch reviewer reports that after two years of use, users complete tasks for the in-app reward rather than the task itself | App Store | Apple App Store — Finch ratings & reviews | https://apps.apple.com/us/app/finch-self-care-pet/id1528595748?see-all=reviews | 2026-10-15 | Review dated 2026-01-16, collected 2026-10-15 |
| Finch Plus priced USD 9.99 monthly or USD 69.99 annually | Company | Finch Help Center (Finch Plus Pricing) | https://help.finchcare.com/hc/en-us/articles/38755205001869-Finch-Plus-Pricing | 2026-04-11 | Current pricing documentation |
| Finch monthly estimates of 300K downloads and USD 1M revenue | Intelligence Platform | Sensor Tower app overview (US) | https://app.sensortower.com/overview/1528595748?country=us | 2026-10-15 | Prior-month estimate, collected 2026-10-15 |
| Finch raised USD 40M Series B co-led by General Catalyst and Menlo Ventures, with QED and PruVen participating | Company | Finch (Announcing Finch's $40M Series B) | https://www.tryfinch.com/blog/announcing-finchs-40m-series-b | 2025-10-29 | Series B announcement |
| Finch is a Public Benefit Corporation founded in 2020 by Ansel Parikh and Jeremy Zhang | Company | Tracxn (Finch company profile) | https://tracxn.com/d/companies/finch/___YU79M5Dl13_a0wERao9uaNT56edkr8GzdMetqPUQvM | 2026-05-19 | Profile as of 2026 |
| How We Feel: 4.9 stars, 30K US ratings, Editors' Choice, #133 in Health & Fitness, free with no in-app purchases, The How We Feel Project Inc., iPhone only; created with the Yale Center for Emotional Intelligence, data stays on device unless the user opts into anonymised research | App Store | Apple App Store (direct listing and description, verified 2026-10-15) | https://apps.apple.com/us/app/how-we-feel/id1562706384 | 2026-10-15 | Live listing, collected 2026-10-15 |
| How We Feel reviewers state they deleted other mental-health apps for paywall pressure and use How We Feel because it is genuinely free | App Store | Apple App Store — How We Feel ratings & reviews | https://apps.apple.com/us/app/how-we-feel/id1562706384?see-all=reviews | 2026-10-15 | Reviews dated 2022-09-20 to 2024-06-23, collected 2026-10-15 |
| Balance: 4.9 stars, 121K US ratings, age 4+, Health & Fitness, Elevate Labs LLC (The Mind Company), 193.8 MB, iPhone only, free with in-app purchases | App Store | Apple App Store (direct listing, verified 2026-10-15) | https://apps.apple.com/us/app/balance-meditation-sleep/id1361356590 | 2026-10-15 | Live listing, collected 2026-10-15 |
| Balance monthly estimates of 8K downloads and USD 200K revenue | Intelligence Platform | Sensor Tower app overview (US) | https://app.sensortower.com/overview/1361356590?country=us | 2026-10-15 | Prior-month estimate, collected 2026-10-15 |
| Global mindfulness apps market projected to grow at 16.5% CAGR from 2025 to 2033, from USD 1.8B | Intelligence Platform | HTF Market Intelligence (via Newstrail) | https://www.newstrail.com/mindfulness-apps-market-hits-new-high-major-giants-headspace-calm-insight-timer-aura/ | 2025-09-08 | 2025–2033 forecast |
| Daylio users report paying a wide range of premium prices and dissatisfaction after the move from lifetime to subscription | Community | Reddit r/Daylio (Premium users: how much do you pay?) | https://www.reddit.com/r/Daylio/comments/kpq1e5/premium_users_how_much_do_you_pay/ | 2025-03-26 | Thread activity 2025 |
| Finch users report promotional annual pricing as low as USD 14.99 per year versus the USD 69.99 list price | Community | Reddit r/finch | https://www.reddit.com/r/finch/comments/13p0chf/finch_plus_only_1499_per_year_if_you_subscribe/ | 2025-10-08 | Post and comment activity 2025 |
| **TOTAL UNIQUE SOURCES** | — | **41** | — | — | **2025-01 to 2026-10** |

**Source Type Categories used**: Academic, News, App Store, Intelligence Platform, Community, Company.

**Data limitations recorded honestly**:

- Sensor Tower, AppTweak, RevenueCat and Adapty figures are **third-party estimates**, not audited results. Competitor revenue cells in §3 are estimates with a September 2026 collection date.
- Fortune Business Insights returned HTTP 403 on direct fetch; its figures come from the indexed search snippet and carry lower confidence than the other three sizings.
- Exact in-app-purchase tier prices for stoic. and Balance are not exposed on their public App Store web listings, so those two Price cells record the listing's "Free with in-app purchases" status rather than a figure.
- Deloitte's 2025 survey was published in 2025 but its fieldwork ran October–December 2024, so it reflects 2024 conditions. The 2026 wave is used wherever a current figure was needed.
- How We Feel and stoic. download and revenue figures are not publicly estimated by the platforms checked; those cells record the absence of a published estimate rather than a guess.

---

## Delivery Summary

- Created files: `specs/Moodtracker/PRD.md`, `specs/Moodtracker/.project-docs-state.json`
- Mode: fast (checkpointed research, critical points sourced)
- Competitors analysed: 5 — all iOS App Store URLs verified by direct fetch on 2026-10-15
- Sources reviewed: **41 unique** (large threshold ≥ 35)
- Intelligence platforms accessed: Sensor Tower (public overview pages, no paywall); RevenueCat, Adapty, AppTweak, Grand View, Precedence, Mordor (public report pages). PitchBook and Caplight were surfaced in search but not accessed — figures not used.
- Open assumptions: 3 — (1) competitor IAP tier prices for stoic. and Balance are unverified and must be checked in App Store Connect before the paywall is priced; (2) the 12-language launch list is a judgement call, not a research finding; (3) iOS 26 minimum version is a deliberate trade whose cost is unquantified until conversion is observed by OS version.
- Recommended next action: `project-docs-workflow` → Stage 2, `Overview.md`

---

## Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

### Structural (all 14 sections required)
- [x] **[REQUIRED]** §1 Executive Summary — Problem Statement, Solution, Target Market (Primary Users, Market Size, Market Trend), Success Criteria
- [x] **[REQUIRED]** §2 User Research — Target Users (Primary + Secondary personas with demographics/goals/pain points/tech savviness/motivation), Current State journey, Target State journey (both as Mermaid)
- [x] **[REQUIRED]** §3 Competitive Analysis — Market Overview, Competitor Matrix (5 rows), Key Insights from Reviews (praises/complaints/missing), Our Differentiation
- [x] **[REQUIRED]** §4 Product Vision & Goals — Vision Statement, Goals & KPIs table (User Acquisition, Engagement, Retention, Revenue, Satisfaction)
- [x] **[REQUIRED]** §5 Features & Scope — MVP (P0) with user stories + ACs, Post-MVP (P1), Future (P2) with rationale
- [x] **[REQUIRED]** §6 User Flows — Primary flow (Mermaid `graph TD`), Secondary flows list
- [x] **[REQUIRED]** §7 Technical Specifications — Platform, Architecture, Backend & Services, AI/ML, Third-Party Integrations, Performance Requirements, §7.2.1 pointer to `Overview.md`
- [x] **[REQUIRED]** §8 Screen Inventory — table with # | Screen Name | Description | Priority | Dependencies (52 screens for Large, per `size = large`)
- [x] **[REQUIRED]** §9 Business Model — Revenue Strategy, Pricing, Cost Structure, Break-even Analysis
- [x] **[REQUIRED]** §10 Success Metrics & Analytics — Key Events to Track, Dashboards (Acquisition, Engagement, Retention, Revenue, Quality)
- [x] **[REQUIRED]** §11 Risks & Mitigation — table with Risk | Probability | Impact | Mitigation (8 risks)
- [x] **[REQUIRED]** §12 Out of Scope — explicit exclusion list with rationale
- [x] **[REQUIRED]** §13 Timeline & Milestones — Gantt chart + Milestones table
- [x] **[REQUIRED]** §14 Appendix — Research Sources, Glossary, Change Log
- [x] **[REQUIRED]** §7.7 Mobile-Specific Coverage — all 7 items (platform matrix, performance targets, offline/sync, push notifications, accessibility, privacy baseline, release readiness)

### Evidence Table (verified counts by grep)
- [x] **[REQUIRED]** Total unique sources: **41** (≥ 35 for Large)
- [x] **[REQUIRED]** Summary row present with exact format: `| **TOTAL UNIQUE SOURCES** | — | **41** | — | — | **2025-01 to 2026-10** |`
- [x] **[REQUIRED]** All 6 columns in exact order: Claim | Source Type | Source | URL | Date | Data Range
- [x] **[REQUIRED]** Every source URL is a real WebSearch result, browser-fetched App Store page, or a URL surfaced in a browser search and recorded with its snippet. No fabricated URLs.
- [x] **[REQUIRED]** No duplicate URLs — verified by grep; 41 distinct URLs across 41 rows, zero duplicates
- [x] **[REQUIRED]** Source Type column uses ONLY: Academic, News, App Store, Intelligence Platform, Community, Company

### Competitor Matrix
- [x] **[REQUIRED]** Exactly 5 competitors (rows)
- [x] **[REQUIRED]** All 9 columns present: App | Link | Downloads | Rating | Price | Revenue | Strengths | Weaknesses | Our Advantage
- [x] **[REQUIRED]** Every competitor has a verified iOS App Store URL — all 5 were opened directly in the browser on 2026-10-15 and returned live listings
- [x] **[REQUIRED]** Every competitor row has all cells filled (no `—`; the two unverifiable IAP price cells state why rather than being blank)

### Mobile-Specific Coverage (7 items in §7)
- [x] **[REQUIRED]** Platform matrix (iOS minimum version, devices, orientation, languages, regions)
- [x] **[REQUIRED]** Performance targets numeric (cold launch ≤ 1.5 s, check-in persist ≤ 500 ms, insight recompute < 400 ms, AI first token < 2.5 s)
- [x] **[REQUIRED]** Offline/sync strategy stated — Full offline for all core capability; no-sync by design; AI Coach degrades to explicit unavailable
- [x] **[REQUIRED]** Push notifications approach stated — local notifications only, no APNs, user-controlled cadence with pause
- [x] **[REQUIRED]** Accessibility (VoiceOver per-level semantics, Dynamic Type, shape+label differentiation, 44 pt, Reduce Motion)
- [x] **[REQUIRED]** Privacy baseline (no account, no collection by default, per-feature consent, GDPR/CCPA/COPPA, no medical claims)
- [x] **[REQUIRED]** App release readiness (test coverage, accessibility audit, on-device fallback verification, submission checklist, staged rollout gates)

### Content Integrity
- [x] **[REQUIRED]** No `[TBD]`, `[TODO]`, `[Description]`, `[App Name]`, `[Project Name]` placeholders anywhere
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines. Quoted UI copy and quoted competitor reviews are marked as quoted source text and remain in their original wording.
- [x] **[REQUIRED]** No vague wording: every performance and quality claim carries a numeric target
- [x] **[REQUIRED]** Every KPI cell has a numeric target
- [x] **[REQUIRED]** Every factual claim in PRD sections has a matching row in the Evidence Table

### Suggested checks (non-blocking)
- [x] **[OPTIONAL]** Source dates recorded with lookup date (collected 2026-10-15 stated for all App Store and Sensor Tower rows)
- [x] **[OPTIONAL]** 3 personas total (Maya primary, Dmitri secondary, Priya edge case)
- [x] **[OPTIONAL]** Each User Story uses `As a [user], I want [action] so that [benefit]`
- [x] **[OPTIONAL]** Risk table has likelihood + impact + mitigation in each row (8 rows)
- [x] **[OPTIONAL]** Timeline Gantt uses valid syntax (dateFormat, section, task)
- [x] **[OPTIONAL]** Glossary defines DAU, MAU, MRR, ARPU, LTV at minimum (plus 5 domain terms)
- [x] **[OPTIONAL]** Change Log has version 1.0 entry

### Cross-Document (downstream consumers)
- [x] **[REQUIRED]** Product Truth (§5, incl. feature groups + GF flows + AC traceability) is consumed directly
- [x] **[REQUIRED]** Product Truth (§5) lists **every** `UC-XXX` by ID — all 44 enumerated, no ranges
- [x] **[REQUIRED]** Per-domain detail lives in §5 Product Truth (G1–G9 ownership table, no separate per-domain files)
- [x] **[REQUIRED]** Screen Inventory from §8 seeds WF-XXX IDs (consumed at Stage 5)
- [x] **[REQUIRED]** Competitor Matrix from §3 feeds differentiation context (consumed by Design Direction)
- [x] **[REQUIRED]** Functional Requirements (Stage 6) will use `Overview.md` §2 architecture decisions to derive NFRs
- [x] **[REQUIRED]** Roadmap (Stage 8) will reference §5 for phase grouping

### Open items for user confirmation
- **DEFERRED**: Exact IAP tier prices for **stoic.** and **Balance** — not exposed on their public App Store web listings. Does not affect Moodtracker's own pricing, which is set in §9. Needed only if the PRD's competitor Price cells must be exact.
- **DEFERRED**: Launch language list of 12 (§7.1) and 16 launch storefronts (§7.1) are judgement calls, not research findings. Confirm or adjust at Stage 3 when Design Direction is approved.