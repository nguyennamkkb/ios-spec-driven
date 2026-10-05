# 04 — AI Guidance

> Part of: Functional Requirements (master: ../Functional_Requirements.md)
> NFR vocabulary: ../functional-requirements/_nfr-catalog.md
> Source UC: PRD.md §5 Product Truth (UC-015, UC-016, UC-017, UC-018 + GF-004)   ← 1:1 match
> Source PRD: §5 | FRs owned: FR-015 → FR-018 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain's system must do
The system turns weekly aggregates into cited, non-diagnostic guidance — weekly insight, cited Q&A, single-fire dip alerts, impact-ordered tips — with on-device-first routing and honest thin-data behavior.

### A.2 Scope boundary

**IN** (system behaviors owned here):
- Weekly insight generation, ask-AI chat with citations, pattern-alert trigger and silence, tip ordering

**OUT** (system behaviors owned by other domains):
- Aggregate computation it reads → see `functional-requirements/03-insights-and-charts.md`
- Premium gating of these features → see `functional-requirements/06-account-and-growth.md`

### A.3 Input / Output contract
- **Inputs**: weekly aggregates (never raw notes unless opted in), user question max 500 chars, alert trigger state
- **Outputs**: insight text with citation chips, streamed cited answers, one alert instance, ordered tip list
- **Side effects**: server fallback calls carry aggregates only; cost-metered per request

### A.4 NFRs this domain must satisfy
`[NFR §1.2 API response time]`, `[NFR §1.6 Offline action queue]`, `[NFR §2.1 Data at rest]`, `[NFR §2.2 Data in transit]`, `[NFR §2.6 PII handling]`, `[NFR §3.5 Retry strategy]`, `[NFR §4.7 Error message clarity]`, `[NFR §5.7 Observability]`

---

## B. Functional Requirements

> One FR-XXX per UC in `PRD.md §5` for this feature group (minimum 1 FR per UC; complex UCs may produce 2-3 FRs).
> IDs: FR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, never renumbered.
> ACs are carried forward verbatim from UC — do not rewrite.

### FR-015: Generate cited weekly insight
**Source UC**: UC-015 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall generate a weekly insight citing at least 2 entries, or state the shortfall when under 4 logged days, never inventing.

**Input**:
- week_id: YYYY-Www string, required
- aggregates: emotion counts, energy mean, top tags for the week

**Processing**:
1. Route on-device when available and entries under 500, else server fallback with aggregates only
2. Draft from versioned prompt templates; attach 2+ citation chips
3. Cache the insight 7 days; shortfall weeks emit the notice instead

**Output**:
- Insight text with basis line and citation chips; 7-day cache entry

**Business Rules**:
- **BR-015.1**: Raw notes never leave the device without per-feature consent.
- **BR-015.2**: No diagnostic or medical-claim language in any insight.

**Validation Rules**:
- **VR-015.1**: week_id must reference a closed week with 4+ logged days for full generation.
- **VR-015.2**: Citations must resolve to existing entries.

**Error Handling**:
- **ERR-015.1**: generation_failed → retry plus [Recovery §5.2 Retry button]; System: one queued retry with backoff per [NFR §3.5 Retry strategy]; recovery: stale insight kept.
- **ERR-015.2**: insight_locked → upsell notice plus [Banner §2.5]; recovery: route to FS-023.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-015.1**: Insight cites at least 2 logged entries
- **AC-015.2**: Insight generates in under 8 seconds on Wi-Fi
- **AC-015.3**: IF fewer days THEN the card states the shortfall instead of inventing

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.2 API response time]`
- `[NFR §2.6 PII handling]`
- `[NFR §3.5 Retry strategy]`

**Screens Touched**: FS-016

---

### FR-016: Answer cited questions over entries
**Source UC**: UC-016 (from `PRD.md §5`)
**Priority**: Medium
**Status**: Planned

**Description**:
System shall stream answers that cite the entries used and state the entry-count basis, declaring thin data under 10 entries.

**Input**:
- question: string max 500 chars, required non-blank
- thread_week: YYYY-Www string, required scope
- context_insight: insight id or null

**Processing**:
1. Scope retrieval to the thread week; count basis entries
2. Stream cited answer; attach citation chips per claim
3. Under 10 entries, prepend the thin-data notice and label generic guidance as such

**Output**:
- Streamed answer with chips and basis line; persisted thread

**Business Rules**:
- **BR-016.1**: Every factual claim about the user carries at least 1 citation.
- **BR-016.2**: Generic guidance is labeled generic, never personalized.

**Validation Rules**:
- **VR-016.1**: question must be non-blank after trim, max 500 chars.
- **VR-016.2**: thread_week must be a generated week.

**Error Handling**:
- **ERR-016.1**: answer_failed → inline retry plus [Recovery §5.2 Retry button]; System: failed stream discarded, thread intact per [NFR §3.3 Data sync integrity]; recovery: resend same question.
- **ERR-016.2**: context_gone → notice plus [Banner §2.5]; recovery: context dropped, chat continues generally.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-016.1**: Answer cites the entries it used
- **AC-016.2**: IF fewer than 10 entries exist THEN it says so and gives generic guidance labeled as such

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.2 API response time]`
- `[NFR §2.6 PII handling]`
- `[NFR §1.6 Offline action queue]`

**Screens Touched**: FS-017

---

### FR-017: Fire single dip alert with silence
**Source UC**: UC-017 (from `PRD.md §5`)
**Priority**: Medium
**Status**: Planned

**Description**:
System shall deliver one dip alert after 3+ declining days with 5+ entries, with a recovery suggestion and a 7-day no-repeat silence on dismiss.

**Input**:
- alert_id: UUID internal instance
- trend_span: 3+ declining days with entry counts

**Processing**:
1. Evaluate decline only when 5+ entries back the span
2. Deliver one alert with suggestion and evidence link
3. On dismiss, silence same-pattern alerts 7 days; expired deep links close gracefully

**Output**:
- One alert instance; silence window record

**Business Rules**:
- **BR-017.1**: One alert per pattern instance; daily repetition is forbidden.
- **BR-017.2**: Thin-basis dips carry the low-basis flag.

**Validation Rules**:
- **VR-017.1**: Trigger requires 3+ declining days with 5+ entries.
- **VR-017.2**: alert_id must reference a live alert.

**Error Handling**:
- **ERR-017.1**: alert_expired → gone notice plus [Toast §2.1]; recovery: screen closes.
- **ERR-017.2**: evidence_thin → flagged strip plus [Banner §2.5]; recovery: strip marked low-basis, alert stays.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-017.1**: Alert fires only after 3+ declining days with 5+ entries
- **AC-017.2**: IF dismissed THEN no repeat for 7 days

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §4.7 Error message clarity]`
- `[NFR §5.7 Observability]`

**Screens Touched**: FS-018

---

### FR-018: Order tips by user impacts
**Source UC**: UC-018 (from `PRD.md §5`)
**Priority**: Medium
**Status**: Planned

**Description**:
System shall order tips by the user's top tag impacts with each tip linking to its producing chart.

**Input**:
- tried_state: map tip-id to bool, internal weekly
- saved_filter: enum all/mine, defaults all

**Processing**:
1. Rank the finite tip set against FR-013 deltas
2. Surface the top-ranked tip first; attach chart-source links (hero presentation per FS-019 §4)
3. Reset tried states on week change; keep user-saved shelf

**Output**:
- Ordered tip list with hero, links, tried states

**Business Rules**:
- **BR-018.1**: The tip set is finite and ranked; endless feeds are forbidden.
- **BR-018.2**: Every data-driven tip links to its source chart.

**Validation Rules**:
- **VR-018.1**: tip-id in tried_state must exist.
- **VR-018.2**: Source links require an existing chart target.

**Error Handling**:
- **ERR-018.1**: thin_tip_data → log-more CTA plus [Banner §2.5]; recovery: redirect into check-in.
- **ERR-018.2**: order_failed → retry plus [Recovery §5.2 Retry button]; recovery: alphabetical fallback shown.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-018.1**: WHEN tips open THEN tips order by the user's top tag impacts
- **AC-018.2**: each tip links to the chart that produced it

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §3.4 Offline support]`

**Screens Touched**: FS-019

---

## B bis. Component Behavior Matrix

> Same FR, different behavior per screen. Derived from `PRD.md §5` UC Alternative Flows + Screen-Context secondary actions by Layer.

| FR ID | Component | Screen (FS) | Context | Behavior Difference |
|-------|-----------|-------------|---------|---------------------|
| FR-015 | Insight hero | FS-016 AI Insight Feed | Week closed | Full summary with chips |
| FR-015 | Cited context | FS-017 Ask-AI Chat | Follow-up | Insight carried as question context |
| FR-017 | Alert headline | FS-018 Pattern Alert Detail | Live alert | Full detail with dismiss |
| FR-017 | Alerts row | FS-016 AI Insight Feed | Alert live | Compact entry pushing FS-018 |

**Rules:**
- Every FR that appears on ≥2 screens MUST appear in this matrix
- Each row documents WHAT changes: component, interaction pattern, input required, validation rules, output
- If behavior is identical across screens, they are not separate expressions — merge them

---

## B ter. Context-Dependent Behaviors

> How FR behavior changes per user state, data state, device context. Derived from `PRD.md §5` per-UC State Variations.

| FR ID | Context | Trigger | Behavior Change |
|-------|---------|---------|-----------------|
| FR-015 | Shortfall week | Under 4 days | Notice replaces insight; no generation attempted |
| FR-015 | Generation failure | Model call fails | Stale kept; queued retry with backoff |
| FR-015 | Free tier | No premium | Locked notice routing to paywall |
| FR-015 | Offline | No network | Cached readable; generation queued |
| FR-016 | Thin corpus | Under 10 entries | Thin-data notice plus labeled generic guidance |
| FR-016 | Streaming | Tokens arriving | Stop control appears; partial kept on halt |
| FR-016 | Offline send | No network | Message queued with flag; dispatches on reconnect |
| FR-017 | Dismissed | User dismisses | 7-day same-pattern silence recorded |
| FR-017 | Expired arrival | Alert stale | Gone notice; screen closes |
| FR-018 | Thin data | No tagged entries | Log-more CTA replaces tips |
| FR-018 | New week | Week changes | Tried states reset; order recomputed |

**Rules:**
- Every High-priority FR must have ≥2 context-dependent behavior rows
- Contexts come from PRD §5 per-UC State Variations
- Behavior changes must be concrete (component / data / flow change, not vague "better UX")
- "Show error" is not a behavior change — specify WHICH reaction + WHICH recovery

---

## C. Validation & Business Rules Reference

> Aggregate of all BR-XXX.Y / VR-XXX.Y from this domain. Quick-reference for QA + developers.

### C.1 Business Rules Index

| BR ID | Owner FR | Description |
|-------|----------|-------------|
| BR-015.1 | FR-015 | Raw notes stay on-device without consent |
| BR-015.2 | FR-015 | No diagnostic language in insights |
| BR-016.1 | FR-016 | Factual claims carry citations |
| BR-016.2 | FR-016 | Generic guidance labeled generic |
| BR-017.1 | FR-017 | One alert per instance; no daily repetition |
| BR-017.2 | FR-017 | Thin-basis dips flagged |
| BR-018.1 | FR-018 | Finite ranked tip set |
| BR-018.2 | FR-018 | Data-driven tips link to source chart |

### C.2 Validation Rules Index

| VR ID | Owner FR | Field | Rule |
|-------|----------|-------|------|
| VR-015.1 | FR-015 | week_id | Closed week with 4+ days |
| VR-015.2 | FR-015 | citations | Resolve to existing entries |
| VR-016.1 | FR-016 | question | Non-blank, max 500 chars |
| VR-016.2 | FR-016 | thread_week | Generated week |
| VR-017.1 | FR-017 | trigger | 3+ declining days, 5+ entries |
| VR-017.2 | FR-017 | alert_id | Live alert |
| VR-018.1 | FR-018 | tried_state | tip-id must exist |
| VR-018.2 | FR-018 | source link | Existing chart target |

---

## D. Error Scenarios Index

> Aggregate of all ERR-XXX.Y from this domain. Quick-reference for QA + on-call.

| ERR ID | Owner FR | Trigger | User-facing message | Recovery (cite) |
|--------|----------|---------|---------------------|-----------------|
| ERR-015.1 | FR-015 | Generation fails | Insight did not generate — retry. | Queued retry [Recovery §5.2] + [NFR §3.5] |
| ERR-015.2 | FR-015 | Free tier | AI insights are a Plus feature. | Paywall route [Banner §2.5] |
| ERR-016.1 | FR-016 | Answer fails | The answer did not finish — retry. | Resend [Recovery §5.2] + [NFR §3.3] |
| ERR-016.2 | FR-016 | Context insight gone | The original insight is gone — asking generally. | Drop context [Banner §2.5] |
| ERR-017.1 | FR-017 | Alert expired | That alert already passed — glad to see you checking in. | Close [Toast §2.1] |
| ERR-017.2 | FR-017 | Thin evidence | The dip rested on few entries — keep logging to confirm. | Flag low-basis [Banner §2.5] |
| ERR-018.1 | FR-018 | No tagged entries | Log a few tagged days to unlock personal tips. | Check-in CTA [Banner §2.5] |
| ERR-018.2 | FR-018 | Ordering fails | Tips did not order — retry. | Fallback list [Recovery §5.2] |

---

## E. Acceptance Criteria Index

> AC-XXX.Y are the test surface. Quick-reference for QA test plan.

| AC ID | Owner FR | Source UC AC | Testable? | Status |
|-------|----------|---------------|-----------|--------|
| AC-015.1 | FR-015 | Insight cites at least 2 logged entries | Yes | Pending |
| AC-015.2 | FR-015 | Insight generates in under 8 seconds on Wi-Fi | Yes | Pending |
| AC-015.3 | FR-015 | IF fewer days THEN the card states the shortfall instead of inventing | Yes | Pending |
| AC-016.1 | FR-016 | Answer cites the entries it used | Yes | Pending |
| AC-016.2 | FR-016 | IF fewer than 10 entries exist THEN it says so and gives generic guidance labeled as such | Yes | Pending |
| AC-017.1 | FR-017 | Alert fires only after 3+ declining days with 5+ entries | Yes | Pending |
| AC-017.2 | FR-017 | IF dismissed THEN no repeat for 7 days | Yes | Pending |
| AC-018.1 | FR-018 | WHEN tips open THEN tips order by the user's top tag impacts | Yes | Pending |
| AC-018.2 | FR-018 | each tip links to the chart that produced it | Yes | Pending |

---

## F. NFR Mapping

> Which NFRs (from `_nfr-catalog.md`) does this domain contribute to? Cross-cutting NFRs may appear in multiple domains.

| NFR (cite catalog §X.Y) | How this domain satisfies it | Test approach |
|--------------------------|------------------------------|---------------|
| `[NFR §1.2 API response time]` | Aggregate-first context; insight under 8 seconds on Wi-Fi | p95 latency probe over 100 generations |
| `[NFR §1.6 Offline action queue]` | Offline chat sends queue and dispatch on reconnect | Airplane-mode send then reconnect test |
| `[NFR §2.1 Data at rest]` | Threads and insights in the protected store | Protection-class audit |
| `[NFR §2.2 Data in transit]` | Fallback calls over TLS minimum 1.2 | TLS version check on proxy |
| `[NFR §2.6 PII handling]` | Aggregates-only fallback; raw notes gated by consent | Egress inspection for raw-note leaks |
| `[NFR §3.5 Retry strategy]` | One queued retry with backoff on generation failure | Forced-failure retry test |
| `[NFR §4.7 Error message clarity]` | Thin-data and shortfall notices name cause plus next step | Copy review of AI notices |
| `[NFR §5.7 Observability]` | Cost and latency metered per request | Dashboard for request cost and p95 |

---

## G. Cross-Domain References

> Mirror `PRD.md §5` UC handoffs in §G Cross-Domain References — FR system behaviors follow UC handoffs.

### G.1 Hands off TO (this domain → other)
- After FR-015 generates → citations open entries in `functional-requirements/02-history-and-journal.md` FR-009
- After FR-018 orders → chart-source links land in `functional-requirements/03-insights-and-charts.md` FR-013

### G.2 Hands off FROM (other → this domain)
- After aggregates compute in `functional-requirements/03-insights-and-charts.md` → this domain reads them
- After premium check in `functional-requirements/06-account-and-growth.md` FR-023 → locked features gate here

### G.3 Shared NFRs
- [NFR §2.6] also applies to `functional-requirements/01-check-in-and-logging.md`, `06-account-and-growth.md`
- [NFR §1.2] also applies to `functional-requirements/06-account-and-growth.md` (purchase backend calls)

---

**Domain Version**: 1.0
**Last Updated**: 2026-10-04
**Owner**: Tech Lead

---

## Checklist

> Self-verify AFTER writing this domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Structural (all 9 sections required — A→G with B bis + B ter)
- [x] **[REQUIRED]** §A Domain Overview — A.1 What system does, A.2 Scope Boundary (IN/OUT), A.3 I/O Contract (Inputs/Outputs/Side effects), A.4 NFRs this domain satisfies (cite catalog) (§Structural)
- [x] **[REQUIRED]** §B Functional Requirements — each FR has ALL fields: Source UC, Priority (matches UC), Description, Input, Processing (from UC main flow 1:1), Output, BR (Business Rules), VR (Validation Rules), ERR (Error Handling with cite), AC (verbatim from UC), NFRs Satisfied (cite catalog), Screens Touched (§Structural)
- [x] **[REQUIRED]** §B bis Component Behavior Matrix — rows for every multi-screen FR expression (component, screen, context, behavior difference) (§Structural)
- [x] **[REQUIRED]** §B ter Context-Dependent Behaviors — ≥ 2 rows per High-priority FR (context, trigger, behavior change) (§Structural)
- [x] **[REQUIRED]** §C Validation & Business Rules Reference — BR index table + VR index table (§Structural)
- [x] **[REQUIRED]** §D Error Scenarios Index — ERR table with trigger + user-facing message + recovery (§Structural)
- [x] **[REQUIRED]** §E Acceptance Criteria Index — AC table with Owner FR + Source UC AC + testable flag + status (§Structural)
- [x] **[REQUIRED]** §F NFR Mapping — NFR → how this domain satisfies + test approach (§Structural)
- [x] **[REQUIRED]** §G Cross-Domain References — Hands off TO + Hands off FROM + Shared NFRs (§Structural)

#### Counts (verify with grep)
- [x] **[REQUIRED]** Total FRs: 4 (≥ 1 per UC in `PRD.md §5` for this feature group) (§Counts)
- [x] **[REQUIRED]** Total BRs: 8 (§Counts)
- [x] **[REQUIRED]** Total VRs: 8 (§Counts)
- [x] **[REQUIRED]** Total ERRs: 8 (§Counts)
- [x] **[REQUIRED]** Total ACs: 9 (MUST equal source UC's AC count — carry forward verbatim) (§Counts)
- [x] **[REQUIRED]** High-priority FRs: 1 (≤ 5 OR sub-spec rule triggered) (§Counts)

#### AC Carry-Forward (critical invariant)
- [x] **[REQUIRED]** Every AC-XXX.Y in this file matches source UC's AC-XXX.Y **character-identical** (including WHEN/IF/THEN/WHERE keywords, whitespace, punctuation) (§AC)
- [x] **[REQUIRED]** Total AC count in FR file = Total AC count in source UC file (NO additions, NO omissions) (§AC)
- [x] **[REQUIRED]** NO rewriting of ACs (verbatim carry-forward only) (§AC)

#### IDs & Sequence
- [x] **[REQUIRED]** FR-XXX sequential within this file (no gaps, no duplicates globally) (§IDs)
- [x] **[REQUIRED]** BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y use `.Y` correctly (sub of parent FR) (§IDs)
- [x] **[REQUIRED]** AC-XXX.Y matches source UC's AC-XXX.Y verbatim (§IDs)

#### Source UC Trace
- [x] **[REQUIRED]** Every FR has `Source UC:` field pointing to valid UC-XXX in `PRD.md §5` (§Trace)
- [x] **[REQUIRED]** Every UC in `PRD.md §5` for this feature group has ≥ 1 FR in this file (no orphan UCs) (§Trace)
- [x] **[REQUIRED]** Every FR's Priority matches source UC's Priority (High→P0, Medium→P1, Low→P2) — NO override (§Trace)
- [x] **[REQUIRED]** No invented FRs (all FRs derive from UC fields) (§Trace)

#### Catalog Citations (discipline)
- [x] **[REQUIRED]** Every FR's `NFRs Satisfied` cites ≥ 1 `_nfr-catalog.md §X.Y` (with measurable target) (§Citations)
- [x] **[REQUIRED]** Every FR's user-facing `Error Handling` cites `use-cases/_actions-catalog.md §X.Y` (§Citations)
- [x] **[REQUIRED]** Every FR's system `Error Handling` cites `_nfr-catalog.md §X.Y` (e.g., §3.5 Retry strategy) (§Citations)
- [x] **[REQUIRED]** NO invented NFR patterns (only base catalog or Extension Log entries) (§Citations)
- [x] **[REQUIRED]** NO invented reaction patterns (§Citations)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** Every FR has explicit Status (Planned/In Progress/Completed/Deferred)
- [x] **[OPTIONAL]** Every High-priority FR has ≥ 2 context-dependent behavior rows in §B ter
- [x] **[OPTIONAL]** Every multi-screen FR appears in §B bis Component Behavior Matrix
- [x] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs
- [x] **[OPTIONAL]** BR/VR/ERR tables in §C/§D are complete (no missing rows)

### Cross-Document (downstream)
- [x] **[REQUIRED]** Slug 1:1 with `wireframes/0N-[slug].md` (mandatory invariant) (§Cross-Document)
- [x] **[REQUIRED]** Domain file name matches the PRD §5 feature-group slug exactly (§Cross-Document)
- [x] **[REQUIRED]** Wireframes (Step 6) will use this file's FRs as Source FR (§Cross-Document)
- [x] **[REQUIRED]** Roadmap (Step 8) will use FR-XXX in spec `Covers` field (§Cross-Document)
