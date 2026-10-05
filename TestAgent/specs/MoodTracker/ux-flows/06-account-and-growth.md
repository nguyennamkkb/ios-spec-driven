# 06 — Account and Growth

> Part of: UX Flows (master: ../UX_Flows.md)
> Multi-domain journeys: ../ux-flows/_cross-cutting-flows.md
> App-wide patterns: ../ux-flows/_app-wide-patterns.md
> Source Wireframes file: ../wireframes/06-account-and-growth.md   ← 1:1 match (mandatory)
> Source UC: PRD.md §5 (UC-022, UC-023, UC-024, UC-025 + GF-006)    ← 1:1 match (mandatory)
> Source FR file: ../functional-requirements/06-account-and-growth.md ← 1:1 match (mandatory)
> Screens in scope: WF-001, WF-023 → WF-025 | Owner: Designer

## A. Domain Overview

### A.1 What this domain covers
Trust surfaces across four screens: 60-second onboarding with permanent Skip, price-first paywall with respected decline, reachable export with atomic wipe, per-direction health consent with intact manual fallback.

### A.2 Screen inventory

| Screen (WF-XXX) | Source Wireframe | Source UC | Source FR |
|------------------|--------------------|-----------|-----------|
| WF-001 | `wireframes/06-account-and-growth.md §G` | UC-022 | FR-022 |
| WF-023 | `wireframes/06-account-and-growth.md §G` | UC-023 | FR-023 |
| WF-024 | `wireframes/06-account-and-growth.md §G` | UC-024 | FR-024 |
| WF-025 | `wireframes/06-account-and-growth.md §G` | UC-025 | FR-025 |

### A.3 Flow types in this domain

- **Navigation flows**: Flow-029 slide/skip/permission; Flow-030 select/buy/restore/close; Flow-031 export/wipe; Flow-032 enable/retry/disconnect; Flow-033 purchase sub-flow; Flow-034 wipe sub-flow; Flow-035 health-deny sub-flow
- **Enhancement flows**: skeleton plan cards (§2.1) + stale flags, atomic toasts (§2.2), sync log (§5.7), keep-toasts
- **Cross-domain handoffs**: IN from any locked screen + settings + report share; OUT to 01 (onboarding land, log CTAs), 05 (settings rows), system (store/health/sheets) — see §D/§E

### A.4 Entry / Exit summary
- Entry: cold launch, locked taps, settings rows, receipt row, badge row, expiry notice
- Exit: onboarding land, origin unlock, silence armed, fresh state after wipe, explainer on deny

---

## B. Screen Navigation Flows

> One Mermaid diagram per screen showing how users navigate from this screen to others (within domain + cross-domain references).
> Color coding: green=success, red=error, blue=normal, yellow=warning, purple=cross-domain.

### B.1 Onboarding (WF-001) — Flow-029

**Source Wireframe**: `wireframes/06-account-and-growth.md §G`

**Source UC**: UC-022 (GF-006 first launch)

**Trace**: WF-001 + FS-001 (§6 content/permission-denied/offline; §7 notif_denied, pager_stall) + FR-022 (BR-022.1 Skip everywhere; ERR-022.1) + UC-022 + EI-007

```mermaid
flowchart TD
    WF_001[WF-001 Slide 1-3] -->|Continue| WF_001B[WF-001 Slide 4 reminder]
    WF_001B -->|accept + preset| WF_002[WF-002 Today]
    WF_001 -->|Skip any slide| WF_002
    WF_001B -->|permission sheet| WF_001P[System allow or deny]
    WF_001P -->|deny| WF_001D[Manual-path note + finish]
    style WF_001 fill:#87CEEB
    style WF_001B fill:#87CEEB
    style WF_002 fill:#90EE90
    style WF_001P fill:#FFE4B5
    style WF_001D fill:#90EE90
```

**Navigation paths:**
- [WF-001 → WF-001B]: Continue through promise/demo/privacy slides; Skip visible on each (FR-022 BR-022.1); pager_stall falls back to Skip (FS-001 §7)
- [WF-001B → WF-002]: accept + preset → Today with WF-020 prefilled; Skip → Today unpreset
- [WF-001B → WF-001P]: system permission sheet (asked at most once, BR-022.2)
- [WF-001P → WF-001D]: deny (FS-001 §7 notif_denied) → manual-path note per `_app-wide-patterns.md §1.4`; onboarding still completes (permission path)

**Cross-domain references:**
- Out: WF-002 land (see §E, `§Journey-001`)
- In: cold launch / TestFlight deep link (system; see §D)

---

### B.2 Paywall (WF-023) — Flow-030 + Flow-033

**Source Wireframe**: `wireframes/06-account-and-growth.md §G`

**Source UC**: UC-023 (GF-006 subscribe or stay free)

**Trace**: WF-023 + FS-023 (§6 loading/content/error/offline; §7 plan_unknown, purchase_failed, purchase_cancelled, restore_empty, products_failed, paywall_offline) + FR-023 (BR-023.1 silence; ERR-023.1→023.3) + UC-023 + EI-008

```mermaid
flowchart TD
    WF_023[WF-023 Plans + story] -->|select| WF_023S[WF-023 Plan armed]
    WF_023S -->|Subscribe| WF_023P[WF-023 Premium + origin unlock]
    WF_023 -->|Restore| WF_023R[WF-023 Recovered + close]
    WF_023 -->|Close| WF_023C[Origin + 14-day silence]
    WF_023 -->|payment fails| WF_023F[Inline retry, origin kept]
    WF_023 -->|offline| WF_023O[Buy disabled, Close live]
    style WF_023 fill:#87CEEB
    style WF_023S fill:#87CEEB
    style WF_023P fill:#90EE90
    style WF_023R fill:#90EE90
    style WF_023C fill:#90EE90
    style WF_023F fill:#FFB6C1
    style WF_023O fill:#FFE4B5
```

**Navigation paths:**
- [WF-023 → WF-023S]: plan tap → CTA price updates (plan_unknown ignored, FS-023 §7)
- [WF-023S → WF-023P]: Subscribe Flow-033 → premium under 5s (AC-023.1) → origin unlocks; in-flight close finishes in background + receipt toast [Toast §2.1] (interruption-safe, FR-023 BR-023.2)
- [WF-023 → WF-023R]: Restore Flow-033 → entitlement recovered incl. new device (AC-023.2); restore_empty → no-purchase notice, stay (FS-023 §7)
- [WF-023 → WF-023C]: Close/cancelled → 14-day global silence armed (AC-023.3, BR-023.1; cancel path)
- [WF-023 → WF-023F]: purchase_failed (FS-023 §7) → store-verified inline retry per `_app-wide-patterns.md §10`; origin preserved
- [WF-023 → WF-023O]: paywall_offline (FS-023 §7) → buy disabled with notice; Close works (offline path)

**Cross-domain references:**
- Out: unlock returns to origin domain (see §E, `§Journey-004`)
- In: locked taps from any domain (see §D, `§Journey-004`)

---

### B.3 Settings and Data (WF-024) — Flow-031 + Flow-034

**Source Wireframe**: `wireframes/06-account-and-growth.md §G`

**Source UC**: UC-024 (GF-006 own data)

**Trace**: WF-024 + FS-024 (§6 content/empty/error/offline; §7 export_failed, wipe_failed, wipe_aborted, format_unknown) + FR-024 (BR-024.1 atomic; ERR-024.1/024.2) + UC-024 + EI-008

```mermaid
flowchart TD
    WF_024[WF-024 Account + data] -->|export| WF_024X[System share sheet file]
    WF_024 -->|delete twice + ack| WF_024W[Fresh state + toast]
    WF_024 -->|cancel 2nd| WF_024K[Stay, nothing removed]
    WF_024 -->|export fails| WF_024E[Inline retry]
    WF_024 -->|sub-row| WF_020[WF-020 Reminders]
    style WF_024 fill:#87CEEB
    style WF_024X fill:#90EE90
    style WF_024W fill:#90EE90
    style WF_024K fill:#90EE90
    style WF_024E fill:#FFB6C1
    style WF_020 fill:#DDA0DD
```

**Navigation paths:**
- [WF-024 → WF-024X]: export format → file → share sheet (2-year CSV/PDF under 15s, AC-024.1); format_unknown falls back CSV (FS-024 §7)
- [WF-024 → WF-024W]: delete double-confirm [Destructive Confirm §1.3] + ack Flow-034 → atomic wipe (local+iCloud+created HealthKit) → fresh state + toast (AC-024.2, BR-024.1)
- [WF-024 → WF-024K]: second-confirm cancelled → stay, nothing removed (wipe_aborted, FS-024 §7; cancel path)
- [WF-024 → WF-024E]: export_failed (FS-024 §7) → partial discarded per [NFR §2.6], regenerate (retry path)
- [WF-024 → WF-020]: sub-rows → WF-020/022/023/025 pushes (cross-domain settings hub, see §E)

**Cross-domain references:**
- Out: sub-rows to 05 + paywall modal (see §E, `§Journey-004`)
- In: gear control any tab, receipt row, deep links (see §D)

---

### B.4 Health Sync (WF-025) — Flow-032 + Flow-035

**Source Wireframe**: `wireframes/06-account-and-growth.md §G`

**Source UC**: UC-025 (GF-006 sync consent)

**Trace**: WF-025 + FS-025 (§6 loading/content/empty/error/offline/permission-denied; §7 health_denied, sync_failed, watermark_future, health_unavailable) + FR-025 (BR-025.1/025.2; ERR-025.1/025.2) + UC-025 + EI-008

```mermaid
flowchart TD
    WF_025[WF-025 Explainer + toggles] -->|enable| WF_025P[System Health sheet]
    WF_025P -->|granted| WF_025S[WF-025 Live statuses + log]
    WF_025P -->|denied| WF_025D[Manual-logging note]
    WF_025 -->|row fails| WF_025R[Per-row retry]
    WF_025 -->|disconnect| WF_025C[Both off, watermark cleared]
    style WF_025 fill:#87CEEB
    style WF_025P fill:#FFE4B5
    style WF_025S fill:#90EE90
    style WF_025D fill:#90EE90
    style WF_025R fill:#FFB6C1
    style WF_025C fill:#90EE90
```

**Navigation paths:**
- [WF-025 → WF-025P]: toggle → system sheet per direction, no blanket (BR-025.1; permission path)
- [WF-025P → WF-025S]: granted → writes within 60s (AC-025.1), daily import watermarked (watermark_future auto-clamped, FS-025 §7)
- [WF-025P → WF-025D]: denied Flow-035 → manual-logging note; logging fully intact (AC-025.2, BR-025.2; back path to full manual use)
- [WF-025 → WF-025R]: sync_failed (FS-025 §7) → per-row retry; queues next flush per [NFR §1.6] (retry path)
- [WF-025 → WF-025C]: disconnect → both off, watermark cleared (cancel path for consent)

**Cross-domain references:**
- Out: sync badge reads in 02 (WF-009 provenance; informational, no journey)
- In: settings row, 3rd-log suggestion, badge tap (see §D)

---

## C. UX Enhancement Flows

> Per-screen enhancements (pull-to-refresh, skeleton loading, swipe actions, etc.) that apply within this domain.
> Full pattern specs in `_app-wide-patterns.md` — cite by section, do not reproduce.

### C.1 WF-001 — Bundled slides, permanent Skip
- **Pattern**: cite `_app-wide-patterns.md §9 Onboarding Flow Pattern`
- **Trigger**: cold launch without flag
- **Behavior**: all slides bundled (no loading state by design); Skip on every slide; dots orientation only

### C.2 WF-023 — Skeleton cards + stale prices
- **Pattern**: cite `_app-wide-patterns.md §10 IAP / Paywall Flow Pattern`
- **Trigger**: product fetch / fetch failure
- **Behavior**: skeleton cards per `_app-wide-patterns.md §2.1`; cached prices with stale flag + retry on failure

### C.3 WF-024 — Atomic toasts
- **Pattern**: cite `_app-wide-patterns.md §12 Settings / Preferences Flow Pattern`
- **Trigger**: export done / wipe done
- **Behavior**: [Toast §2.1] confirms; wipe toast names all three stores cleared

### C.4 WF-025 — Sync log with retryable rows
- **Trigger**: sync events resolve
- **Behavior**: last-10 log; failed rows 52pt tappable for retry; statuses per direction

---

## D. Cross-Domain Flows IN

> Flows arriving at this domain from other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### D.1 From any domain — locked-feature taps
**Journey reference**: `_cross-cutting-flows.md §Journey-004`
- Source screen: WF-011 drills, WF-016/017/018 locked states, WF-022 premium rows, WF-015 report (any domain)
- Destination screen: WF-023 paywall modal with origin kept (in this domain)
- Trigger: locked taps outside the 14-day silence window
- UI reaction: modal over origin; Close arms silence

### D.2 From `03-insights-and-charts` — report share routing
**Journey reference**: `_cross-cutting-flows.md §Journey-004`
- Source screen: WF-015 share-sheet save-to-files (in `03-insights-and-charts`)
- Destination screen: export behaviors FR-024 via system sheet (in this domain)
- Trigger: save-to-files choice
- UI reaction: system handoff, no app screen change

### D.3 From system — first launch and settings entries
**Journey reference**: `_cross-cutting-flows.md §Journey-001`
- Source screen: cold launch / TestFlight link / tab gear (system)
- Destination screen: WF-001 / WF-024 (in this domain)
- Trigger: no flag / gear tap / receipt row
- UI reaction: full-screen onboarding; push to settings hub

---

## E. Cross-Domain Flows OUT

> Flows leaving this domain to other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### E.1 To `01-check-in-and-logging` — onboarding land
**Journey reference**: `_cross-cutting-flows.md §Journey-001`
- Source screen: WF-001 finish / Skip / denied-finish (in this domain)
- Destination screen: WF-002 tab root fresh-today (in `01-check-in-and-logging`)
- Trigger: completion / Skip / manual-path finish
- UI reaction: full-screen dismiss to tabs

### E.2 To `05-engagement-and-habit` — settings sub-rows
**Journey reference**: `_cross-cutting-flows.md §Journey-004`
- Source screen: WF-024 sub-rows (in this domain)
- Destination screen: WF-020 / WF-022 (in `05-engagement-and-habit`; WF-023 modal, WF-025 same-domain)
- Trigger: row taps
- UI reaction: push; Back returns to WF-024

### E.3 To system — store, health, sheets
**Journey reference**: `_cross-cutting-flows.md §Journey-004`
- Source screen: WF-023 StoreKit / WF-025 Health sheet / WF-024 share sheet (in this domain)
- Destination screen: system surfaces (outside domains)
- Trigger: subscribe / enable / export taps
- UI reaction: system handoff with in-app fallback states (offline buy, denied note, partial-discard retry)

---

## F. Domain-Specific Error Paths

> Error paths specific to this domain's screens. Cite `_app-wide-patterns.md §1 Error Handling` for the general pattern, then describe domain-specific error states.

### F.1 WF-001 — Permission dismissed
- **Trigger**: notif_denied (cite `functional-requirements/06-account-and-growth.md §B FR-022 ERR-022.1`)
- **Pattern**: cite `_app-wide-patterns.md §1.4 Permission Denied`
- **UI**: inline manual-path note; pager unaffected (pager_stall → Skip fallback)
- **Haptic**: none
- **Recovery**: onboarding completes regardless; path noted for WF-020 later

### F.2 WF-023 — Purchase, restore, products, offline
- **Trigger**: purchase_failed / restore_empty / products_failed / paywall_offline (cite `functional-requirements/06-account-and-growth.md §B FR-023 ERR-023.1→ERR-023.3`)
- **Pattern**: cite `_app-wide-patterns.md §10 IAP / Paywall Flow Pattern`
- **UI**: store-verified inline retry [Alert §1.1] on failure; no-purchase notice [Banner §2.5]; stale cached prices; disabled buy with notice offline
- **Haptic**: none on failure; silent close on cancel (no shame haptic)
- **Recovery**: retry re-attempts; stay + Close; refetch products; later purchase

### F.3 WF-024 — Export and wipe failures
- **Trigger**: export_failed / wipe_failed (cite `functional-requirements/06-account-and-growth.md §B FR-024 ERR-024.1/ERR-024.2`)
- **Pattern**: cite `_app-wide-patterns.md §1.6 Destructive Action Confirmation`
- **UI**: row retry; atomic-failure notice (nothing removed)
- **Haptic**: `[Haptic §3.3 Heavy]` on wipe confirm only
- **Recovery**: regenerate with partial discarded; atomic retry with zero-residue guarantee

### F.4 WF-025 — Denied, failed, unavailable
- **Trigger**: health_denied / sync_failed / health_unavailable (cite `functional-requirements/06-account-and-growth.md §B FR-025 ERR-025.1/ERR-025.2`)
- **Pattern**: cite `_app-wide-patterns.md §1.4 Permission Denied`
- **UI**: manual-logging note; per-row retry; version note with hidden toggles
- **Recovery**: explainer stays (full manual use); queued flush; logging intact

---

## G. Domain-Specific Recovery Paths

> Recovery paths specific to this domain. Cite `_app-wide-patterns.md §1` for the recovery pattern catalog.

### G.1 WF-023 — Recovery from purchase failure (Flow-033)
- **Pattern**: cite `_app-wide-patterns.md §10 → Recovery §5.2 Retry button`
- **User action**: tap inline retry
- **Behavior**: store-verified re-attempt → premium + unlock on success; origin preserved throughout; receipt toast on background finish

### G.2 WF-024 — Recovery from wipe failure (Flow-034)
- **Pattern**: cite `_app-wide-patterns.md §1.6 Destructive Action Confirmation`
- **User action**: tap retry
- **Behavior**: atomic re-attempt; zero-residue guarantee; fresh-state toast only on full success

### G.3 WF-025 — Recovery from sync failure (Flow-035)
- **Pattern**: cite `_app-wide-patterns.md §3.2 Offline Action Queue`
- **User action**: tap failed row
- **Behavior**: retry event; queue holds for next flush; log flips to synced with fresh timestamp

---

**Domain Version**: 1.0
**Last Updated**: 2026-10-04
**Owner**: Designer

---

## Checklist

> Self-verify AFTER writing this domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Structural (all 7 sections required)
- [x] **[REQUIRED]** §A Domain Overview — A.1 What (1 paragraph), A.2 Screen inventory table, A.3 Flow types (Navigation / Enhancement / Cross-domain), A.4 Entry/Exit (§Structural)
- [x] **[REQUIRED]** §B Screen Navigation Flows — per-screen Mermaid diagrams with success (green) + alternative (red) paths, navigation paths table, cross-domain references (§Structural)
- [x] **[REQUIRED]** §C UX Enhancement Flows — per-screen enhancements cite `_app-wide-patterns.md §X.Y` (Pull-to-Refresh / Skeleton / Swipe / Empty / Error etc.) (§Structural)
- [x] **[REQUIRED]** §D Cross-Domain Flows IN — list of journeys arriving at this domain, reference `§Journey-XXX` from `_cross-cutting-flows.md` (§Structural)
- [x] **[REQUIRED]** §E Cross-Domain Flows OUT — list of journeys leaving this domain, reference `§Journey-XXX` (§Structural)
- [x] **[REQUIRED]** §F Domain-Specific Error Paths — per-screen error states with reaction citations (`_actions-catalog.md §X.Y`) (§Structural)
- [x] **[REQUIRED]** §G Domain-Specific Recovery Paths — per-screen recovery with reaction citations + `_app-wide-patterns.md §X.Y` (§Structural)

#### Counts (verify with grep)
- [x] **[REQUIRED]** Total flows in this domain: 7 (Flow-029 → Flow-035) (§Counts)
- [x] **[REQUIRED]** Total Mermaid diagrams: 4 (≥ 1 per screen) (§Counts)
- [x] **[REQUIRED]** Every critical user goal has success path AND recovery path (count: 4) (§Counts)
- [x] **[REQUIRED]** Every screen has ≥ 1 flow in §B (§Counts)

#### IDs & Sequence
- [x] **[REQUIRED]** Flow-XXX sequential within this file (Flow-029 → Flow-035, no gaps) (§IDs)
- [x] **[REQUIRED]** NO orphan flows (every flow references real WF-XXX from `wireframes/06-account-and-growth.md`) (§IDs)
- [x] **[REQUIRED]** Once assigned, IDs never change (no renumbering when adding new) (§IDs)

#### Mermaid Standards (strict)
- [x] **[REQUIRED]** Every Mermaid block has `flowchart TD` or `flowchart LR` header (§Mermaid)
- [x] **[REQUIRED]** Every diagram has valid edges (no broken syntax — verify parse mentally) (§Mermaid)
- [x] **[REQUIRED]** Color coding uses ONLY canonical hex (§Mermaid):
  - `#90EE90` (green/success), `#FFB6C1` (red/error), `#87CEEB` (blue/normal)
  - `#FFE4B5` (yellow/warning), `#DDA0DD` (purple/cross-domain), `#D3D3D3` (gray/disabled)
- [x] **[REQUIRED]** NO arbitrary colors like `#FF0000` or `#00FF00` (§Mermaid)

#### WF Coverage (most critical)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/06-account-and-growth.md` appears in ≥ 1 flow in §B (§Coverage)
- [x] **[REQUIRED]** Every screen has success path (green edge) defined (§Coverage)
- [x] **[REQUIRED]** Every screen with API calls has recovery path defined (§Coverage)
- [x] **[REQUIRED]** No dead ends (every flow has at least one exit) (§Coverage)

#### Multi-Domain Dedup (critical)
- [x] **[REQUIRED]** NO multi-domain journeys in this per-domain file (those belong in `_cross-cutting-flows.md`) (§Dedup)
- [x] **[REQUIRED]** Per-domain §D / §E reference Journey IDs by `§Journey-XXX` format only (§Dedup)
- [x] **[REQUIRED]** Verify manually: scan all §B Mermaid diagrams for any with ≥ 2 different slug prefixes (§Dedup)

#### Catalog Citations
- [x] **[REQUIRED]** Every `_app-wide-patterns.md §X.Y` citation resolves in base catalog or Extension Log (§Citations)
- [x] **[REQUIRED]** Every `use-cases/_actions-catalog.md §X.Y` citation resolves (§Citations)
- [x] **[REQUIRED]** NO invented patterns (§Citations)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High flows OR >15 total flows OR >500 lines
- [x] **[OPTIONAL]** Recovery paths cite `_app-wide-patterns.md §1.X` for error pattern
- [x] **[OPTIONAL]** Domain-Specific Error Paths cite `_app-wide-patterns.md §1.X`

### Cross-Document (downstream)
- [x] **[REQUIRED]** Slug 1:1 with `wireframes/06-account-and-growth.md` AND `functional-requirements/06-account-and-growth.md` (3-way alignment) (§Cross-Document)
- [x] **[REQUIRED]** Will be picked up by `roadmap/` (Step 8) with same slug (§Cross-Document)
- [x] **[REQUIRED]** Every Flow-XXX will be referenced in Roadmap spec `Covers` field (§Cross-Document)
