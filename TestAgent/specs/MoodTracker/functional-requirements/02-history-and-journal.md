# 02 — History and Journal

> Part of: Functional Requirements (master: ../Functional_Requirements.md)
> NFR vocabulary: ../functional-requirements/_nfr-catalog.md
> Source UC: PRD.md §5 Product Truth (UC-006, UC-007, UC-008, UC-009 + GF-002)   ← 1:1 match
> Source PRD: §5 | FRs owned: FR-006 → FR-009 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain's system must do
The system presents the entry record as a browsable story — day-grouped timeline, honest calendar density, combined search — and opens any entry in full with its sync provenance.

### A.2 Scope boundary

**IN** (system behaviors owned here):
- Timeline grouping, calendar aggregates, combined tag/emotion/keyword search, entry-detail read

**OUT** (system behaviors owned by other domains):
- Entry mutation (edit/delete) → see `functional-requirements/01-check-in-and-logging.md`
- Chart computation over the same entries → see `functional-requirements/03-insights-and-charts.md`

### A.3 Input / Output contract
- **Inputs**: filter preset, keyword max 100 chars, scope set, emotion subset, date-range preset, entry id
- **Outputs**: grouped rows, month aggregates, ranked results, full entry view
- **Side effects**: analytics events for search usage; none for browsing

### A.4 NFRs this domain must satisfy
`[NFR §1.3 Screen render time]`, `[NFR §1.5 Search response]`, `[NFR §2.1 Data at rest]`, `[NFR §3.4 Offline support]`, `[NFR §4.1 VoiceOver]`, `[NFR §4.2 Dynamic Type]`, `[NFR §5.3 Data volume]`

---

## B. Functional Requirements

> One FR-XXX per UC in `PRD.md §5` for this feature group (minimum 1 FR per UC; complex UCs may produce 2-3 FRs).
> IDs: FR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, never renumbered.
> ACs are carried forward verbatim from UC — do not rewrite.

### FR-006: Browse day-grouped timeline
**Source UC**: UC-006 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall group entries by day newest-first with emotion glyph and energy dot per entry.

**Input**:
- active_preset: enum none/tag/emotion/date, optional

**Processing**:
1. Fetch 12 months of entries newest-first with day grouping
2. Show emotion marker, energy value, tags, note preview per row (row presentation per FS-007 §4)
3. Apply preset filter when set; show clear-filter chip

**Output**:
- Browsable timeline; filter state

**Business Rules**:
- **BR-006.1**: Soft-deleted entries never appear in the timeline.
- **BR-006.2**: Rows sort strictly newest-first within and across day groups.

**Validation Rules**:
- **VR-006.1**: active_preset must be a known preset.
- **VR-006.2**: Unknown presets are ignored with full list shown.

**Error Handling**:
- **ERR-006.1**: entry_gone → row removed plus [Banner §2.5]; recovery: list stays.
- **ERR-006.2**: filter_unknown → preset ignored plus [Inline Error §2.3]; recovery: full list shown.
- **ERR-006.3**: fetch_failed → retry header plus [Recovery §5.2 Retry button]; recovery: cached rows stay visible; System serves the last-good cache per [NFR §3.4 Offline support].

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-006.1**: Timeline scrolls 12 months of entries without reload stalls

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §3.4 Offline support]`
- `[NFR §5.3 Data volume]`

**Screens Touched**: FS-007

---

### FR-007: Render calendar density view
**Source UC**: UC-007 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall show day-average emotion color per logged day and leave unlogged days blank, never zero-filled.

**Input**:
- viewed_month: YYYY-MM, required internal state

**Processing**:
1. Compute day-average emotion per day in the viewed month
2. Mark logged days and leave missing days blank (cell presentation per FS-008 §4)
3. Clamp pager between install month and current month

**Output**:
- Month grid with honest blanks; logged-days count line

**Business Rules**:
- **BR-007.1**: Missing days stay blank; zero-fill is forbidden.
- **BR-007.2**: Multi-entry days show the day-average emotion.

**Validation Rules**:
- **VR-007.1**: viewed_month must fall within install month to current month.
- **VR-007.2**: Out-of-range months disable pager chevrons.

**Error Handling**:
- **ERR-007.1**: aggregate_failed → retry row plus [Recovery §5.2 Retry button]; recovery: recompute aggregates; System serves the last-good month per [NFR §3.4 Offline support].

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-007.1**: WHEN calendar opens THEN each logged day shows the day-average emotion color
- **AC-007.2**: IF a day has no entry THEN it stays blank, never zero-filled

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §4.1 VoiceOver]`

**Screens Touched**: FS-008

---

### FR-008: Combined search and filter
**Source UC**: UC-008 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall combine tag, emotion, and note-keyword filters and return results in under 1 second for 2 years of data.

**Input**:
- keyword: string max 100 chars, optional
- scope: set of tags/emotions/notes, defaults all three on
- emotions_filter: subset of the 5, optional
- date_range: enum 7d/30d/90d/all, defaults all

**Processing**:
1. Trim keyword; enforce at least 1 scope when keyword present
2. Run local index query combining all active constraints
3. Return rows with counts and match highlight; offer Apply-to-timeline

**Output**:
- Ranked result rows with counts; reusable filter for FS-007

**Business Rules**:
- **BR-008.1**: Empty query with no filters returns no rows, not the whole store.
- **BR-008.2**: At least 1 scope stays on whenever a keyword is present.

**Validation Rules**:
- **VR-008.1**: keyword trimmed; empty means no keyword constraint.
- **VR-008.2**: date_range must be a known preset, else all-time fallback.

**Error Handling**:
- **ERR-008.1**: search_failed → notice plus [Recovery §5.2 Retry button]; recovery: rerun query, last good results kept; System serves the last-good index per [NFR §3.4 Offline support].
- **ERR-008.2**: scope_empty → refusal notice plus [Inline Error §2.3]; recovery: one scope kept on.
- **ERR-008.3**: range_unknown → fallback notice plus [Banner §2.5]; recovery: all-time range.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-008.1**: Search by tag, emotion, or note keyword returns results in under 1 second

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.5 Search response]`
- `[NFR §3.4 Offline support]`
- `[NFR §5.3 Data volume]`

**Screens Touched**: FS-010

---

### FR-009: Open entry detail with provenance
**Source UC**: UC-009 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall show full entry context, edit and delete entry points, and Health-sync status for any existing entry.

**Input**:
- entry_id: UUID, required
- cited_mode: bool, true when opened from an AI citation

**Processing**:
1. Fetch entry; show gone notice with pop when deleted elsewhere
2. Present entry summary, context block, action set; add cited-by banner in cited_mode (layout per FS-009 §4)
3. Route edit and delete to FR-004 and FR-005 behaviors

**Output**:
- Full entry view; toolbar actions wired to domain 01 behaviors

**Business Rules**:
- **BR-009.1**: Cited-mode opens read-only first; edit requires an explicit switch.
- **BR-009.2**: Sync badge reflects the last HealthKit write state for the entry.

**Validation Rules**:
- **VR-009.1**: entry_id must reference an existing entry.
- **VR-009.2**: cited_mode requires a valid insight reference.

**Error Handling**:
- **ERR-009.1**: entry_gone → gone notice plus [Banner §2.5]; recovery: pop to origin.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-009.1**: WHEN an entry opens THEN full context, edit, delete, and Health-sync status show

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §4.1 VoiceOver]`

**Screens Touched**: FS-009

---

## B bis. Component Behavior Matrix

> Same FR, different behavior per screen. Derived from `PRD.md §5` UC Alternative Flows + Screen-Context secondary actions by Layer.

| FR ID | Component | Screen (FS) | Context | Behavior Difference |
|-------|-----------|-------------|---------|---------------------|
| FR-006 | Entry row | FS-007 History Timeline | Browsing | 64pt row pushes FS-009 |
| FR-006 | Filtered row set | FS-007 History Timeline | Tag prefilter from FS-014 | Same rows narrowed plus clear chip |
| FR-007 | Day cell | FS-008 Calendar Heat | Logged day | Tappable; scrolls FS-007 to date |
| FR-007 | Blank cell | FS-008 Calendar Heat | Missing day | Not tappable; no error |
| FR-008 | Result row | FS-010 Search and Filter | Query match | Compact row with highlight pushes FS-009 |

**Rules:**
- Every FR that appears on ≥2 screens MUST appear in this matrix
- Each row documents WHAT changes: component, interaction pattern, input required, validation rules, output
- If behavior is identical across screens, they are not separate expressions — merge them

---

## B ter. Context-Dependent Behaviors

> How FR behavior changes per user state, data state, device context. Derived from `PRD.md §5` per-UC State Variations.

| FR ID | Context | Trigger | Behavior Change |
|-------|---------|---------|-----------------|
| FR-006 | First-time user | Zero entries | Starter CTA into check-in replaces rows |
| FR-006 | Filter active | Preset set | List narrows; clear chip appears |
| FR-006 | Fetch failure | Store read fails | Retry header; cached rows stay |
| FR-007 | Pre-first-entry month | No entries in month | Blank grid plus starter line |
| FR-007 | Bounds reached | Install/current month | Chevrons disable visibly |
| FR-008 | No match | Gibberish keyword | Loosen action clears keyword, keeps filters |
| FR-008 | Last scope off attempt | All scopes toggled off | Toggle refused with notice |
| FR-009 | Cited entry | Opened from FS-016 | Cited-by banner names the insight week |
| FR-009 | Deleted elsewhere | Entry gone | Gone notice plus pop action |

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
| BR-006.1 | FR-006 | Soft-deleted entries never appear in timeline |
| BR-006.2 | FR-006 | Strict newest-first ordering |
| BR-007.1 | FR-007 | Missing days blank; zero-fill forbidden |
| BR-007.2 | FR-007 | Multi-entry days show day-average emotion |
| BR-008.1 | FR-008 | Empty query returns no rows |
| BR-008.2 | FR-008 | At least 1 scope on with keyword present |
| BR-009.1 | FR-009 | Cited-mode opens read-only first |
| BR-009.2 | FR-009 | Sync badge shows last HealthKit write state |

### C.2 Validation Rules Index

| VR ID | Owner FR | Field | Rule |
|-------|----------|-------|------|
| VR-006.1 | FR-006 | active_preset | Known preset |
| VR-006.2 | FR-006 | active_preset | Unknown ignored, full list shown |
| VR-007.1 | FR-007 | viewed_month | Within install to current month |
| VR-007.2 | FR-007 | pager | Out-of-range disables chevrons |
| VR-008.1 | FR-008 | keyword | Trimmed; empty means no constraint |
| VR-008.2 | FR-008 | date_range | Known preset else all-time |
| VR-009.1 | FR-009 | entry_id | Existing entry |
| VR-009.2 | FR-009 | cited_mode | Valid insight reference required |

---

## D. Error Scenarios Index

> Aggregate of all ERR-XXX.Y from this domain. Quick-reference for QA + on-call.

| ERR ID | Owner FR | Trigger | User-facing message | Recovery (cite) |
|--------|----------|---------|---------------------|-----------------|
| ERR-006.1 | FR-006 | Entry deleted elsewhere | That entry was deleted on another device. | Row removed [Banner §2.5] |
| ERR-006.2 | FR-006 | Unknown preset | That filter is no longer available. | Full list [Inline Error §2.3] |
| ERR-006.3 | FR-006 | Fetch fails | History did not load — retry. | Retry header [Recovery §5.2] |
| ERR-007.1 | FR-007 | Aggregate fails | Month view did not load — retry. | Recompute [Recovery §5.2] |
| ERR-008.1 | FR-008 | Index fails | Search stumbled — retry. | Rerun query [Recovery §5.2] |
| ERR-008.2 | FR-008 | All scopes off | Keep at least one scope on to search text. | Refuse toggle [Inline Error §2.3] |
| ERR-008.3 | FR-008 | Unknown range | That range is unavailable — showing all time. | All-time fallback [Banner §2.5] |
| ERR-009.1 | FR-009 | Entry gone | This entry was deleted on another device. | Pop to origin [Banner §2.5] |

---

## E. Acceptance Criteria Index

> AC-XXX.Y are the test surface. Quick-reference for QA test plan.

| AC ID | Owner FR | Source UC AC | Testable? | Status |
|-------|----------|---------------|-----------|--------|
| AC-006.1 | FR-006 | Timeline scrolls 12 months of entries without reload stalls | Yes | Pending |
| AC-007.1 | FR-007 | WHEN calendar opens THEN each logged day shows the day-average emotion color | Yes | Pending |
| AC-007.2 | FR-007 | IF a day has no entry THEN it stays blank, never zero-filled | Yes | Pending |
| AC-008.1 | FR-008 | Search by tag, emotion, or note keyword returns results in under 1 second | Yes | Pending |
| AC-009.1 | FR-009 | WHEN an entry opens THEN full context, edit, delete, and Health-sync status show | Yes | Pending |

---

## F. NFR Mapping

> Which NFRs (from `_nfr-catalog.md`) does this domain contribute to? Cross-cutting NFRs may appear in multiple domains.

| NFR (cite catalog §X.Y) | How this domain satisfies it | Test approach |
|--------------------------|------------------------------|---------------|
| `[NFR §1.3 Screen render time]` | Lazy day-group rendering; month aggregates cached | Scroll FPS probe on 12-month timeline |
| `[NFR §1.5 Search response]` | Local full-text index over tags, emotions, notes | Timed query over 2-year corpus under 1 second |
| `[NFR §2.1 Data at rest]` | Same SwiftData store as domain 01 | Protection-class audit |
| `[NFR §3.4 Offline support]` | Index and aggregates are local | Airplane-mode browse and search pass |
| `[NFR §4.1 VoiceOver]` | Rows expose glyph plus energy in labels | Rotor walkthrough of timeline |
| `[NFR §4.2 Dynamic Type]` | Rows wrap to 200% without truncation | AX5 rendering pass on FS-007 |
| `[NFR §5.3 Data volume]` | Pagination by month; 2-year corpus target | Corpus stress test with 1,500 entries |

---

## G. Cross-Domain References

> Mirror `PRD.md §5` UC handoffs in §G Cross-Domain References — FR system behaviors follow UC handoffs.

### G.1 Hands off TO (this domain → other)
- After FR-004/FR-005 mutate via FS-009 → aggregates dirty in `functional-requirements/03-insights-and-charts.md`
- After export requested on FS-009 context → handled by `functional-requirements/06-account-and-growth.md` FR-024

### G.2 Hands off FROM (other → this domain)
- After FR-003 persists in `functional-requirements/01-check-in-and-logging.md` → rows appear here
- After tag drill in `functional-requirements/03-insights-and-charts.md` FR-013 → FS-007 opens prefiltered

### G.3 Shared NFRs
- [NFR §2.1] also applies to `functional-requirements/01-check-in-and-logging.md`, `06-account-and-growth.md`
- [NFR §3.4] also applies to `functional-requirements/01-check-in-and-logging.md`, `03-insights-and-charts.md`
- [NFR §5.3] also applies to `functional-requirements/03-insights-and-charts.md`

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
- [x] **[REQUIRED]** Total ACs: 5 (MUST equal source UC's AC count — carry forward verbatim) (§Counts)
- [x] **[REQUIRED]** High-priority FRs: 4 (≤ 5 OR sub-spec rule triggered) (§Counts)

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
