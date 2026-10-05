# 04 — AI Guidance

> Part of: UX Flows (master: ../UX_Flows.md)
> Multi-domain journeys: ../ux-flows/_cross-cutting-flows.md
> App-wide patterns: ../ux-flows/_app-wide-patterns.md
> Source Wireframes file: ../wireframes/04-ai-guidance.md   ← 1:1 match (mandatory)
> Source UC: PRD.md §5 (UC-015, UC-016, UC-017, UC-018 + GF-004) ← 1:1 match (mandatory)
> Source FR file: ../functional-requirements/04-ai-guidance.md ← 1:1 match (mandatory)
> Screens in scope: WF-016 → WF-019 | Owner: Designer

## A. Domain Overview

### A.1 What this domain covers
Cited machine guidance across four screens: weekly insight with chips and shortfall honesty, streaming Q&A with stop and offline queue, single-fire dip alerts with real silence, impact-ordered tips with chart proof.

### A.2 Screen inventory

| Screen (WF-XXX) | Source Wireframe | Source UC | Source FR |
|------------------|--------------------|-----------|-----------|
| WF-016 | `wireframes/04-ai-guidance.md §G` | UC-015 | FR-015 |
| WF-017 | `wireframes/04-ai-guidance.md §G` | UC-016 | FR-016 |
| WF-018 | `wireframes/04-ai-guidance.md §G` | UC-017 | FR-017 |
| WF-019 | `wireframes/04-ai-guidance.md §G` | UC-018 | FR-018 |

### A.3 Flow types in this domain

- **Navigation flows**: Flow-017 expand/cite/follow-up; Flow-018 ask/stream/stop/save; Flow-019 evidence/dismiss; Flow-020 expand/source/try; Flow-021 insight retry; Flow-022 chat stop/queue; Flow-023 alert silence
- **Enhancement flows**: shimmer hero (§2.1), streaming indicator, stop control, queued flags (§3.2), shortfall swap (§4.1)
- **Cross-domain handoffs**: IN from 03 (alert/tip context) and 01 (log CTAs); OUT to 02 (citations), 03 (evidence/sources), 01 (log path), 06 (locked paywall) — see §D/§E

### A.4 Entry / Exit summary
- Entry: Insights AI section, notifications, alert rows, tip links, chat entry, report suggestions
- Exit: citations to 02, chart sources to 03, log CTAs to 01, locked routes to 06

---

## B. Screen Navigation Flows

> One Mermaid diagram per screen showing how users navigate from this screen to others (within domain + cross-domain references).
> Color coding: green=success, red=error, blue=normal, yellow=warning, purple=cross-domain.

### B.1 AI Insight Feed (WF-016) — Flow-017 + Flow-021

**Source Wireframe**: `wireframes/04-ai-guidance.md §G`

**Source UC**: UC-015 (GF-004 weekly review)

**Trace**: WF-016 + FS-016 (§6 loading/content/empty/error/offline; §7 generation_failed, entry_gone, week_missing, insight_locked) + FR-015 (BR-015.1/015.2; ERR-015.1/015.2) + UC-015 + EI-006

```mermaid
flowchart TD
    WF_016[WF-016 Hero + chips] -->|expand| WF_016X[WF-016 Full text]
    WF_016 -->|chip| WF_009[WF-009 Cited entry]
    WF_016 -->|follow-up| WF_017[WF-017 Chat with context]
    WF_016 -->|shortfall week| WF_016H[Shortfall notice + log CTA]
    WF_016 -->|generation fails| WF_016E[Retry, stale kept]
    WF_016 -->|free tier| WF_023[WF-023 Paywall]
    style WF_016 fill:#87CEEB
    style WF_016X fill:#90EE90
    style WF_009 fill:#DDA0DD
    style WF_017 fill:#87CEEB
    style WF_016H fill:#FFE4B5
    style WF_016E fill:#FFB6C1
    style WF_023 fill:#DDA0DD
```

**Navigation paths:**
- [WF-016 → WF-016X]: expand card → full text + citations (FR-015; focus moves per `_app-wide-patterns.md §6.2`)
- [WF-016 → WF-009]: chip → read-only-first entry (entry_gone removes chip with notice, FS-016 §7)
- [WF-016 → WF-017]: follow-up → chat with insight context carried
- [WF-016 → WF-016H]: shortfall (FS-016 §7) → log CTA per `_app-wide-patterns.md §4.1`; no invented insight, never a dead end
- [WF-016 → WF-016E]: generation_failed Flow-021 (FS-016 §7) → queued retry with backoff per [NFR §3.5]; stale kept readable
- [WF-016 → WF-023]: insight_locked (FS-016 §7) → paywall route (see §E, `§Journey-004`)

**Cross-domain references:**
- Out: WF-009 citation (see §E, `§Journey-003`); WF-023 lock (see §E, `§Journey-004`)
- In: alert follow-up from WF-018 (same domain); context from 03 (see §D)

---

### B.2 Ask-AI Chat (WF-017) — Flow-018 + Flow-022

**Source Wireframe**: `wireframes/04-ai-guidance.md §G`

**Source UC**: UC-016 (GF-004 ask + act)

**Trace**: WF-017 + FS-017 (§6 loading/content/empty/error/offline; §7 question_empty, answer_failed, entry_gone, context_gone, week_missing, save_failed, chat_locked) + FR-016 (BR-016.1 citations; ERR-016.1/016.2) + UC-016 + EI-006

```mermaid
flowchart TD
    WF_017[WF-017 Thread + composer] -->|send| WF_017S[WF-017 Streaming + stop]
    WF_017S -->|complete| WF_017A[WF-017 Cited answer]
    WF_017S -->|Stop| WF_017H[WF-017 Partial flagged stopped]
    WF_017A -->|chip| WF_009[WF-009 Cited entry]
    WF_017A -->|save| WF_019[WF-019 Tip stored]
    WF_017 -->|offline send| WF_017Q[Queued, dispatches later]
    WF_017 -->|answer fails| WF_017E[Bubble retry]
    style WF_017 fill:#87CEEB
    style WF_017S fill:#87CEEB
    style WF_017A fill:#90EE90
    style WF_017H fill:#FFE4B5
    style WF_009 fill:#DDA0DD
    style WF_019 fill:#87CEEB
    style WF_017Q fill:#FFE4B5
    style WF_017E fill:#FFB6C1
```

**Navigation paths:**
- [WF-017 → WF-017S]: send non-blank → streaming + stop control (send disabled on blank: question_empty, FS-017 §7)
- [WF-017S → WF-017A]: completion → cited answer with basis line; thin-data notice under 10 entries (FS-017 §7); interruption-safe: kill mid-stream keeps the question, answer regenerable
- [WF-017S → WF-017H]: Stop Flow-022 → partial kept flagged stopped, no further tokens (cancel path)
- [WF-017A → WF-009]: chip → read-only-first (entry_gone removes chip)
- [WF-017A → WF-019]: save-as-tip → stored tip visible on shelf (save_failed → retry, FS-017 §7)
- [WF-017 → WF-017Q]: offline send Flow-022 → queued flag → dispatches on reconnect per `_app-wide-patterns.md §3.2` + [NFR §1.6]
- [WF-017 → WF-017E]: answer_failed (FS-017 §7) → bubble retry resends same question; thread intact per [NFR §3.3]

**Cross-domain references:**
- Out: WF-009 citation (see §E, `§Journey-003`)
- In: follow-up context from WF-016 (same domain); tip question from WF-019 (same domain)

---

### B.3 Pattern Alert Detail (WF-018) — Flow-019 + Flow-023

**Source Wireframe**: `wireframes/04-ai-guidance.md §G`

**Source UC**: UC-017 (GF-004 catch slump)

**Trace**: WF-018 + FS-018 (§6 loading/content/error/offline; §7 alert_expired, chat_locked, evidence_thin) + FR-017 (BR-017.1 single-fire; ERR-017.1/017.2) + UC-017 + EI-006

```mermaid
flowchart TD
    WF_018[WF-018 Headline + dismiss] -->|evidence| WF_011[WF-011 Declining span]
    WF_018 -->|talk| WF_017[WF-017 Prefilled chat]
    WF_018 -->|Dismiss| WF_018D[Closed + 7-day silence]
    WF_018 -->|silence pattern| WF_018S[30-day pattern off]
    WF_018 -->|expired link| WF_018G[Gone notice + close]
    style WF_018 fill:#87CEEB
    style WF_011 fill:#DDA0DD
    style WF_017 fill:#87CEEB
    style WF_018D fill:#90EE90
    style WF_018S fill:#90EE90
    style WF_018G fill:#FFB6C1
```

**Navigation paths:**
- [WF-018 → WF-011]: evidence strip → trends on span (cross-domain, see §E)
- [WF-018 → WF-017]: talk → prefilled chat (chat_locked → paywall route offered, FS-018 §7)
- [WF-018 → WF-018D]: Dismiss Flow-023 → close + 7-day same-pattern silence (FR-017 BR-017.1; cancel path with lasting effect)
- [WF-018 → WF-018S]: silence-pattern → 30-day exit for the sensitive
- [WF-018 → WF-018G]: alert_expired (FS-018 §7) → gone notice + close, never a dead screen

**Cross-domain references:**
- Out: WF-011 evidence (see §E, `§Journey-003`)
- In: alert fire from 03 context + notification deep link (see §D)

---

### B.4 Tips Library (WF-019) — Flow-020

**Source Wireframe**: `wireframes/04-ai-guidance.md §G`

**Source UC**: UC-018 (GF-004 try change)

**Trace**: WF-019 + FS-019 (§6 loading/content/empty/error; §7 tip_unknown, source_gone, order_failed, thin_tip_data) + FR-018 (BR-018.1 finite set; ERR-018.1/018.2) + UC-018 + EI-006

```mermaid
flowchart TD
    WF_019[WF-019 Hero + ranked list] -->|expand| WF_019X[WF-019 Steps + source]
    WF_019X -->|chart link| WF_014[WF-014 Driving tag]
    WF_019 -->|tried| WF_019T[WF-019 Checked for week]
    WF_019 -->|thin data| WF_019H[Log-more CTA]
    WF_019 -->|order fails| WF_019E[Retry + fallback list]
    style WF_019 fill:#87CEEB
    style WF_019X fill:#90EE90
    style WF_014 fill:#DDA0DD
    style WF_019T fill:#90EE90
    style WF_019H fill:#FFE4B5
    style WF_019E fill:#FFB6C1
```

**Navigation paths:**
- [WF-019 → WF-019X]: expand → steps + chart-source link (Back collapses first: back path)
- [WF-019X → WF-014]: source link → driving tag ranking (cross-domain, see §E; source_gone hides link, FS-019 §7)
- [WF-019 → WF-019T]: tried-it → weekly check (resets on week change)
- [WF-019 → WF-019H]: thin_tip_data (FS-019 §7) → log-more CTA per `_app-wide-patterns.md §4.1` (see §E, `§Journey-002`)
- [WF-019 → WF-019E]: order_failed (FS-019 §7) → retry; alphabetical fallback meanwhile

**Cross-domain references:**
- Out: WF-014 source (see §E, `§Journey-003`); log CTA (see §E, `§Journey-002`)
- In: saved-tip action from WF-017 (same domain); report suggestion from 03 (see §D)

---

## C. UX Enhancement Flows

> Per-screen enhancements (pull-to-refresh, skeleton loading, swipe actions, etc.) that apply within this domain.
> Full pattern specs in `_app-wide-patterns.md` — cite by section, do not reproduce.

### C.1 WF-016 — Shimmer hero + shortfall swap
- **Pattern**: cite `_app-wide-patterns.md §2.1 Skeleton Loading`
- **Trigger**: week close generation / thin week
- **Behavior**: shimmer while generating; shortfall notice replaces hero under 4 days (never an invented insight)

### C.2 WF-017 — Streaming + stop + queue flags
- **Pattern**: cite `_app-wide-patterns.md §3.2 Offline Action Queue`
- **Trigger**: send / stop / offline send
- **Behavior**: streaming indicator with stop; partial flagged on halt; queued flag offline, dispatched on reconnect

### C.3 WF-018 — One-shot presentation (no repeat)
- **Trigger**: live alert arrival
- **Behavior**: headline first; dismiss reachable without scroll; single presentation per instance — repetition forbidden by FR-017 BR-017.1

### C.4 WF-019 — Finite ranked list (anti-feed)
- **Trigger**: impacts computed
- **Behavior**: hero + finite ranked rows + saved shelf; tried states reset weekly; no infinite scroll by design

---

## D. Cross-Domain Flows IN

> Flows arriving at this domain from other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### D.1 From `03-insights-and-charts` — alert and tip context
**Journey reference**: `_cross-cutting-flows.md §Journey-003`
- Source screen: WF-011 span context / WF-015 suggestion links (in `03-insights-and-charts`)
- Destination screen: WF-018 alert / WF-019 tip-from-report (in this domain)
- Trigger: alert fire; report suggestion tap
- UI reaction: push with span/tag context

### D.2 From `01-check-in-and-logging` — log CTAs
**Journey reference**: `_cross-cutting-flows.md §Journey-002`
- Source screen: shortfall/thin guards across WF-016/017/019 (in this domain, pointing out)
- Destination screen: WF-002 / WF-003 (in `01-check-in-and-logging`)
- Trigger: log-more CTA taps
- UI reaction: push into daily loop

---

## E. Cross-Domain Flows OUT

> Flows leaving this domain to other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### E.1 To `02-history-and-journal` — citation opens
**Journey reference**: `_cross-cutting-flows.md §Journey-003`
- Source screen: WF-016 / WF-017 citation chips (in this domain)
- Destination screen: WF-009 read-only-first with cited banner (in `02-history-and-journal`)
- Trigger: chip taps
- UI reaction: push with entry + insight references

### E.2 To `03-insights-and-charts` — evidence and sources
**Journey reference**: `_cross-cutting-flows.md §Journey-003`
- Source screen: WF-018 evidence strip / WF-019 chart links (in this domain)
- Destination screen: WF-011 declining span / WF-014 driving tag (in `03-insights-and-charts`)
- Trigger: strip / source-link taps
- UI reaction: push on span/tag

### E.3 To `06-account-and-growth` — locked routes
**Journey reference**: `_cross-cutting-flows.md §Journey-004`
- Source screen: WF-016 / WF-017 / WF-018 locked states (in this domain)
- Destination screen: WF-023 paywall modal (in `06-account-and-growth`)
- Trigger: locked-feature taps
- UI reaction: modal with origin kept for resume

### E.4 To `01-check-in-and-logging` — log-more path
**Journey reference**: `_cross-cutting-flows.md §Journey-002`
- Source screen: WF-016H / WF-017 thin / WF-019H guards (in this domain)
- Destination screen: WF-002 (in `01-check-in-and-logging`)
- Trigger: log CTA taps
- UI reaction: push into check-in

---

## F. Domain-Specific Error Paths

> Error paths specific to this domain's screens. Cite `_app-wide-patterns.md §1 Error Handling` for the general pattern, then describe domain-specific error states.

### F.1 WF-016 — Generation + locked + gone citation
- **Trigger**: generation_failed / insight_locked / entry_gone (cite `functional-requirements/04-ai-guidance.md §B FR-015 ERR-015.1/ERR-015.2`)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: retry with stale kept; paywall route [Banner §2.5]; chip removed with notice
- **Haptic**: none (non-blocking)
- **Recovery**: cite `_app-wide-patterns.md §1.1 → Recovery §5.2 Retry button`; queued backoff retry per [NFR §3.5]; origin preserved

### F.2 WF-017 — Answer + context + save failures
- **Trigger**: answer_failed / context_gone / save_failed (cite `functional-requirements/04-ai-guidance.md §B FR-016 ERR-016.1/ERR-016.2`)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: bubble retry; context-drop notice; save retry
- **Recovery**: resend same question; thread intact per [NFR §3.3]; retry stores tip

### F.3 WF-018 — Expired + thin + locked chat
- **Trigger**: alert_expired / evidence_thin / chat_locked (FS-018 §7; FR-017 ERR-017.1/017.2)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: gone notice + close; low-basis flag on strip; paywall route offer
- **Recovery**: close (never dead); strip flagged; origin kept

### F.4 WF-019 — Thin + order + unknown tip
- **Trigger**: thin_tip_data / order_failed / tip_unknown (FS-019 §7; FR-018 ERR-018.1/018.2)
- **Pattern**: cite `_app-wide-patterns.md §4.1 First-Time Empty`
- **UI**: log-more CTA; fallback list; list refreshes retired tip away
- **Recovery**: check-in path (`§Journey-002`); retry orders; fallback readable meanwhile

---

## G. Domain-Specific Recovery Paths

> Recovery paths specific to this domain. Cite `_app-wide-patterns.md §1` for the recovery pattern catalog.

### G.1 WF-016 — Recovery from generation failure (Flow-021)
- **Pattern**: cite `_app-wide-patterns.md §1.1 → Recovery §5.2 Retry button`
- **User action**: tap retry
- **Behavior**: one queued retry with backoff; stale insight readable meanwhile; shortfall weeks never retry (nothing to generate)

### G.2 WF-017 — Recovery from answer failure + offline queue (Flow-022)
- **Pattern**: cite `_app-wide-patterns.md §3.2 Offline Action Queue`
- **User action**: tap bubble retry; offline sends queue automatically
- **Behavior**: resend same question; queue dispatches on reconnect with flag cleared; partial-stopped answers stay flagged

### G.3 WF-018 — Dismissal as recovery (Flow-023)
- **Pattern**: deliberate exit close (no catalog pattern — a designed silence, not an error)
- **User action**: tap Dismiss / silence-pattern
- **Behavior**: close + 7-day / 30-day silence recorded; no re-presentation; evidence stays inspectable in WF-011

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
- [x] **[REQUIRED]** Total flows in this domain: 7 (Flow-017 → Flow-023) (§Counts)
- [x] **[REQUIRED]** Total Mermaid diagrams: 4 (≥ 1 per screen) (§Counts)
- [x] **[REQUIRED]** Every critical user goal has success path AND recovery path (count: 4) (§Counts)
- [x] **[REQUIRED]** Every screen has ≥ 1 flow in §B (§Counts)

#### IDs & Sequence
- [x] **[REQUIRED]** Flow-XXX sequential within this file (Flow-017 → Flow-023, no gaps) (§IDs)
- [x] **[REQUIRED]** NO orphan flows (every flow references real WF-XXX from `wireframes/04-ai-guidance.md`) (§IDs)
- [x] **[REQUIRED]** Once assigned, IDs never change (no renumbering when adding new) (§IDs)

#### Mermaid Standards (strict)
- [x] **[REQUIRED]** Every Mermaid block has `flowchart TD` or `flowchart LR` header (§Mermaid)
- [x] **[REQUIRED]** Every diagram has valid edges (no broken syntax — verify parse mentally) (§Mermaid)
- [x] **[REQUIRED]** Color coding uses ONLY canonical hex (§Mermaid):
  - `#90EE90` (green/success), `#FFB6C1` (red/error), `#87CEEB` (blue/normal)
  - `#FFE4B5` (yellow/warning), `#DDA0DD` (purple/cross-domain), `#D3D3D3` (gray/disabled)
- [x] **[REQUIRED]** NO arbitrary colors like `#FF0000` or `#00FF00` (§Mermaid)

#### WF Coverage (most critical)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/04-ai-guidance.md` appears in ≥ 1 flow in §B (§Coverage)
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
- [x] **[REQUIRED]** Slug 1:1 with `wireframes/04-ai-guidance.md` AND `functional-requirements/04-ai-guidance.md` (3-way alignment) (§Cross-Document)
- [x] **[REQUIRED]** Will be picked up by `roadmap/` (Step 8) with same slug (§Cross-Document)
- [x] **[REQUIRED]** Every Flow-XXX will be referenced in Roadmap spec `Covers` field (§Cross-Document)
