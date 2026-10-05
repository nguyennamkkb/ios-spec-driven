# 03 — Insights and Charts

> Part of: Functional Requirements (master: ../Functional_Requirements.md)
> NFR vocabulary: ../functional-requirements/_nfr-catalog.md
> Source UC: PRD.md §5 Product Truth (UC-010, UC-011, UC-012, UC-013, UC-014 + GF-003)   ← 1:1 match
> Source PRD: §5 | FRs owned: FR-010 → FR-014 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain's system must do
The system turns logged entries into ranked, plain-language answers — trend, mix, energy linkage, tag impacts, weekly verdict — computed locally with honest thin-data guards instead of invented signal.

### A.2 Scope boundary

**IN** (system behaviors owned here):
- 7/30/90-day trend, emotion distribution, energy scatter, tag-impact ranking, weekly report generation

**OUT** (system behaviors owned by other domains):
- Machine-generated guidance over the same aggregates → see `functional-requirements/04-ai-guidance.md`
- Entry mutation that dirties aggregates → see `functional-requirements/01-check-in-and-logging.md`

### A.3 Input / Output contract
- **Inputs**: range preset, entry corpus, recompute-dirty flag
- **Outputs**: takeaway sentences, chart datasets, weekly report artifact
- **Side effects**: none user-visible; compute-time analytics only

### A.4 NFRs this domain must satisfy
`[NFR §1.3 Screen render time]`, `[NFR §2.1 Data at rest]`, `[NFR §3.4 Offline support]`, `[NFR §4.1 VoiceOver]`, `[NFR §4.3 Color contrast]`, `[NFR §5.3 Data volume]`, `[NFR §5.5 Memory]`

---

## B. Functional Requirements

> One FR-XXX per UC in `PRD.md §5` for this feature group (minimum 1 FR per UC; complex UCs may produce 2-3 FRs).
> IDs: FR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, never renumbered.
> ACs are carried forward verbatim from UC — do not rewrite.

### FR-010: Compute mood trend per range
**Source UC**: UC-010 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall render daily-average mood trend for 7/30/90-day ranges from local data with gaps on missing days.

**Input**:
- range: enum 7d/30d/90d, defaults 30d
- logged_only: bool, defaults true

**Processing**:
1. Average logged entries per day in range; leave missing days gapped
2. Write the takeaway sentence with logged-day count
3. Cache the dataset until the dirty flag flips

**Output**:
- Trend dataset plus takeaway sentence; day-point drill links

**Business Rules**:
- **BR-010.1**: Missing days gap; interpolation is forbidden.
- **BR-010.2**: Under-5-entries ranges show the starter CTA, not a line.

**Validation Rules**:
- **VR-010.1**: range must be a known preset.
- **VR-010.2**: Day averages use logged entries only.

**Error Handling**:
- **ERR-010.1**: compute_failed → retry on card plus [Recovery §5.2 Retry button]; recovery: banner hidden until data returns; System holds one attempt per tap with no background loop per [NFR §3.5 Retry strategy].

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-010.1**: 7/30/90-day trend renders from local data

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §3.4 Offline support]`
- `[NFR §5.5 Memory]`

**Screens Touched**: FS-011

---

### FR-011: Compute emotion distribution
**Source UC**: UC-011 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall show per-emotion share with entry counts, gated on a 5-entry minimum.

**Input**:
- range: enum 7d/30d/90d/all, defaults 30d

**Processing**:
1. Count entries per emotion in range; compute shares
2. Name the dominant emotion in the mix sentence
3. Show the guard CTA when under 5 entries

**Output**:
- Mix sentence plus 5 share rows with counts

**Business Rules**:
- **BR-011.1**: Zero-count emotions render hollow rows, never hidden ones.
- **BR-011.2**: Minimum 5 entries required for shares.

**Validation Rules**:
- **VR-011.1**: range must be a known preset.
- **VR-011.2**: Counts exclude soft-deleted entries.

**Error Handling**:
- **ERR-011.1**: thin_data → log-more CTA plus [Banner §2.5]; recovery: redirect into check-in.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-011.1**: WHEN distribution opens THEN share per emotion shows with entry counts, minimum 5 entries required

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §4.1 VoiceOver]`

**Screens Touched**: FS-012

---

### FR-012: Compute energy linkage
**Source UC**: UC-012 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall plot mood-by-energy scatter with a plain-language linkage sentence, excluding energy-null entries with a counted footnote.

**Input**:
- range: enum 7d/30d/90d/all, defaults 30d
- min_energy_entries: int fixed 5, internal

**Processing**:
1. Filter entries carrying energy; count coverage share
2. Scatter mood-by-energy; label statistical outliers tappable
3. Write the linkage sentence with a counted basis

**Output**:
- Linkage sentence, scatter dataset, coverage footnote

**Business Rules**:
- **BR-012.1**: Energy-null entries are excluded and counted, never imputed.
- **BR-012.2**: Under-5 energy entries show nudge CTA.

**Validation Rules**:
- **VR-012.1**: range must be a known preset.
- **VR-012.2**: Scatter uses energy-bearing entries only.

**Error Handling**:
- **ERR-012.1**: thin_energy → nudge CTA plus [Banner §2.5]; recovery: redirect into check-in.
- **ERR-012.2**: compute_failed → retry plus [Recovery §5.2 Retry button]; recovery: sentence hidden until data returns; System holds one attempt per tap with no background loop per [NFR §3.5 Retry strategy].

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-012.1**: WHEN energy view opens THEN mood-by-energy scatter shows with a plain-language linkage sentence

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §3.4 Offline support]`

**Screens Touched**: FS-013

---

### FR-013: Rank tag impacts
**Source UC**: UC-013 (from `PRD.md §5`)
**Priority**: Medium
**Status**: Planned

**Description**:
System shall rank tags by average mood delta with entry counts and flag tags under 3 entries as low-confidence.

**Input**:
- range: enum 30d/90d/all, defaults 90d
- sort: enum delta_asc/delta_desc, defaults absolute impact
**Processing**:
1. Compute average mood delta per tag against the range baseline
2. Order rows; flag under-3-entry tags low-confidence
3. Name strongest positive and negative findings in headline sentences

**Output**:
- Ranked rows with deltas, counts, flags; headline findings

**Business Rules**:
- **BR-013.1**: Tags under 3 entries are flagged, never hidden.
- **BR-013.2**: Deltas always pair with entry counts.

**Validation Rules**:
- **VR-013.1**: range and sort must be known presets, else ignored.
- **VR-013.2**: Baseline is the range mean over logged days.

**Error Handling**:
- **ERR-013.1**: thin_tag_data → tag-more CTA plus [Banner §2.5]; recovery: redirect into check-in.
- **ERR-013.2**: compute_failed → retry plus [Recovery §5.2 Retry button]; recovery: last good ranking kept; System holds one attempt per tap with no background loop per [NFR §3.5 Retry strategy].

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-013.1**: Tag-impact ranking shows minimum 3 tags with entry counts
- **AC-013.2**: tags under 3 entries are marked low-confidence

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §5.3 Data volume]`

**Screens Touched**: FS-014
---

### FR-014: Generate weekly report
**Source UC**: UC-014 (from `PRD.md §5`)
**Priority**: Medium
**Status**: Planned

**Description**:
System shall generate a Monday 08:00 week verdict with averages, best/worst day, top tag, and streak for weeks with 4+ logged days.

**Input**:
- week_id: YYYY-Www string, required internal
- share_format: enum pdf/image, defaults pdf

**Processing**:
1. On Monday 08:00 with 4+ logged days, aggregate the week
2. Pick best/worst days, top tag, streak mention; cache the artifact
3. Under 4 days, emit the shortfall note instead of a verdict

**Output**:
- Report artifact plus archive row; shareable PDF

**Business Rules**:
- **BR-014.1**: Shortfall weeks never produce a verdict.
- **BR-014.2**: Sharing is an explicit per-week user act; auto-share is forbidden.

**Validation Rules**:
- **VR-014.1**: week_id must reference a generated week.
- **VR-014.2**: share_format must be a known format, else PDF fallback.

**Error Handling**:
- **ERR-014.1**: generation_failed → retry plus [Recovery §5.2 Retry button]; recovery: previous week stays readable; System holds one attempt per tap with no background loop per [NFR §3.5 Retry strategy].
- **ERR-014.2**: share_failed → inline retry plus [Recovery §5.2 Retry button]; recovery: re-present sheet.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-014.1**: WHEN Monday 08:00 arrives with 4+ logged days THEN a report generates: averages, best/worst day, top tag, streak

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §3.4 Offline support]`

**Screens Touched**: FS-015

---

## B bis. Component Behavior Matrix

> Same FR, different behavior per screen. Derived from `PRD.md §5` UC Alternative Flows + Screen-Context secondary actions by Layer.

| FR ID | Component | Screen (FS) | Context | Behavior Difference |
|-------|-----------|-------------|---------|---------------------|
| FR-010 | Trend card | FS-011 Trend Dashboard | Range browsing | Sentence plus scrubbable line |
| FR-010 | Evidence strip | FS-018 Pattern Alert Detail | Declining span | Mini trend, tappable to FS-011 |
| FR-013 | Tag row | FS-014 Tag Correlation | Ranking | Tappable to prefiltered FS-007 |
| FR-013 | Chart-source link | FS-019 Tips Library | Driving tag | Jumps to FS-014 on that tag |

**Rules:**
- Every FR that appears on ≥2 screens MUST appear in this matrix
- Each row documents WHAT changes: component, interaction pattern, input required, validation rules, output
- If behavior is identical across screens, they are not separate expressions — merge them

---

## B ter. Context-Dependent Behaviors

> How FR behavior changes per user state, data state, device context. Derived from `PRD.md §5` per-UC State Variations.

| FR ID | Context | Trigger | Behavior Change |
|-------|---------|---------|-----------------|
| FR-010 | Thin range | Under 5 entries | Starter CTA replaces the line |
| FR-010 | Compute failure | Aggregate fails | Retry on card; banner hidden |
| FR-010 | Scrub interaction | Drag across chart | Readout with day link appears |
| FR-011 | Thin data | Under 5 entries | Guard CTA replaces shares |
| FR-011 | Zero-count emotion | Emotion absent | Hollow row rendered, not hidden |
| FR-012 | Low coverage | Under 50% energy | Nudge CTA appears in footnote |
| FR-012 | Thin energy | Under 5 energy entries | Nudge CTA replaces plot |
| FR-013 | Thin tag | Under 3 entries | Low-confidence flag on the row |
| FR-013 | Thin corpus | Under 10 tagged entries | Guard CTA replaces ranking |
| FR-014 | Shortfall week | Under 4 days | Shortfall note plus log CTA |
| FR-014 | Generation failure | Monday compute fails | Retry; previous report stays |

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
| BR-010.1 | FR-010 | Missing days gap; interpolation forbidden |
| BR-010.2 | FR-010 | Under-5 ranges show starter CTA |
| BR-011.1 | FR-011 | Zero-count emotions render hollow rows |
| BR-011.2 | FR-011 | 5-entry minimum for shares |
| BR-012.1 | FR-012 | Null-energy entries excluded and counted |
| BR-012.2 | FR-012 | Under-5 energy entries show nudge CTA |
| BR-013.1 | FR-013 | Under-3-entry tags flagged, never hidden |
| BR-013.2 | FR-013 | Deltas pair with entry counts |
| BR-014.1 | FR-014 | Shortfall weeks produce no verdict |
| BR-014.2 | FR-014 | Auto-share forbidden |

### C.2 Validation Rules Index

| VR ID | Owner FR | Field | Rule |
|-------|----------|-------|------|
| VR-010.1 | FR-010 | range | Known preset |
| VR-010.2 | FR-010 | day average | Logged entries only |
| VR-011.1 | FR-011 | range | Known preset |
| VR-011.2 | FR-011 | counts | Exclude soft-deleted |
| VR-012.1 | FR-012 | range | Known preset |
| VR-012.2 | FR-012 | scatter | Energy-bearing entries only |
| VR-013.1 | FR-013 | range/sort | Known presets else ignored |
| VR-013.2 | FR-013 | baseline | Range mean over logged days |
| VR-014.1 | FR-014 | week_id | Generated week |
| VR-014.2 | FR-014 | share_format | Known format else PDF |

---

## D. Error Scenarios Index

> Aggregate of all ERR-XXX.Y from this domain. Quick-reference for QA + on-call.

| ERR ID | Owner FR | Trigger | User-facing message | Recovery (cite) |
|--------|----------|---------|---------------------|-----------------|
| ERR-010.1 | FR-010 | Compute fails | Trend did not load — retry. | Retry [Recovery §5.2] |
| ERR-011.1 | FR-011 | Under 5 entries | Log a few more days to see your mix. | Check-in CTA [Banner §2.5] |
| ERR-012.1 | FR-012 | Under 5 energy entries | Add energy to a few more check-ins to see the linkage. | Check-in CTA [Banner §2.5] |
| ERR-012.2 | FR-012 | Compute fails | Energy view did not load — retry. | Retry [Recovery §5.2] |
| ERR-013.1 | FR-013 | Under 10 tagged entries | Tag more check-ins to rank what shapes your mood. | Check-in CTA [Banner §2.5] |
| ERR-013.2 | FR-013 | Compute fails | Tag ranking did not load — retry. | Retry, last good kept [Recovery §5.2] |
| ERR-014.1 | FR-014 | Generation fails | This week's report failed — retry. | Retry [Recovery §5.2] |
| ERR-014.2 | FR-014 | Share fails | Share did not open — retry. | Re-present sheet [Recovery §5.2] |

---

## E. Acceptance Criteria Index

> AC-XXX.Y are the test surface. Quick-reference for QA test plan.

| AC ID | Owner FR | Source UC AC | Testable? | Status |
|-------|----------|---------------|-----------|--------|
| AC-010.1 | FR-010 | 7/30/90-day trend renders from local data | Yes | Pending |
| AC-011.1 | FR-011 | WHEN distribution opens THEN share per emotion shows with entry counts, minimum 5 entries required | Yes | Pending |
| AC-012.1 | FR-012 | WHEN energy view opens THEN mood-by-energy scatter shows with a plain-language linkage sentence | Yes | Pending |
| AC-013.1 | FR-013 | Tag-impact ranking shows minimum 3 tags with entry counts | Yes | Pending |
| AC-013.2 | FR-013 | tags under 3 entries are marked low-confidence | Yes | Pending |
| AC-014.1 | FR-014 | WHEN Monday 08:00 arrives with 4+ logged days THEN a report generates: averages, best/worst day, top tag, streak | Yes | Pending |

---

## F. NFR Mapping

> Which NFRs (from `_nfr-catalog.md`) does this domain contribute to? Cross-cutting NFRs may appear in multiple domains.

| NFR (cite catalog §X.Y) | How this domain satisfies it | Test approach |
|--------------------------|------------------------------|---------------|
| `[NFR §1.3 Screen render time]` | Cached datasets; 90-day recompute budgeted under 800ms | Timed recompute on iPhone 12 |
| `[NFR §2.1 Data at rest]` | Aggregates derive from the protected store | Protection-class audit |
| `[NFR §3.4 Offline support]` | All computation local; no network touchpoint | Airplane-mode charts pass |
| `[NFR §4.1 VoiceOver]` | Charts expose data tables via rotor | Rotor walkthrough of each chart |
| `[NFR §4.3 Color contrast]` | Glyph plus label encoding, never hue-only | AA audit of chart palette |
| `[NFR §5.3 Data volume]` | Month-paged aggregation; 2-year corpus target | 1,500-entry stress test |
| `[NFR §5.5 Memory]` | No chart image caching; lazy per-screen compute | Peak-memory probe on 90-day range |

---

## G. Cross-Domain References

> Mirror `PRD.md §5` UC handoffs in §G Cross-Domain References — FR system behaviors follow UC handoffs.

### G.1 Hands off TO (this domain → other)
- After FR-010 to FR-014 compute → AI domain reads aggregates in `functional-requirements/04-ai-guidance.md`
- After FR-014 generates → share artifact consumed by export in `functional-requirements/06-account-and-growth.md` FR-024

### G.2 Hands off FROM (other → this domain)
- After FR-003/FR-004/FR-005 mutate in `functional-requirements/01-check-in-and-logging.md` → dirty flag recomputes here
- After tag drill from here → history prefilter in `functional-requirements/02-history-and-journal.md` FR-006

### G.3 Shared NFRs
- [NFR §1.3] also applies to every domain
- [NFR §3.4] also applies to `functional-requirements/01-check-in-and-logging.md`, `02-history-and-journal.md`
- [NFR §5.3] also applies to `functional-requirements/02-history-and-journal.md`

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
- [x] **[REQUIRED]** Total FRs: 5 (≥ 1 per UC in `PRD.md §5` for this feature group) (§Counts)
- [x] **[REQUIRED]** Total BRs: 10 (§Counts)
- [x] **[REQUIRED]** Total VRs: 10 (§Counts)
- [x] **[REQUIRED]** Total ERRs: 8 (§Counts)
- [x] **[REQUIRED]** Total ACs: 6 (MUST equal source UC's AC count — carry forward verbatim) (§Counts)
- [x] **[REQUIRED]** High-priority FRs: 3 (≤ 5 OR sub-spec rule triggered) (§Counts)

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
