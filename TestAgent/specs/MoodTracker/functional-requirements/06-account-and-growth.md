# 06 — Account and Growth

> Part of: Functional Requirements (master: ../Functional_Requirements.md)
> NFR vocabulary: ../functional-requirements/_nfr-catalog.md
> Source UC: PRD.md §5 Product Truth (UC-022, UC-023, UC-024, UC-025 + GF-006)   ← 1:1 match
> Source PRD: §5 | FRs owned: FR-022 → FR-025 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain's system must do
The system onboards in under 60 seconds, sells one honest subscription with a respected decline, keeps export instant and deletion total, and syncs both ways with Apple Health on explicit per-direction consent.

### A.2 Scope boundary

**IN** (system behaviors owned here):
- Onboarding slides, paywall purchase and restore, CSV/PDF export, full wipe, HealthKit read/write

**OUT** (system behaviors owned by other domains):
- Premium-gated feature behavior itself → see `functional-requirements/04-ai-guidance.md`, `03-insights-and-charts.md`
- Entry CRUD the sync mirrors → see `functional-requirements/01-check-in-and-logging.md`

### A.3 Input / Output contract
- **Inputs**: onboarding progress, plan choice, export format, wipe acknowledgment, Health permission states
- **Outputs**: entitlement flag, export file, wiped store, sync watermarks
- **Side effects**: StoreKit transactions; HealthKit writes; CloudKit sync

### A.4 NFRs this domain must satisfy
`[NFR §1.2 API response time]`, `[NFR §2.1 Data at rest]`, `[NFR §2.2 Data in transit]`, `[NFR §2.3 Authentication]`, `[NFR §2.6 PII handling]`, `[NFR §2.7 Compliance]`, `[NFR §3.3 Data sync integrity]`, `[NFR §3.5 Retry strategy]`, `[NFR §3.6 Backup & restore]`, `[NFR §4.6 Time to first action]`

---

## B. Functional Requirements

> One FR-XXX per UC in `PRD.md §5` for this feature group (minimum 1 FR per UC; complex UCs may produce 2-3 FRs).
> IDs: FR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, never renumbered.
> ACs are carried forward verbatim from UC — do not rewrite.

### FR-022: Complete onboarding in 60 seconds
**Source UC**: UC-022 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall present 4 slides (promise, two-axis demo, privacy, reminder opt-in) completable in under 60 seconds with skip always visible.

**Input**:
- slide_position: int 1-4 internal
- reminder_time: HH:MM string, optional preset

**Processing**:
1. Page through 4 slides; Skip visible on each
2. Collect reminder opt-in on slide 4 only
3. On finish or skip, flag onboarding complete and land on Today

**Output**:
- Onboarding-complete flag; optional reminder preset for FR-019

**Business Rules**:
- **BR-022.1**: Skip is available on every slide including slide 1.
- **BR-022.2**: Reminder permission is requested at most once during onboarding.

**Validation Rules**:
- **VR-022.1**: slide_position clamped to 1-4.
- **VR-022.2**: reminder_time must be a valid 24h time when set.

**Error Handling**:
- **ERR-022.1**: notif_denied → inline manual path plus [Recovery §5.5 Soft block]; recovery: onboarding completes regardless.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-022.1**: WHEN first launched THEN 4 slides (promise, two-axis demo, privacy, reminder opt-in) complete in under 60 seconds with skip always visible

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §4.6 Time to first action]`
- `[NFR §1.1 App launch time]`

**Screens Touched**: FS-001

---

### FR-023: Sell and restore one subscription
**Source UC**: UC-023 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall sell monthly USD 4.99 and annual USD 34.99 with restore, activating premium in under 5 seconds and silencing re-prompts 14 days after decline.

**Input**:
- plan: enum monthly_4_99/annual_34_99, defaults annual
- trial_opt: bool, defaults true on annual

**Processing**:
1. Fetch products; render plan cards with per-month math
2. On purchase, activate entitlement in under 5 seconds and close to origin
3. On decline, arm the 14-day no-reprompt across all locked taps

**Output**:
- Entitlement flag; silence-window record; receipt toast

**Business Rules**:
- **BR-023.1**: Declined paywalls stay silent 14 days across every locked entry point.
- **BR-023.2**: In-flight transactions finish in background with a receipt toast even when the sheet closes.

**Validation Rules**:
- **VR-023.1**: plan must be an offered product id.
- **VR-023.2**: Restore requires a signed-in App Store account.

**Error Handling**:
- **ERR-023.1**: purchase_failed → inline retry plus [Recovery §5.2 Retry button]; System: transaction state verified with the store before any retry per [NFR §1.2 API response time]; recovery: origin preserved.
- **ERR-023.2**: restore_empty → no-purchase notice plus [Banner §2.5]; recovery: stay with Close available.
- **ERR-023.3**: products_failed → retry plus [Recovery §5.2 Retry button]; System: cached prices shown with stale flag; fetch retried per [NFR §3.5 Retry strategy]; recovery: refetch.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-023.1**: Purchase activates premium in under 5 seconds
- **AC-023.2**: Restore recovers premium on a new device
- **AC-023.3**: IF declined THEN no re-prompt for 14 days

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.2 API response time]`
- `[NFR §2.7 Compliance]`
- `[NFR §3.5 Retry strategy]`

**Screens Touched**: FS-023

---

### FR-024: Export fast and wipe totally
**Source UC**: UC-024 (from `PRD.md §5`)
**Priority**: Medium
**Status**: Planned

**Description**:
System shall export CSV/PDF for 2 years of data in under 15 seconds and execute double-confirmed wipes across local, iCloud, and app-created HealthKit data.

**Input**:
- export_format: enum csv/pdf
- wipe_confirm: double-confirm bool plus acknowledgment

**Processing**:
1. Generate the export file from the local store; present the share sheet
2. On wipe, verify two confirms plus acknowledgment, then delete local, iCloud, and created HealthKit records atomically
3. Toast the outcome; relaunch shows a fresh state after wipe

**Output**:
- Export file; wiped stores; result toast

**Business Rules**:
- **BR-024.1**: Wipe is atomic — partial deletion states are forbidden.
- **BR-024.2**: Export is free-tier and unlimited.

**Validation Rules**:
- **VR-024.1**: export_format must be csv or pdf, else CSV fallback.
- **VR-024.2**: Wipe requires two explicit taps plus acknowledgment.

**Error Handling**:
- **ERR-024.1**: export_failed → retry plus [Recovery §5.2 Retry button]; System: partial files discarded, never shared per [NFR §2.6 PII handling]; recovery: regenerate.
- **ERR-024.2**: wipe_failed → retry plus [Recovery §5.2 Retry button]; System: nothing removed on failure per [NFR §3.3 Data sync integrity]; recovery: retry with atomicity kept.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-024.1**: Export completes for 2 years of data in under 15 seconds
- **AC-024.2**: WHEN deletion requested THEN double-confirmed wipe removes local, iCloud, and HealthKit-written data the app created

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §2.6 PII handling]`
- `[NFR §2.7 Compliance]`
- `[NFR §3.3 Data sync integrity]`

**Screens Touched**: FS-024

---

### FR-025: Sync both ways with HealthKit
**Source UC**: UC-025 (from `PRD.md §5`)
**Priority**: Medium
**Status**: Planned

**Description**:
System shall write entries as HKStateOfMind within 60 seconds when permitted, import Apple Health moods once daily, and keep manual logging full when denied.

**Input**:
- write_enabled: bool, defaults off
- read_enabled: bool, defaults off
- last_import_day: YYYY-MM-DD or null watermark

**Processing**:
1. Request per-direction authorization via the system sheet
2. Queue entry writes; flush within 60 seconds when permitted
3. Import once daily; clamp watermarks to today

**Output**:
- Sync statuses per direction; 10-event sync log

**Business Rules**:
- **BR-025.1**: Read and write each need their own yes; blanket consent is forbidden.
- **BR-025.2**: Denied permission never degrades manual logging.

**Validation Rules**:
- **VR-025.1**: last_import_day must not be a future date; clamp to today.
- **VR-025.2**: Toggles require iOS 17+ HealthKit availability.

**Error Handling**:
- **ERR-025.1**: health_denied → manual-logging note plus [Recovery §5.5 Soft block]; recovery: stay as explainer.
- **ERR-025.2**: sync_failed → per-row retry plus [Recovery §5.2 Retry button]; System: failed events queue for the next flush per [NFR §1.6 Offline action queue]; recovery: retry row.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-025.1**: Entry writes HKStateOfMind within 60 seconds when permission granted
- **AC-025.2**: IF denied THEN the screen explains manual logging still works

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.6 Offline action queue]`
- `[NFR §2.6 PII handling]`
- `[NFR §3.3 Data sync integrity]`

**Screens Touched**: FS-025

---

## B bis. Component Behavior Matrix

> Same FR, different behavior per screen. Derived from `PRD.md §5` UC Alternative Flows + Screen-Context secondary actions by Layer.

| FR ID | Component | Screen (FS) | Context | Behavior Difference |
|-------|-----------|-------------|---------|---------------------|
| FR-022 | Reminder preset | FS-001 Onboarding | Slide 4 opt-in | Collects time; arms FR-019 |
| FR-022 | Reminder settings | FS-020 Reminder Settings | Post-onboarding | Full editing of the same preset |
| FR-023 | Locked-feature tap | Any locked screen | Entry point | Routes to FS-023 with origin kept |
| FR-023 | Paywall plans | FS-023 Paywall | Purchase | Plan select plus subscribe plus restore |
| FR-024 | Export row | FS-024 Settings and Data | User data | File generation plus share sheet |

**Rules:**
- Every FR that appears on ≥2 screens MUST appear in this matrix
- Each row documents WHAT changes: component, interaction pattern, input required, validation rules, output
- If behavior is identical across screens, they are not separate expressions — merge them

---

## B ter. Context-Dependent Behaviors

> How FR behavior changes per user state, data state, device context. Derived from `PRD.md §5` per-UC State Variations.

| FR ID | Context | Trigger | Behavior Change |
|-------|---------|---------|-----------------|
| FR-022 | Fresh install | First launch | 4 slides with Skip everywhere |
| FR-022 | Permission denied | System sheet dismissed | Manual path noted; onboarding completes |
| FR-023 | Purchase success | Transaction approved | Premium under 5 seconds; origin unlocks |
| FR-023 | Declined | Close tapped | 14-day silence armed globally |
| FR-023 | Offline | No network | Subscribe disabled; Close works |
| FR-023 | In-flight close | Sheet closed mid-buy | Background finish plus receipt toast |
| FR-024 | No entries | Empty store | Export disabled with log-first hint |
| FR-024 | Wipe cancelled | Second confirm cancelled | Nothing removed; stay put |
| FR-024 | Wipe done | Atomic delete complete | Relaunch shows fresh state |
| FR-025 | Permission denied | Either direction off | Manual-logging note; explainer stays |
| FR-025 | Sync row fails | Event flagged | Per-row retry; queue for next flush |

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
| BR-022.1 | FR-022 | Skip on every slide |
| BR-022.2 | FR-022 | Permission asked at most once in onboarding |
| BR-023.1 | FR-023 | 14-day silence after decline |
| BR-023.2 | FR-023 | Background finish of in-flight transactions |
| BR-024.1 | FR-024 | Atomic wipe; no partial states |
| BR-024.2 | FR-024 | Export free and unlimited |
| BR-025.1 | FR-025 | Per-direction consent; no blanket |
| BR-025.2 | FR-025 | Denial never degrades manual logging |

### C.2 Validation Rules Index

| VR ID | Owner FR | Field | Rule |
|-------|----------|-------|------|
| VR-022.1 | FR-022 | slide_position | Clamped 1-4 |
| VR-022.2 | FR-022 | reminder_time | Valid 24h time when set |
| VR-023.1 | FR-023 | plan | Offered product id |
| VR-023.2 | FR-023 | restore | Signed-in App Store account |
| VR-024.1 | FR-024 | export_format | csv/pdf else CSV fallback |
| VR-024.2 | FR-024 | wipe_confirm | Two taps plus acknowledgment |
| VR-025.1 | FR-025 | last_import_day | Not future; clamp today |
| VR-025.2 | FR-025 | toggles | iOS 17+ required |

---

## D. Error Scenarios Index

> Aggregate of all ERR-XXX.Y from this domain. Quick-reference for QA + on-call.

| ERR ID | Owner FR | Trigger | User-facing message | Recovery (cite) |
|--------|----------|---------|---------------------|-----------------|
| ERR-022.1 | FR-022 | Notifications denied | Reminders stay off — turn them on later in Reminder Settings. | Complete anyway [Recovery §5.5] |
| ERR-023.1 | FR-023 | Payment fails | Payment did not go through — retry. | Verify-then-retry [Recovery §5.2] + [NFR §1.2] |
| ERR-023.2 | FR-023 | No purchase found | No purchase found on this account. | Stay [Banner §2.5] |
| ERR-023.3 | FR-023 | Products fetch fails | Prices did not load — retry. | Cached prices [Recovery §5.2] + [NFR §3.5] |
| ERR-024.1 | FR-024 | Export fails | Export did not finish — retry. | Discard partial [Recovery §5.2] + [NFR §2.6] |
| ERR-024.2 | FR-024 | Wipe fails | Delete did not complete — nothing was removed. Retry. | Atomic retry [Recovery §5.2] + [NFR §3.3] |
| ERR-025.1 | FR-025 | Health denied | Health access stays off — your logs still work fully inside MoodTracker. | Explainer stays [Recovery §5.5] |
| ERR-025.2 | FR-025 | Sync event fails | A sync event failed — retry it here. | Queued flush [Recovery §5.2] + [NFR §1.6] |

---

## E. Acceptance Criteria Index

> AC-XXX.Y are the test surface. Quick-reference for QA test plan.

| AC ID | Owner FR | Source UC AC | Testable? | Status |
|-------|----------|---------------|-----------|--------|
| AC-022.1 | FR-022 | WHEN first launched THEN 4 slides (promise, two-axis demo, privacy, reminder opt-in) complete in under 60 seconds with skip always visible | Yes | Pending |
| AC-023.1 | FR-023 | Purchase activates premium in under 5 seconds | Yes | Pending |
| AC-023.2 | FR-023 | Restore recovers premium on a new device | Yes | Pending |
| AC-023.3 | FR-023 | IF declined THEN no re-prompt for 14 days | Yes | Pending |
| AC-024.1 | FR-024 | Export completes for 2 years of data in under 15 seconds | Yes | Pending |
| AC-024.2 | FR-024 | WHEN deletion requested THEN double-confirmed wipe removes local, iCloud, and HealthKit-written data the app created | Yes | Pending |
| AC-025.1 | FR-025 | Entry writes HKStateOfMind within 60 seconds when permission granted | Yes | Pending |
| AC-025.2 | FR-025 | IF denied THEN the screen explains manual logging still works | Yes | Pending |

---

## F. NFR Mapping

> Which NFRs (from `_nfr-catalog.md`) does this domain contribute to? Cross-cutting NFRs may appear in multiple domains.

| NFR (cite catalog §X.Y) | How this domain satisfies it | Test approach |
|--------------------------|------------------------------|---------------|
| `[NFR §1.1 App launch time]` | Onboarding assets bundled; no fetch before first paint | Cold-start probe to FS-001 under 1.5 seconds |
| `[NFR §1.2 API response time]` | StoreKit calls bounded; verify-before-retry | Purchase latency probe under 5 seconds |
| `[NFR §2.1 Data at rest]` | Same protected store; Keychain for tokens | Protection-class audit |
| `[NFR §2.2 Data in transit]` | Fallback and receipt calls over TLS 1.2 minimum | TLS check |
| `[NFR §2.3 Authentication]` | Sign in with Apple optional; biometric for wipe confirm | Auth flow test |
| `[NFR §2.6 PII handling]` | Partial exports discarded; Health data minimized | Egress and residue inspection |
| `[NFR §2.7 Compliance]` | GDPR export/delete; 30-day request honor | Deletion-request drill |
| `[NFR §3.3 Data sync integrity]` | Atomic wipe; deterministic conflict log | Kill-mid-wipe test, zero residue |
| `[NFR §3.5 Retry strategy]` | Stale-flagged product fetch with backoff | Forced-failure fetch test |
| `[NFR §3.6 Backup & restore]` | Restore recovers premium and data on new device | New-device restore test |
| `[NFR §1.6 Offline action queue]` | Failed sync events queue for next flush | Offline-then-reconnect sync test |
| `[NFR §4.6 Time to first action]` | 60-second onboarding with skip | Timed onboarding pass |

---

## G. Cross-Domain References

> Mirror `PRD.md §5` UC handoffs in §G Cross-Domain References — FR system behaviors follow UC handoffs.

### G.1 Hands off TO (this domain → other)
- After FR-022 completes → Today job starts in `functional-requirements/01-check-in-and-logging.md` FR-001
- After FR-023 activates → locked AI and chart features unlock in `functional-requirements/04-ai-guidance.md`, `03-insights-and-charts.md`
- After FR-025 writes → sync badge reads in `functional-requirements/02-history-and-journal.md` FR-009

### G.2 Hands off FROM (other → this domain)
- After locked-feature tap anywhere → paywall here (FR-023)
- After report share in `functional-requirements/03-insights-and-charts.md` FR-014 → export file path may route here (FR-024)

### G.3 Shared NFRs
- [NFR §2.6] also applies to `functional-requirements/01-check-in-and-logging.md`, `04-ai-guidance.md`, `05-engagement-and-habit.md`
- [NFR §3.3] also applies to `functional-requirements/01-check-in-and-logging.md`, `02-history-and-journal.md`
- [NFR §2.7] also applies to `functional-requirements/04-ai-guidance.md` (no-diagnosis rule)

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
- [x] **[REQUIRED]** Total ACs: 8 (MUST equal source UC's AC count — carry forward verbatim) (§Counts)
- [x] **[REQUIRED]** High-priority FRs: 2 (≤ 5 OR sub-spec rule triggered) (§Counts)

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
