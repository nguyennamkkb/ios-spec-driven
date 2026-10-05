# 01 — Check-In and Logging

> Part of: Functional Requirements (master: ../Functional_Requirements.md)
> NFR vocabulary: ../functional-requirements/_nfr-catalog.md
> Source UC: PRD.md §5 Product Truth (UC-001, UC-002, UC-003, UC-004, UC-005 + GF-001)   ← 1:1 match
> Source PRD: §5 | FRs owned: FR-001 → FR-005 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain's system must do
The system captures a two-axis emotional record (emotion plus energy) with optional tag and note context in under 10 seconds, then guards that record with time-boxed editing and soft deletion so charts downstream always compute from trustworthy input.

### A.2 Scope boundary

**IN** (system behaviors owned here):
- Emotion pick, energy set, tag/note attach, 7-day edit window, 30-day soft delete
- Draft preservation across the check-in sheet steps

**OUT** (system behaviors owned by other domains):
- History browsing and search → see `functional-requirements/02-history-and-journal.md`
- Chart recomputation after edit/delete → see `functional-requirements/03-insights-and-charts.md`
- HealthKit write of new entries → see `functional-requirements/06-account-and-growth.md`

### A.3 Input / Output contract
- **Inputs**: emotion enum, energy 1-5 or null, tag array max 8, note max 280 chars, entry id for edit/delete
- **Outputs**: persisted entry, streak-day credit signal, sync-dirty flag
- **Side effects**: analytics event checkin_completed with duration seconds; reminder-silenced flag for today

### A.4 NFRs this domain must satisfy
`[NFR §1.3 Screen render time]`, `[NFR §2.1 Data at rest]`, `[NFR §2.6 PII handling]`, `[NFR §3.3 Data sync integrity]`, `[NFR §3.4 Offline support]`, `[NFR §4.1 VoiceOver]`, `[NFR §4.6 Time to first action]`, `[NFR §4.7 Error message clarity]`, `[NFR §4.8 Touch target size]`

---

## B. Functional Requirements

> One FR-XXX per UC in `PRD.md §5` for this feature group (minimum 1 FR per UC; complex UCs may produce 2-3 FRs).
> IDs: FR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, never renumbered.
> ACs are carried forward verbatim from UC — do not rewrite.

### FR-001: Log daily emotion
**Source UC**: UC-001 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall offer exactly the 5 emotions Happy, Calm, Sad, Angry, Anxious and require exactly 1 pick to start a check-in.

**Input**:
- emotion: enum Happy/Calm/Sad/Angry/Anxious, required
- logged_moment: ISO8601 datetime, defaults now, within today ±12h

**Processing**:
1. Present 5 options with zero preselected (see FS-003 grid)
2. On tap, mark single selection and enable Continue per [Inline Success §2.4]
3. On Continue, carry emotion to the energy step with the pending-entry draft

**Output**:
- Pending entry draft holding the picked emotion; Continue enabled state

**Business Rules**:
- **BR-001.1**: Exactly 1 emotion is required; multi-select is rejected.
- **BR-001.2**: The 5-emotion set is fixed; no custom emotions in MVP.

**Validation Rules**:
- **VR-001.1**: emotion must be a member of the 5-emotion set.
- **VR-001.2**: logged_moment must fall within today ±12h.

**Error Handling**:
- **ERR-001.1**: emotion_missing → helper line plus [Inline Error §2.3]; recovery: user picks to proceed.
- **ERR-001.2**: double_entry_race → banner plus [Banner §2.5]; recovery: route to FS-009 for today's entry.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-001.1**: 5 emotions + 5-point energy submitted with 3 taps or fewer
- **AC-001.2**: Completion median under 10 seconds in analytics

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §4.6 Time to first action]`
- `[NFR §4.8 Touch target size]`

**Screens Touched**: FS-002, FS-003

---

### FR-002: Log energy level
**Source UC**: UC-002 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall offer a 1-5 energy scale after the emotion pick and accept an explicit skip that stores energy null.

**Input**:
- energy: int 1-5 or null, optional
- emotion_carry: enum from FR-001 draft, required

**Processing**:
1. Present 5 energy options labeled Drained to Buzzing with none preselected (visual form per FS-002 §4)
2. On dot tap, store the value in the draft; on Skip, store null
3. Advance to the context step carrying energy value or null

**Output**:
- Draft updated with energy 1-5 or null; charts-exclusion flag when null

**Business Rules**:
- **BR-002.1**: Skip is legal; energy null excludes the entry from energy computations.
- **BR-002.2**: Energy values outside 1-5 are never stored.

**Validation Rules**:
- **VR-002.1**: energy must be 1-5 when present.
- **VR-002.2**: emotion_carry must match the 5-emotion set.

**Error Handling**:
- **ERR-002.1**: energy_range → helper line plus [Inline Error §2.3]; recovery: retry selection.
- **ERR-002.2**: emotion_lost → notice plus [Banner §2.5]; recovery: route back to re-pick.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-002.1**: WHEN emotion is picked THEN a 1-5 energy scale is offered
- **AC-002.2**: IF skipped THEN entry saves with energy null and charts exclude it

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.3 Screen render time]`
- `[NFR §4.8 Touch target size]`

**Screens Touched**: FS-004

---

### FR-003: Attach tags and note
**Source UC**: UC-003 (from `PRD.md §5`)
**Priority**: High
**Status**: Planned

**Description**:
System shall attach up to 8 tags from a 40-tag library plus custom tags and a 280-character note to the pending entry, then persist the entry.

**Input**:
- tags: string array max 8, optional
- custom_tag: string 1-24 chars, optional
- note: string max 280 chars, optional

**Processing**:
1. Accept tag toggles with live count; enforce the 8-tag cap at toggle time (chip presentation per FS-005 §4)
2. Accept custom tags after 1-24 char validation
3. On Save Entry, persist the full entry and credit the streak-day signal

**Output**:
- Persisted entry id; check-in confirmation payload (emotion, energy, tag count)

**Business Rules**:
- **BR-003.1**: Tags and note are fully optional; Save is always enabled.
- **BR-003.2**: Duplicate tags on one entry are rejected.

**Validation Rules**:
- **VR-003.1**: Each tag must be 1-24 chars.
- **VR-003.2**: Note length must not exceed 280 chars.

**Error Handling**:
- **ERR-003.1**: tag_limit → inline notice plus [Inline Error §2.3]; recovery: deselect to proceed.
- **ERR-003.2**: tag_invalid → inline message plus [Inline Error §2.3]; recovery: corrected text kept.
- **ERR-003.3**: note_too_long → overage notice plus [Inline Error §2.3]; recovery: trim and retry.
- **ERR-003.4**: save_failed → retry on CTA plus [Recovery §5.2 Retry button]; recovery: draft preserved; System keeps the write atomic with no partial entry per [NFR §3.3 Data sync integrity].

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-003.1**: At least 1 tag or 140-character note attachable per entry

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §2.1 Data at rest]`
- `[NFR §2.6 PII handling]`
- `[NFR §3.4 Offline support]`

**Screens Touched**: FS-005, FS-006

---

### FR-004: Edit entry within window
**Source UC**: UC-004 (from `PRD.md §5`)
**Priority**: Medium
**Status**: Planned

**Description**:
System shall allow emotion, energy, tag, and note edits within 7 days with chart recompute, and lock fields except note-append afterwards.

**Input**:
- entry_id: UUID, required
- emotion_edit, energy_edit, tags_edit, note_edit: same types as FR-001 to FR-003

**Processing**:
1. Check entry age; open full editor when within 7 days, note-append mode when older
2. Validate edited fields with FR-001 to FR-003 rules
3. Save and flag dependent aggregates dirty for recompute

**Output**:
- Updated entry; recompute-dirty flag consumed by domain 03

**Business Rules**:
- **BR-004.1**: The 7-day edit window is measured from the entry timestamp in local days.
- **BR-004.2**: Note-append never alters emotion, energy, or tags on locked entries.

**Validation Rules**:
- **VR-004.1**: Edited emotion and energy obey VR-001.1 and VR-002.1 when unlocked.
- **VR-004.2**: Edits on entries older than 7 days are rejected except note-append.

**Error Handling**:
- **ERR-004.1**: entry_locked → lock notice plus [Banner §2.5]; recovery: note-append offered.

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-004.1**: WHEN the user edits an entry within 7 days THEN emotion, energy, tags, note update and charts recompute
- **AC-004.2**: IF older than 7 days THEN fields lock except note append

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §2.1 Data at rest]`
- `[NFR §3.3 Data sync integrity]`

**Screens Touched**: FS-009

---

### FR-005: Soft-delete entry with restore
**Source UC**: UC-005 (from `PRD.md §5`)
**Priority**: Medium
**Status**: Planned

**Description**:
System shall soft-delete entries for 30 days with immediate chart exclusion and offer restore.

**Input**:
- entry_id: UUID, required
- delete_confirm: double-confirm bool, required

**Processing**:
1. Require two explicit confirms per [Destructive Confirm §1.3]
2. Mark soft-deleted with a 30-day purge date; exclude from all aggregates at once
3. Offer restore via [Snackbar §2.2] for 10 seconds, then in history filters

**Output**:
- Soft-deleted entry; origin list refreshed without the row

**Business Rules**:
- **BR-005.1**: Soft-deleted entries are excluded from every chart and streak count immediately.
- **BR-005.2**: Purge after 30 days is automatic and irreversible.

**Validation Rules**:
- **VR-005.1**: Both confirms must be explicit taps.
- **VR-005.2**: entry_id must reference an existing non-purged entry.

**Error Handling**:
- **ERR-005.1**: delete_failed → retry offered plus [Recovery §5.2 Retry button]; recovery: entry untouched; System holds the entry untouched per [NFR §3.3 Data sync integrity].

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-005.1**: WHEN the user deletes THEN the entry is soft-deleted 30 days, charts exclude it immediately, restore is possible

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §2.1 Data at rest]`
- `[NFR §4.7 Error message clarity]`

**Screens Touched**: FS-009

---

## B bis. Component Behavior Matrix

> Same FR, different behavior per screen. Derived from `PRD.md §5` UC Alternative Flows + Screen-Context secondary actions by Layer.

| FR ID | Component | Screen (FS) | Context | Behavior Difference |
|-------|-----------|-------------|---------|---------------------|
| FR-001 | Start/review CTA | FS-002 Check-In Home | Unlogged today | Presents the check-in sheet |
| FR-001 | Emotion grid | FS-003 Emotion Picker | Inside sheet | Single-select with CTA gating |
| FR-003 | Save CTA | FS-005 Tags and Note | Draft complete | Persists entry, always enabled |
| FR-004 | Inline editor | FS-009 Entry Detail | Entry under 7 days | Full-field edit with recompute flag |
| FR-004 | Note-append | FS-009 Entry Detail | Entry over 7 days | Append-only, no aggregate impact on locked fields |

**Rules:**
- Every FR that appears on ≥2 screens MUST appear in this matrix
- Each row documents WHAT changes: component, interaction pattern, input required, validation rules, output
- If behavior is identical across screens, they are not separate expressions — merge them

---

## B ter. Context-Dependent Behaviors

> How FR behavior changes per user state, data state, device context. Derived from `PRD.md §5` per-UC State Variations.

| FR ID | Context | Trigger | Behavior Change |
|-------|---------|---------|-----------------|
| FR-001 | First-time user | No entry ever logged | CTA reads Start; helper line explains the 3-tap flow |
| FR-001 | Returning user | Today unlogged | CTA reads Start; week strip shows hollow today cell |
| FR-001 | Logged today | Entry exists for today | CTA converts to Review-today pushing FS-009 |
| FR-001 | Offline | No network | Identical flow; sync badge hidden, store is local |
| FR-002 | Energy skipper | Skip tapped | Null stored; FS-013 coverage footnote counts the gap |
| FR-002 | Process restart | Draft lost mid-sheet | Emotion carry missing triggers re-pick notice |
| FR-003 | Tag power user | 8 tags selected | Further toggles refused with the limit notice |
| FR-003 | Dictation denied | Mic permission off | Dictate button hidden; keyboard path noted |
| FR-003 | Save failure | Store write fails | Draft kept in memory; CTA offers retry |
| FR-004 | Locked entry | Age over 7 days | Editor opens note-append only; other fields read-only |
| FR-005 | Cross-device delete | Deleted elsewhere | Row removed on next sync with a gone notice |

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
| BR-001.1 | FR-001 | Exactly 1 emotion required; multi-select rejected |
| BR-001.2 | FR-001 | Fixed 5-emotion set, no custom emotions in MVP |
| BR-002.1 | FR-002 | Skip legal; null excludes entry from energy computations |
| BR-002.2 | FR-002 | Energy outside 1-5 never stored |
| BR-003.1 | FR-003 | Tags and note optional; Save always enabled |
| BR-003.2 | FR-003 | Duplicate tags rejected |
| BR-004.1 | FR-004 | 7-day window measured in local days from entry timestamp |
| BR-004.2 | FR-004 | Note-append never alters locked fields |
| BR-005.1 | FR-005 | Soft-deleted entries excluded from charts and streaks at once |
| BR-005.2 | FR-005 | Auto-purge after 30 days, irreversible |

### C.2 Validation Rules Index

| VR ID | Owner FR | Field | Rule |
|-------|----------|-------|------|
| VR-001.1 | FR-001 | emotion | Member of the 5-emotion set |
| VR-001.2 | FR-001 | logged_moment | Within today ±12h |
| VR-002.1 | FR-002 | energy | 1-5 when present |
| VR-002.2 | FR-002 | emotion_carry | Matches the 5-emotion set |
| VR-003.1 | FR-003 | tags | Each 1-24 chars |
| VR-003.2 | FR-003 | note | Max 280 chars |
| VR-004.1 | FR-004 | emotion_edit/energy_edit | Obey VR-001.1/VR-002.1 when unlocked |
| VR-004.2 | FR-004 | entry age | Over-7-day edits rejected except note-append |
| VR-005.1 | FR-005 | delete_confirm | Two explicit taps |
| VR-005.2 | FR-005 | entry_id | Existing non-purged entry |

---

## D. Error Scenarios Index

> Aggregate of all ERR-XXX.Y from this domain. Quick-reference for QA + on-call.

| ERR ID | Owner FR | Trigger | User-facing message | Recovery (cite) |
|--------|----------|---------|---------------------|-----------------|
| ERR-001.1 | FR-001 | No emotion picked | Pick the closest feeling — you refine it with energy next. | Pick to proceed [Inline Error §2.3] |
| ERR-001.2 | FR-001 | Today logged elsewhere | Today got logged on another device — review it? | Route to FS-009 [Banner §2.5] |
| ERR-002.1 | FR-002 | Energy out of range | Energy runs 1 to 5 — tap a dot to set it. | Retry selection [Inline Error §2.3] |
| ERR-002.2 | FR-002 | Emotion carry lost | Your emotion pick was lost — pick it again. | Re-pick [Banner §2.5] |
| ERR-003.1 | FR-003 | 9th tag tapped | Up to 8 tags — remove one to add another. | Deselect [Inline Error §2.3] |
| ERR-003.2 | FR-003 | Bad custom tag | Tags need 1-24 characters. | Correct text [Inline Error §2.3] |
| ERR-003.3 | FR-003 | Note over 280 | Notes cap at 280 characters. | Trim [Inline Error §2.3] |
| ERR-003.4 | FR-003 | Store write fails | Save did not go through — retry. | Retry, draft kept [Recovery §5.2] |
| ERR-004.1 | FR-004 | Edit on locked entry | Entries older than 7 days lock — you can still append to the note. | Note-append [Banner §2.5] |
| ERR-005.1 | FR-005 | Delete write fails | Delete did not complete — retry. | Retry, entry kept [Recovery §5.2] |

---

## E. Acceptance Criteria Index

> AC-XXX.Y are the test surface. Quick-reference for QA test plan.

| AC ID | Owner FR | Source UC AC | Testable? | Status |
|-------|----------|---------------|-----------|--------|
| AC-001.1 | FR-001 | 5 emotions + 5-point energy submitted with 3 taps or fewer | Yes | Pending |
| AC-001.2 | FR-001 | Completion median under 10 seconds in analytics | Yes | Pending |
| AC-002.1 | FR-002 | WHEN emotion is picked THEN a 1-5 energy scale is offered | Yes | Pending |
| AC-002.2 | FR-002 | IF skipped THEN entry saves with energy null and charts exclude it | Yes | Pending |
| AC-003.1 | FR-003 | At least 1 tag or 140-character note attachable per entry | Yes | Pending |
| AC-004.1 | FR-004 | WHEN the user edits an entry within 7 days THEN emotion, energy, tags, note update and charts recompute | Yes | Pending |
| AC-004.2 | FR-004 | IF older than 7 days THEN fields lock except note append | Yes | Pending |
| AC-005.1 | FR-005 | WHEN the user deletes THEN the entry is soft-deleted 30 days, charts exclude it immediately, restore is possible | Yes | Pending |

---

## F. NFR Mapping

> Which NFRs (from `_nfr-catalog.md`) does this domain contribute to? Cross-cutting NFRs may appear in multiple domains.

| NFR (cite catalog §X.Y) | How this domain satisfies it | Test approach |
|--------------------------|------------------------------|---------------|
| `[NFR §1.3 Screen render time]` | Picker sheets render static local content with no fetch | First-paint probe on FS-003/004 under 300ms |
| `[NFR §2.1 Data at rest]` | Entries stored via SwiftData with Data Protection complete | Protection-class audit on device |
| `[NFR §2.6 PII handling]` | Notes never leave device except explicit export/AI consent | Proxy log inspection for raw-note egress |
| `[NFR §3.3 Data sync integrity]` | Edits carry device log; last-writer-wins deterministic | Kill-mid-sync test, zero loss |
| `[NFR §3.4 Offline support]` | Full logging flow works offline | Airplane-mode check-in pass |
| `[NFR §4.1 VoiceOver]` | Emotion grid exposes labels in visual order | Rotor walkthrough of check-in flow |
| `[NFR §4.6 Time to first action]` | 3-tap check-in, median under 10 seconds | Analytics funnel on checkin_completed |
| `[NFR §4.7 Error message clarity]` | Every ERR names cause plus recovery | Copy review of §D messages |
| `[NFR §4.8 Touch target size]` | Smallest tappable 44pt (dots 48pt, CTA 52pt) | Layout audit at 390pt width |

---

## G. Cross-Domain References

> Mirror `PRD.md §5` UC handoffs in §G Cross-Domain References — FR system behaviors follow UC handoffs.

### G.1 Hands off TO (this domain → other)
- After FR-003 persists → system triggers streak credit in `functional-requirements/05-engagement-and-habit.md` FR-020
- After FR-004/FR-005 mutate → system flags aggregates dirty in `functional-requirements/03-insights-and-charts.md`
- After FR-003 persists with Health write on → system queues HKStateOfMind write in `functional-requirements/06-account-and-growth.md` FR-025

### G.2 Hands off FROM (other → this domain)
- After onboarding completes in `functional-requirements/06-account-and-growth.md` FR-022 → this domain's FR-001 becomes the Today-tab job
- No other inbound handoffs; this domain originates records

### G.3 Shared NFRs
- [NFR §2.1] also applies to `functional-requirements/02-history-and-journal.md`, `06-account-and-growth.md`
- [NFR §3.4] also applies to `functional-requirements/02-history-and-journal.md`, `03-insights-and-charts.md`
- [NFR §4.8] also applies to every domain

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
- [x] **[REQUIRED]** Total ERRs: 10 (§Counts)
- [x] **[REQUIRED]** Total ACs: 8 (MUST equal source UC's AC count — carry forward verbatim) (§Counts)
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
