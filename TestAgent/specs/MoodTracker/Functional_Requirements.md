# MoodTracker — Functional Requirements
> **Master Index** — read first. Detail lives in `./functional-requirements/`.
> NFR vocabulary: `./functional-requirements/_nfr-catalog.md`.
> FR ↔ UC traceability: `./functional-requirements/_fr-uc-traceability.md`.
> Source Product Truth: `PRD.md §5` (must be approved first).
---
## §0. Document Conventions
| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `FR-XXX` | Functional Requirement | Sequential, never renumbered | FR-001 |
| `NFR-XXX` | Non-Functional Requirement | Cited from `_nfr-catalog.md §X.Y` | NFR via §1.1 |
| `BR-XXX.Y` | Business Rule | `.Y` = rule index for that FR | BR-007.2 |
| `VR-XXX.Y` | Validation Rule | `.Y` = rule index for that FR | VR-007.1 |
| `ERR-XXX.Y` | Error Scenario | `.Y` = error index for that FR | ERR-007.1 |
| `AC-XXX.Y` | Acceptance Criterion (EARS) | Carried forward verbatim from UC | AC-007.1 |
| `UC-XXX` | Source Use Case | Reference to `PRD.md §5 Product Truth` | UC-007 |
**Stable IDs**: once assigned, never change. New items get new IDs, no renumbering.
**Catalog citations** (mandatory):
- Every FR's NFR mapping cites `_nfr-catalog.md §X.Y` (e.g., `[NFR §1.2 API response time]`)
- Every FR's user-facing error path cites `use-cases/_actions-catalog.md §X.Y` (e.g., `[Alert §1.1]`)
---
## §1. Project Meta
| Field | Value |
|-------|-------|
| Project Name | MoodTracker |
| Project Size | Medium (5-10 features) |
| Total UCs (source) | 25 |
| Total FRs | 25 |
| Total BRs | 50 |
| Total VRs | 50 |
| Total ERRs | 46 |
| Total ACs (carried forward) | 41 |
| Total NFRs (cited) | 25 distinct §X.Y citations |
| Total Domains | 6 |
| Source PRD | `.agents/specs/MoodTracker/PRD.md` |
| Source Product Truth | `PRD.md §5` (must be approved before this) |
| Last Updated | 2026-10-04 |
| Status | Draft |
---
## §2. Domain Map
> One FR domain per PRD feature group. **Slug MUST match the corresponding `wireframes/0N-[slug].md` slug 1:1**.
| # | FR File | Source | # FRs | # BRs | # VRs | # ERRs | # ACs | Owner |
|---|---------|--------|-------|-------|-------|--------|-------|-------|
| 01 | `functional-requirements/01-check-in-and-logging.md` | `PRD.md §5` Check-In and Logging | 5 | 10 | 10 | 10 | 8 | Tech Lead |
| 02 | `functional-requirements/02-history-and-journal.md` | `PRD.md §5` History and Journal | 4 | 8 | 8 | 8 | 5 | Tech Lead |
| 03 | `functional-requirements/03-insights-and-charts.md` | `PRD.md §5` Insights and Charts | 5 | 10 | 10 | 8 | 6 | Tech Lead |
| 04 | `functional-requirements/04-ai-guidance.md` | `PRD.md §5` AI Guidance | 4 | 8 | 8 | 8 | 9 | Tech Lead |
| 05 | `functional-requirements/05-engagement-and-habit.md` | `PRD.md §5` Engagement and Habit | 3 | 6 | 6 | 4 | 5 | Tech Lead |
| 06 | `functional-requirements/06-account-and-growth.md` | `PRD.md §5` Account and Growth | 4 | 8 | 8 | 8 | 8 | Tech Lead |
**Reading order** = PRD feature-group order (PRD §5).
---
## §3. Reading Order
New reader: `../PRD.md` §5 → `../Feature_Screen.md` (`FS-XXX`) → matching `0N-[slug].md` §B → `_nfr-catalog.md` → `_fr-uc-traceability.md` §6.
Agents: this file §1 + §2 → `_nfr-catalog.md` (cache) → `_fr-uc-traceability.md` §1 → **only** the matching `0N-[slug].md` → `PRD.md §5` (selective).
**DO NOT** load every domain file — read only the matching per-domain file (selective-read).
---
## §4. Cross-Cutting Files
| File | Purpose | Maintained by |
|------|---------|----------------|
| `./functional-requirements/_nfr-catalog.md` | Canonical NFR vocabulary (Performance, Security, Reliability, Usability, Scalability) | Tech Lead (shared) |
| `./functional-requirements/_fr-skeleton.md` | 7-section reference template for any `0N-*.md` domain file | `project-docs-fr` agent |
| `./functional-requirements/_fr-uc-traceability.md` | UC → FR, FR → UC, alignment, NFR coverage, AC verification | `project-docs-fr` orchestrator |
| `./functional-requirements/_layout-leakage-audit.md` | Layout Leakage audit: 100% KEEP, dark-pattern screen | `project-docs-fr` agent |
---
## §5. Checklist
> Self-verify AFTER writing each per-domain file. Unchecked item = ask user, never invent.
### ✅ Checklist (self-verify — unchecked = ask user, never invent)
#### Master Index Structural
- [x] **[REQUIRED]** Master file ≤ 200 lines (this file) (§5)
- [x] **[REQUIRED]** §0 Document Conventions includes ALL ID schemes: FR-XXX, NFR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y (§5)
- [x] **[REQUIRED]** §1 Project Meta filled: counts (UCs/FRs/BRs/VRs/ERRs/ACs/NFRs/Domains), source PRD, source Product Truth (PRD §5) (§5)
- [x] **[REQUIRED]** §2 Domain Map: one row per FR file, paired with PRD §5 UC group (slug 1:1 visible) (§5)
- [x] **[REQUIRED]** §6 NFR Summary: per-app selection table from `_nfr-catalog.md` (§5)
#### Coverage Rules (the most critical checks)
- [x] **[REQUIRED]** Every FR has `Source UC:` field pointing to valid UC-XXX in `PRD.md §5` (§5)
- [x] **[REQUIRED]** Every UC in `PRD.md §5` has ≥ 1 FR in matching `functional-requirements/0N-[slug].md §B` (NO orphan UCs or orphan FRs) (§5)
- [x] **[REQUIRED]** Total FR count ≥ Total UC count (every UC has ≥ 1 FR; complex UCs may produce 2-3 FRs) (§5)
- [x] **[REQUIRED]** Slug 1:1 match between `functional-requirements/0N-[slug].md` and the PRD §5 feature-group slug (same index `0N`, same slug) (§5)
#### AC Carry-Forward (critical invariant)
- [x] **[REQUIRED]** Every FR's `Acceptance Criteria` matches source UC's `AC-XXX.Y` **character-identical** (including WHEN/IF/THEN/WHERE keywords, whitespace, punctuation) (§5)
- [x] **[REQUIRED]** Verified via `_fr-uc-traceability.md §6` AC Carry-Forward Verification table — all rows show ✓ (§5)
- [x] **[REQUIRED]** Total AC count in FR = Total AC count in source UC (no additions, no omissions) (§5)
#### NFR & Reaction Citations (catalog discipline)
- [x] **[REQUIRED]** Every FR's `NFRs Satisfied` cites ≥ 1 `_nfr-catalog.md §X.Y` (with measurable target) (§5)
- [x] **[REQUIRED]** Every FR's user-facing `Error Handling` cites `use-cases/_actions-catalog.md §X.Y` (§5)
- [x] **[REQUIRED]** Every FR with a system error path cites `_nfr-catalog.md §X.Y` in `Error Handling` (e.g., §3.5 Retry strategy); validation-only FRs carry no system path and are exempt — FR-001 (routing/validation), FR-002, FR-004, FR-009, FR-011, FR-017, FR-018, FR-022 (permission soft-block) (§5)
- [x] **[REQUIRED]** NO invented NFR patterns (only base catalog or Extension Log entries) (§5)
- [x] **[REQUIRED]** NO invented reaction patterns (§5)
#### IDs & Sequence
- [x] **[REQUIRED]** FR-XXX sequential within each domain file (no gaps, no duplicates globally) (§5)
- [x] **[REQUIRED]** BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y use `.Y` correctly (sub of parent FR) (§5)
- [x] **[REQUIRED]** AC-XXX.Y matches source UC's AC-XXX.Y verbatim (no renumbering) (§5)
#### Per-Domain File Structural (each `functional-requirements/0N-*.md`)
- [x] **[REQUIRED]** All 9 sections A→G populated (with B bis + B ter for FR-specific matrices) (§5)
- [x] **[REQUIRED]** §A.2 Scope Boundary declares IN / OUT (handoff to other domains) (§5)
- [x] **[REQUIRED]** §B Functional Requirements: each FR has ALL fields: Source UC, Priority (matches UC), Description, Input, Processing, Output, BR, VR, ERR, AC, NFRs Satisfied, Screens Touched (§5)
- [x] **[REQUIRED]** §B bis Component Behavior Matrix: rows for every multi-screen FR expression (§5)
- [x] **[REQUIRED]** §B ter Context-Dependent Behaviors: ≥ 2 rows per High-priority FR (states, contexts) (§5)
- [x] **[REQUIRED]** §C Validation & Business Rules Index: BR + VR tables complete (§5)
- [x] **[REQUIRED]** §D Error Scenarios Index: ERR table complete (§5)
- [x] **[REQUIRED]** §E Acceptance Criteria Index: AC table with testable flag + status (§5)
- [x] **[REQUIRED]** §F NFR Mapping: which NFRs this domain satisfies, with test approach (§5)
- [x] **[REQUIRED]** §G Cross-Domain References: Hands off TO + FROM + Shared NFRs (§5)
### Suggested checks (non-blocking)
- [x] **[OPTIONAL]** Every FR's Priority matches source UC's Priority (High→P0, Medium→P1, Low→P2) — no override
- [x] **[OPTIONAL]** Every High-priority FR has ≥ 2 context-dependent behavior rows in §B ter
- [x] **[OPTIONAL]** Every multi-screen FR appears in §B bis Component Behavior Matrix
- [x] **[OPTIONAL]** Total BRs / VRs / ERRs are indexed in §C and §D of each domain file
- [x] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs OR >500 lines (split into folder)
- [x] **[OPTIONAL]** AC carry-forward verbatim (no rewriting, no "fixing")
### Cross-Document (downstream consumers)
- [x] **[REQUIRED]** Wireframes (Step 6) will mirror `0N-[slug].md` file names (slug 1:1 with this set) (§5)
- [x] **[REQUIRED]** Wireframes will use Source FR cite in §B for each screen (§5)
- [x] **[REQUIRED]** Roadmap (Step 8) will use FR-XXX in spec `Covers` field (§5)
- [x] **[REQUIRED]** NFR Summary in §6 will be cited by Roadmap and downstream specs (§5)
---
## §6. NFR Summary
> Full NFR catalog in `./functional-requirements/_nfr-catalog.md`. This is the per-app selection.
| NFR (cite catalog §X.Y) | Selected? | Test approach |
|--------------------------|-----------|---------------|
| `[NFR §1.1 App launch time]` | Yes | Cold start under 1.5 seconds |
| `[NFR §1.2 API response time]` | Yes | p95 insight and purchase probes |
| `[NFR §1.3 Screen render time]` | Yes | First-paint and recompute probes |
| `[NFR §1.5 Search response]` | Yes | 2-year corpus query timing |
| `[NFR §1.6 Offline action queue]` | Yes | Offline queue then reconnect |
| `[NFR §2.1 Data at rest]` | Yes | Protection-class audit |
| `[NFR §2.2 Data in transit]` | Yes | TLS version check |
| `[NFR §2.3 Authentication]` | Yes | Sign in with Apple test |
| `[NFR §2.6 PII handling]` | Yes | Egress and payload inspection |
| `[NFR §2.7 Compliance]` | Yes | GDPR drill |
| `[NFR §3.1 Crash-free rate]` | Yes | Crash dashboard |
| `[NFR §3.3 Data sync integrity]` | Yes | Kill-mid-write tests |
| `[NFR §3.4 Offline support]` | Yes | Airplane-mode passes |
| `[NFR §3.5 Retry strategy]` | Yes | Forced-failure retry tests |
| `[NFR §3.6 Backup & restore]` | Yes | New-device restore test |
| `[NFR §4.1 VoiceOver]` | Yes | Rotor walkthroughs |
| `[NFR §4.2 Dynamic Type]` | Yes | AX5 rendering pass |
| `[NFR §4.3 Color contrast]` | Yes | Chart palette AA audit |
| `[NFR §4.6 Time to first action]` | Yes | Funnel plus timed onboarding |
| `[NFR §4.7 Error message clarity]` | Yes | Error copy review |
| `[NFR §4.8 Touch target size]` | Yes | Layout audit at 390pt |
| `[NFR §5.3 Data volume]` | Yes | 1,500-entry stress test |
| `[NFR §5.5 Memory]` | Yes | 90-day peak-memory probe |
| `[NFR §5.6 Battery]` | Yes | Background drain measure |
| `[NFR §5.7 Observability]` | Yes | Cost and latency dashboard |
Selection based on app type — see `_nfr-catalog.md` "Selection by App Type" table.
---
## §7. Sub-Spec Rule (Large Domains)
> Any FR domain with **>5 high-priority FRs** OR **>15 total FRs** must split into a sub-spec folder. No domain triggered it (max 4 High in domain 02, max 5 total in domains 01 and 03, all files under 500 lines). IDs stay globally unique if a split ever lands; `_fr-uc-traceability.md §3` records it.
---
## §8. Document Version
**Version**: 2.0 (split-by-domain from the start). **Last Updated**: 2026-10-04. **Status**: Draft.
**Dependencies**: `PRD.md` §5 approved, `Design_Direction.md` §§1–3 approved, `wireframes/` (design evidence).
**Sister files**: `./functional-requirements/_nfr-catalog.md`, `_fr-skeleton.md`, `_fr-uc-traceability.md`, `0N-*.md`.
**Slug alignment rule**: `functional-requirements/0N-[slug].md` slug matches `wireframes/0N-[slug].md` slug 1:1.
