# 05 — Engagement and Habit

> Part of: Functional Requirements (master: ../Functional_Requirements.md)
> NFR vocabulary: ../functional-requirements/_nfr-catalog.md
> Source UC: PRD.md §5 Product Truth (UC-019, UC-020, UC-021 + GF-005)   ← 1:1 match
> Source PRD: §5 | FRs owned: FR-019 → FR-021 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain's system must do
The system keeps the logging habit alive with one silent-when-logged daily reminder, honest streak counting with kind misses, and glanceable widgets that deep-link back to check-in.

### A.2 Scope boundary

**IN** (system behaviors owned here):
- Reminder scheduling and silence logic, streak increment and milestones, widget timelines

**OUT** (system behaviors owned by other domains):
- The check-in the reminder leads to → see `functional-requirements/01-check-in-and-logging.md`
- Pattern-alert notifications → see `functional-requirements/04-ai-guidance.md`

### A.3 Input / Output contract
- **Inputs**: reminder time and quiet days, entry-day signals, widget kind and size
- **Outputs**: at most 1 notification per day, streak counts, widget timeline entries
- **Side effects**: notification scheduling; widget timeline reloads

### A.4 NFRs this domain must satisfy
`[NFR §1.3 Screen render time]`, `[NFR §3.1 Crash-free rate]`, `[NFR §3.6 Backup & restore]`, `[NFR §4.8 Touch target size]`, `[NFR §5.6 Battery]`

---

## B. Functional Requirements

> One FR-XXX per UC in `PRD.md §5` for this feature group (minimum 1 FR per UC; complex UCs may produce 2-3 FRs).
> IDs: FR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, never renumbered.
> ACs are carried forward verbatim from UC — do not rewrite.

### FR-019: Schedule one silent-when-logged reminder
**Source UC**: UC-019 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall fire one daily reminder within 5 minutes of the set time, staying silent when today is logged.

**Input**:
- enabled: bool, required state
- fire_time: HH:MM string, required when enabled
- quiet_days: weekday set, defaults none
- tone: enum gentle/direct/playful, defaults gentle

**Processing**:
1. Rebuild the local schedule on every save; skip quiet days
2. At fire time, suppress when today holds an entry
3. Deliver in the chosen tone; at most 1 per day

**Output**:
- Zero or one notification per day; schedule record

**Business Rules**:
- **BR-019.1**: Maximum 1 reminder notification per day.
- **BR-019.2**: Logged days suppress the reminder silently, never with a cancelation notice.

**Validation Rules**:
- **VR-019.1**: fire_time must be a valid 24h time when enabled.
- **VR-019.2**: quiet_days members must be Mon-Sun.

**Error Handling**:
- **ERR-019.1**: notif_denied → Settings-app path plus [Recovery §5.5 Soft block]; recovery: toggle stays off with explainer.
- **ERR-019.2**: schedule_failed → retry plus [Recovery §5.2 Retry button]; System: schedule rebuild is idempotent — rerun never duplicates per [NFR §3.1 Crash-free rate]; recovery: retry rebuilds.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-019.1**: Reminder fires within 5 minutes of set time
- **AC-019.2**: IF today is logged THEN the reminder stays silent

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §3.1 Crash-free rate]`
- `[NFR §5.6 Battery]`
- `[NFR §4.8 Touch target size]`

**Screens Touched**: FS-020

---

### FR-020: Count streaks with kind misses
**Source UC**: UC-020 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall increment the streak at local midnight for days with at least 1 entry and celebrate 7/30/100/365 milestones without shaming misses.

**Input**:
- entry-day signals from domain 01 (implicit)

**Processing**:
1. At local midnight, credit the day when at least 1 entry exists
2. Award milestones at 7/30/100/365 with shareable cards
3. On a miss, reset with the kind note plus rescue link; never shame copy

**Output**:
- Current count, longest run, earned badges with dates

**Business Rules**:
- **BR-020.1**: Streak credit requires at least 1 entry per local day.
- **BR-020.2**: Missed days cost only the count; no penalty mechanics exist.

**Validation Rules**:
- **VR-020.1**: Midnight boundary uses the device local timezone.
- **VR-020.2**: Milestone thresholds are exactly 7/30/100/365.

**Error Handling**:
- **ERR-020.1**: recompute_failed → retry plus [Recovery §5.2 Retry button]; System: last known count kept with stale flag per [NFR §3.6 Backup & restore]; recovery: retry recomputes.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-020.1**: Streak increments only on days with at least 1 entry
- **AC-020.2**: milestones celebrate at 7/30/100/365

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §3.1 Crash-free rate]`
- `[NFR §3.6 Backup & restore]`

**Screens Touched**: FS-021

---

### FR-021: Serve glanceable widget timelines
**Source UC**: UC-021 (from `PRD.md §5`)
**Priority**: Medium
**Status**: Planned

**Description**:
System shall serve today-state and streak widget timelines that deep-link to check-in and never expose note text.

**Input**:
- chosen_kind: enum today/streak, defaults today
- chosen_size: enum small/medium/lock, defaults small

**Processing**:
1. Build timeline from the local store: today glyph or streak count
2. Strip note text and tag detail from every widget payload
3. Deep-link every tap to check-in or Today tab

**Output**:
- Widget timeline entries; installed-status state

**Business Rules**:
- **BR-021.1**: Note text never appears in widget payloads.
- **BR-021.2**: Every widget tap deep-links into the app.

**Validation Rules**:
- **VR-021.1**: chosen_kind and chosen_size must be known values, else today/small fallback.
- **VR-021.2**: Timeline refreshes on entry save and at midnight.

**Error Handling**:
- **ERR-021.1**: refresh_stale → refresh control plus [Recovery §5.2 Retry button]; System: stale timeline flagged, never blanked per [NFR §3.4 Offline support]; recovery: reload timeline data.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-021.1**: WHEN a widget is added THEN it shows today state or streak and deep-links to check-in

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §2.6 PII handling]`

**Screens Touched**: FS-022

---

## B bis. Component Behavior Matrix

> Same FR, different behavior per screen. Derived from `PRD.md §5` UC Alternative Flows + Screen-Context secondary actions by Layer.

| FR ID | Component | Screen (FS) | Context | Behavior Difference |
|-------|-----------|-------------|---------|---------------------|
| FR-019 | Reminder row | FS-020 Reminder Settings | Configuration | Full schedule editing |
| FR-019 | Rescue link | FS-021 Streaks and Milestones | Broken streak | Read-only shortcut into FS-020 |
| FR-020 | Streak pill | FS-002 Check-In Home | Daily glance | Compact count pushing FS-021 |
| FR-020 | Streak counter | FS-021 Streaks and Milestones | Full view | Count plus shelf plus rescue |

**Rules:**
- Every FR that appears on ≥2 screens MUST appear in this matrix
- Each row documents WHAT changes: component, interaction pattern, input required, validation rules, output
- If behavior is identical across screens, they are not separate expressions — merge them

---

## B ter. Context-Dependent Behaviors

> How FR behavior changes per user state, data state, device context. Derived from `PRD.md §5` per-UC State Variations.

| FR ID | Context | Trigger | Behavior Change |
|-------|---------|---------|-----------------|
| FR-019 | Logged today | Entry exists | Reminder suppressed silently |
| FR-019 | Quiet day | Fire day in quiet_days | No scheduling for that weekday |
| FR-019 | Permission denied | Notifications off | Toggle off with Settings-app path; time stays editable |
| FR-019 | Schedule failure | Write fails | Retry rebuilds; settings editable meanwhile |
| FR-020 | First entry ever | Zero-day streak | Starter CTA replaces counter; no shame copy |
| FR-020 | Milestone day | Threshold reached | Earned badge with date plus share |
| FR-020 | Missed day | No entry yesterday | Counter resets; kind note plus rescue link |
| FR-020 | Midnight recompute fails | Calc fails | Stale count flagged; retry offered |
| FR-021 | Lock size | Lock widget chosen | Glyph/count only; zero text |
| FR-021 | Stale timeline | Refresh fails | Stale badge plus refresh control |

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
| BR-019.1 | FR-019 | Max 1 reminder per day |
| BR-019.2 | FR-019 | Logged days suppress silently |
| BR-020.1 | FR-020 | 1+ entries per local day credits streak |
| BR-020.2 | FR-020 | Misses cost only the count |
| BR-021.1 | FR-021 | No note text in widgets |
| BR-021.2 | FR-021 | Every widget tap deep-links |

### C.2 Validation Rules Index

| VR ID | Owner FR | Field | Rule |
|-------|----------|-------|------|
| VR-019.1 | FR-019 | fire_time | Valid 24h time when enabled |
| VR-019.2 | FR-019 | quiet_days | Mon-Sun members |
| VR-020.1 | FR-020 | midnight | Device local timezone |
| VR-020.2 | FR-020 | milestones | Exactly 7/30/100/365 |
| VR-021.1 | FR-021 | chosen_kind/size | Known values else fallback |
| VR-021.2 | FR-021 | timeline | Refresh on save and midnight |

---

## D. Error Scenarios Index

> Aggregate of all ERR-XXX.Y from this domain. Quick-reference for QA + on-call.

| ERR ID | Owner FR | Trigger | User-facing message | Recovery (cite) |
|--------|----------|---------|---------------------|-----------------|
| ERR-019.1 | FR-019 | Notifications denied | Notifications are off — enable them in Settings to get nudges. | Settings-app path [Recovery §5.5] |
| ERR-019.2 | FR-019 | Schedule write fails | Reminder did not schedule — retry. | Idempotent rebuild [Recovery §5.2] + [NFR §3.1] |
| ERR-020.1 | FR-020 | Recompute fails | Streak did not update — retry. | Stale flagged [Recovery §5.2] + [NFR §3.6] |
| ERR-021.1 | FR-021 | Timeline stale | Widget preview is stale — refresh. | Reload [Recovery §5.2] + [NFR §3.4] |

---

## E. Acceptance Criteria Index

> AC-XXX.Y are the test surface. Quick-reference for QA test plan.

| AC ID | Owner FR | Source UC AC | Testable? | Status |
|-------|----------|---------------|-----------|--------|
| AC-019.1 | FR-019 | Reminder fires within 5 minutes of set time | Yes | Pending |
| AC-019.2 | FR-019 | IF today is logged THEN the reminder stays silent | Yes | Pending |
| AC-020.1 | FR-020 | Streak increments only on days with at least 1 entry | Yes | Pending |
| AC-020.2 | FR-020 | milestones celebrate at 7/30/100/365 | Yes | Pending |
| AC-021.1 | FR-021 | WHEN a widget is added THEN it shows today state or streak and deep-links to check-in | Yes | Pending |

---

## F. NFR Mapping

> Which NFRs (from `_nfr-catalog.md`) does this domain contribute to? Cross-cutting NFRs may appear in multiple domains.

| NFR (cite catalog §X.Y) | How this domain satisfies it | Test approach |
|--------------------------|------------------------------|---------------|
| `[NFR §1.3 Screen render time]` | Widget timelines built from cached store | Timeline build probe under 1 second |
| `[NFR §2.6 PII handling]` | Widget payloads strip notes and tags | Payload inspection for text leaks |
| `[NFR §3.1 Crash-free rate]` | Idempotent schedule rebuilds; no duplicate notifications | Notification audit over 30 days |
| `[NFR §3.6 Backup & restore]` | Streak state derives from entries; restores with data | Restore-then-verify streak test |
| `[NFR §4.8 Touch target size]` | Smallest tappable 44pt | Layout audit at 390pt width |
| `[NFR §5.6 Battery]` | One local notification; no polling | Background drain measurement |

---

## G. Cross-Domain References

> Mirror `PRD.md §5` UC handoffs in §G Cross-Domain References — FR system behaviors follow UC handoffs.

### G.1 Hands off TO (this domain → other)
- After reminder fires → check-in opens in `functional-requirements/01-check-in-and-logging.md` FR-001
- After streak credit → counter reads in `functional-requirements/01-check-in-and-logging.md` FR-003 signal

### G.2 Hands off FROM (other → this domain)
- After FR-003 persists in `functional-requirements/01-check-in-and-logging.md` → streak credit fires here (FR-020)
- After milestone earned here → widget timeline refreshes (FR-021)

### G.3 Shared NFRs
- [NFR §3.1] also applies to every domain via crash-free budget
- [NFR §2.6] also applies to `functional-requirements/01-check-in-and-logging.md`, `04-ai-guidance.md`, `06-account-and-growth.md`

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
- [x] **[REQUIRED]** Total FRs: 3 (≥ 1 per UC in `PRD.md §5` for this feature group) (§Counts)
- [x] **[REQUIRED]** Total BRs: 6 (§Counts)
- [x] **[REQUIRED]** Total VRs: 6 (§Counts)
- [x] **[REQUIRED]** Total ERRs: 4 (§Counts)
- [x] **[REQUIRED]** Total ACs: 5 (MUST equal source UC's AC count — carry forward verbatim) (§Counts)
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
