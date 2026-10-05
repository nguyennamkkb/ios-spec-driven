# Cross-Cutting Flows (Multi-Domain Journeys)

> **Multi-domain journeys** that span 2+ domains. NOT owned by any single per-domain file.
> Each domain references the journeys touching it via `§D Cross-Domain Flows IN` and `§E Cross-Domain Flows OUT`.
> Per-domain files do NOT duplicate these journeys.

---

## How to use this file

When a user journey crosses domain boundaries, the diagram lives here, not in any per-domain file. Each per-domain file references the journey by ID in its §D/§E.

Example cross-reference in `ux-flows/01-check-in-and-logging.md` §E:
> Journey-002 (Daily loop): see `_cross-cutting-flows.md §Journey-002`

Critical-journey mapping (template requires auth-recovery, purchase, notification deep link, search-driven):
- purchase (no cart in this product) → Journey-004 Locked Feature to Paid Unlock (StoreKit subscription)
- notification deep link → Journey-005 Nudge and Deep Link
- search-driven (no storefront search; history search is single-domain 02) → Journey-003 legs: chart/tag drill → WF-007 prefiltered / WF-009 entry
- auth recovery (401): N/A — no mandatory auth exists (Sign in with Apple is optional; CloudKit uses the system account, no 401 surface). If a custom backend ever lands, append a new Journey section per the guide below.

---

## Journey-001: First Launch to First Check-In

**Spans domains**: 06-account-and-growth → 01-check-in-and-logging
**Touches screens**: WF-001 (Onboarding) → WF-002 (Check-In Home)
**User goal**: New user completes onboarding and lands ready to log

**Trigger**: Cold launch with no completed-onboarding flag

**Success path**:
1. WF-001 slides 1–3 → Continue taps (Skip visible throughout)
2. WF-001 slide 4 → reminder opt-in preset (or Skip)
3. System permission sheet → granted or denied (both complete onboarding)
4. WF-001 dismisses → WF-002 fresh-today with Start CTA

**Alternative paths**:
- Skip on any slide → straight to WF-002 (no reaction needed — navigation)
- Permission denied → manual-path note + finish ([Recovery §5.5 Soft block] + `_app-wide-patterns.md §1.4`)
- Pager stall → Skip fallback ([Banner §2.5])

```mermaid
flowchart TD
    A[WF-001 Slide 1-3] -->|Continue| B[WF-001 Slide 4 reminder]
    A -->|Skip| D[WF-002 Today fresh]
    B -->|accept or Skip| C[System permission sheet]
    C -->|granted| D
    C -->|denied| E[Manual-path note]
    E --> D
    style A fill:#87CEEB
    style B fill:#87CEEB
    style C fill:#FFE4B5
    style D fill:#90EE90
    style E fill:#90EE90
```

**Domain references**:
- `ux-flows/06-account-and-growth.md` §E.1 (hands off to WF-002)
- `ux-flows/01-check-in-and-logging.md` §D.1 (receives from WF-001)
- `wireframes/06-account-and-growth.md §G WF-001` — source of entry point
- `PRD.md §5` (UC-022) — onboarding use case

---

## Journey-002: Daily Log, Review, and Streak Loop

**Spans domains**: 01-check-in-and-logging → 02-history-and-journal → 05-engagement-and-habit
**Touches screens**: WF-002 → WF-003 → WF-004 → WF-005 → WF-006 (+ WF-009 review, WF-021 streak)
**User goal**: User logs today, optionally reviews, sees continuity kept

**Trigger**: Today unlogged (tab open, widget tap, reminder tap, rescue link)

**Success path**:
1. WF-002 Start → WF-003 emotion pick → WF-004 energy set/skip → WF-005 tags/note → Save
2. WF-006 confirmation (hero + streak delta) → Done → WF-002 logged
3. Review-today → WF-009; streak pill/line → WF-021; rescue link returns here

**Alternative paths**:
- Cancel/swipe at any sheet → WF-002, nothing stored (sheet lifecycle, `_app-wide-patterns.md §13`)
- Double-entry race → WF-009 review-today ([Banner §2.5])
- Save fails → CTA retry with draft kept ([Recovery §5.2 Retry button] + `_app-wide-patterns.md §1.1`)
- Guard CTAs from thin-data screens land at WF-002/WF-003 mid-loop (no reaction — navigation)

```mermaid
flowchart TD
    A[WF-002 Unlogged] -->|Start| B[WF-003 Emotion]
    B -->|Continue| C[WF-004 Energy]
    C -->|Continue or Skip| D[WF-005 Tags + note]
    D -->|Save| E[WF-006 Confirmation]
    E -->|Done| F[WF-002 Logged]
    F -->|Review| G[WF-009 Entry detail]
    F -->|pill| H[WF-021 Streaks]
    H -->|rescue| A
    D -->|save fails| D
    B -->|race| G
    style A fill:#87CEEB
    style B fill:#87CEEB
    style C fill:#87CEEB
    style D fill:#87CEEB
    style E fill:#87CEEB
    style F fill:#90EE90
    style G fill:#DDA0DD
    style H fill:#DDA0DD
```

**Domain references**:
- `ux-flows/01-check-in-and-logging.md` §B (Flow-001 → Flow-005) + §E.1/§E.2
- `ux-flows/02-history-and-journal.md` §D.1 (receives review landings)
- `ux-flows/05-engagement-and-habit.md` §D.1 (receives pill landings) + §E.1 (rescue out)
- `PRD.md §5` (GF-001) — goal flow Entry → confirm → success

---

## Journey-003: Curiosity to Cited Answer to Action

**Spans domains**: 03-insights-and-charts → 04-ai-guidance → 02-history-and-journal → 01-check-in-and-logging
**Touches screens**: WF-011 → WF-016 → WF-017 → WF-019 (+ WF-009/WF-014/WF-007 evidence, WF-002 log)
**User goal**: User goes from a chart question to an AI answer to a tried habit

**Trigger**: Insight link, evidence strip, chart-source link, tip question, or direct Insights visit

**Success path**:
1. WF-011 takeaway → drill or WF-006 insight link arrives
2. WF-016 hero + chips → expand/verify → follow-up
3. WF-017 cited answer (thin-data honest when under 10 entries) → save-as-tip
4. WF-019 hero tip → tried-it for the week → log CTA closes loop at WF-002

**Alternative paths**:
- Chart drill-outs → WF-009/WF-007 evidence in 02 instead of AI (navigation, no reaction)
- Search-driven leg: WF-014 tag row → WF-007 prefiltered → WF-009 entry (covers the search-driven critical journey shape)
- Citation chips → WF-009 read-only-first with cited banner (`_app-wide-patterns.md §6.2`)
- Answer fails → bubble retry ([Recovery §5.2 Retry button]); offline send queues (`_app-wide-patterns.md §3.2`)
- Locked AI → WF-023 paywall (Journey-004); return resumes thread

```mermaid
flowchart TD
    A[WF-011 Takeaway] -->|drill or link| B[WF-016 Insight + chips]
    B -->|follow-up| C[WF-017 Cited answer]
    C -->|save| D[WF-019 Tips]
    D -->|tried| E[WF-002 Log loop]
    B -->|chip| F[WF-009 Cited entry]
    C -->|thin data| G[Honest notice + generic label]
    B -->|locked| H[WF-023 Paywall]
    H -->|subscribed| B
    style A fill:#87CEEB
    style B fill:#87CEEB
    style C fill:#87CEEB
    style D fill:#87CEEB
    style E fill:#90EE90
    style F fill:#DDA0DD
    style G fill:#FFE4B5
    style H fill:#DDA0DD
```

**Domain references**:
- `ux-flows/03-insights-and-charts.md` §E.1/§E.2 + §D.1/§D.2
- `ux-flows/04-ai-guidance.md` §B (Flow-017 → Flow-020) + §E.1/§E.2/§E.4
- `ux-flows/02-history-and-journal.md` §D.2/§D.3 (drill + citation landings)
- `ux-flows/01-check-in-and-logging.md` §D.3 (log-CTA landings)
- `PRD.md §5` (GF-003, GF-004) — question-to-action goal flows

---

## Journey-004: Locked Feature to Paid Unlock

**Spans domains**: any → 06-account-and-growth → origin
**Touches screens**: WF-0XX (any locked surface: WF-011 drills, WF-016/017/018, WF-022, WF-015) → WF-023 → WF-0XX unlocked
**User goal**: User hits a Plus gate, understands price, buys or declines with silence honored

**Trigger**: Locked tap outside the 14-day silence window

**Success path**:
1. Locked tap → WF-023 modal, price-first (origin kept)
2. Plan select → Subscribe → premium under 5 seconds → modal closes → origin unlocked
3. Restore path recovers on new device
4. Close/cancel → origin + 14-day global silence

**Alternative paths**:
- Products fetch fails → cached stale prices + retry ([Recovery §5.2 Retry button] + `_app-wide-patterns.md §2.1`)
- Payment fails → store-verified inline retry, origin preserved ([Alert §1.1] + `_app-wide-patterns.md §10`)
- Offline → buy disabled with notice, Close live ([Banner §2.5])
- Report share-to-files routes to FR-024 export via system sheet (no app screen change)

```mermaid
flowchart TD
    A[WF-0XX Locked tap] -->|outside silence| B[WF-023 Price-first]
    B -->|select + Subscribe| C[Premium + origin unlock]
    B -->|Restore| D[Recovered + close]
    B -->|Close or cancel| E[Origin + 14-day silence]
    B -->|payment fails| F[Inline retry]
    F -->|success| C
    B -->|offline| G[Buy disabled, Close live]
    style A fill:#87CEEB
    style B fill:#FFE4B5
    style C fill:#90EE90
    style D fill:#90EE90
    style E fill:#90EE90
    style F fill:#FFB6C1
    style G fill:#FFE4B5
```

**Domain references**:
- Every domain's §D/§E locked-route rows reference `§Journey-004`
- `ux-flows/06-account-and-growth.md` §B.2 (Flow-030 + Flow-033) + §F.2 + §G.1
- `PRD.md §5` (UC-023, AC-023.1→023.3) — purchase contract

---

## Journey-005: Nudge and Deep Link to Check-In

**Spans domains**: system → 01-check-in-and-logging → 05-engagement-and-habit
**Touches screens**: (notification / widget) → WF-002 → WF-003… (+ WF-020 config, WF-021 rescue link)
**User goal**: An outside nudge converts into a logged day without friction or nagging

**Trigger**: 20:00 reminder (unlogged day only), widget tap, streak-rescue link

**Success path**:
1. Reminder fires within 5 minutes (suppressed silently when logged; max 1/day)
2. Tap → WF-002 with CTA focused, or straight to WF-003 via widget check-in link
3. Normal Journey-002 loop completes the day
4. Broken-streak rescue → WF-021 kind note → WF-002

**Alternative paths**:
- Logged day → no notification at all (silence by design, no cancellation UI)
- Permission denied → Settings-app path; schedule stays editable ([Recovery §5.5 Soft block] + `_app-wide-patterns.md §1.4`)
- Widget tap on logged day → WF-002 review state, never a duplicate sheet
- Quiet day → no scheduling for that weekday

```mermaid
flowchart TD
    A[Reminder or widget or rescue] -->|unlogged| B[WF-002 CTA focused]
    A -->|widget check-in link| C[WF-003 Direct]
    A -->|logged day| D[Silent, no notification]
    B -->|Start| E[Journey-002 loop]
    B -->|rescue context| F[WF-021 Kind note first]
    F --> B
    style A fill:#87CEEB
    style B fill:#87CEEB
    style C fill:#87CEEB
    style D fill:#D3D3D3
    style E fill:#90EE90
    style F fill:#FFE4B5
```

**Domain references**:
- `ux-flows/05-engagement-and-habit.md` §B (Flow-024 + Flow-027, Flow-025) + §E.1/§E.2
- `ux-flows/01-check-in-and-logging.md` §D.2/§D.3 + §B (Flow-001 entry variants)
- `PRD.md §5` (UC-019, UC-020, AC-019.1/019.2) — nudge contract

---

## How to add a new cross-cutting journey

When you discover a journey that spans 2+ domains:

1. Add a new `## Journey-XXX: [Name]` section here
2. List spans, screens, success path, alternative paths, Mermaid diagram
3. Update each affected per-domain file's §D or §E to reference this Journey-XXX
4. Do NOT duplicate the diagram in per-domain files — only reference by Journey ID

---

**File Version**: 1.0
**Last Updated**: 2026-10-04
**Maintainer**: `project-docs-flows` agent (with Designer review)

---

## Checklist

> Self-verify AFTER populating all journeys. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Per-Journey Structure (every Journey-XXX)
- [x] **[REQUIRED]** Spans domains (≥ 2 domains specified) (§Per-Journey Structure)
- [x] **[REQUIRED]** Touches screens (specific WF-XXX list) (§Per-Journey Structure)
- [x] **[REQUIRED]** No sample-app residue — every Journey uses project-allocated WF/GF/UC IDs, never illustrative splash/login/cart-style sample IDs (§Per-Journey Structure)
- [x] **[REQUIRED]** User goal stated (§Per-Journey Structure)
- [x] **[REQUIRED]** Trigger condition stated (§Per-Journey Structure)
- [x] **[REQUIRED]** Success path (numbered steps with transitions) (§Per-Journey Structure)
- [x] **[REQUIRED]** Alternative paths (with reaction citations to `_app-wide-patterns.md` or `_actions-catalog.md`) (§Per-Journey Structure)
- [x] **[REQUIRED]** Mermaid diagram with `flowchart TD` or `flowchart LR` header (§Per-Journey Structure)
- [x] **[REQUIRED]** Mermaid color coding uses ONLY canonical hex (§Per-Journey Structure):
  - `#90EE90` (green/success), `#FFB6C1` (red/error), `#87CEEB` (blue/normal)
  - `#FFE4B5` (yellow/warning), `#DDA0DD` (purple/cross-domain), `#D3D3D3` (gray/disabled)
- [x] **[REQUIRED]** Domain references section cites specific per-domain file paths + section names (§Per-Journey Structure)

#### Cross-Domain Dedup (critical — most important)
- [x] **[REQUIRED]** NO multi-domain journey appears in any `ux-flows/0N-*.md §B` file (§Dedup)
- [x] **[REQUIRED]** Every multi-domain journey lives ONLY in this file (§Dedup)
- [x] **[REQUIRED]** Per-domain `§D Cross-Domain Flows IN` references Journey IDs by `§Journey-XXX` format (§Dedup)
- [x] **[REQUIRED]** Per-domain `§E Cross-Domain Flows OUT` references Journey IDs by `§Journey-XXX` format (§Dedup)
- [x] **[REQUIRED]** Verify manually: scan all per-domain §B Mermaid diagrams for any with ≥ 2 slug prefixes (§Dedup)

#### Journey Coverage (verify with grep)
- [x] **[REQUIRED]** Total journeys: 5 (§Coverage)
- [x] **[REQUIRED]** Every per-domain file has ≥ 1 reference to a Journey-XXX in this file (§Coverage)
- [x] **[REQUIRED]** Critical journeys included: purchase → Journey-004; notification deep link → Journey-005; search-driven → Journey-003 legs; auth recovery (401) → N/A with reason (no mandatory auth, no 401 surface) (§Coverage)

#### Screen References
- [x] **[REQUIRED]** Every WF-XXX referenced in journeys exists in `wireframes/0N-*.md §B` (§Screen References)
- [x] **[REQUIRED]** No phantom screen IDs (every WF-XXX is real) (§Screen References)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** High-Level Journeys count matches project size: Small 2-3 / Medium 3-5 / Large 5+ (5 present)
- [x] **[OPTIONAL]** Domain references section cites actual per-domain file paths
- [x] **[OPTIONAL]** References match the actual section structure of per-domain files

### Cross-Document
- [x] **[REQUIRED]** Per-domain files correctly cross-reference Journey IDs (§Cross-Document)
- [ ] **[REQUIRED]** Roadmap (Step 8) will reference Journey-XXX in spec Covers field — leave UNCHECKED until Step 8 Roadmap is approved; ticking it now fails this checklist (§Cross-Document)
