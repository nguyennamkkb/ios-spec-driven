# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.3.0] - 2026-09-01

### Added — Concept-First 6-Step Pipeline (Project Docs Workflow v2.3)

- **Pipeline 9 bước → 6 bước**: PRD → Use Cases → **Prototype Concept + Wireframes (Creative Core)** → FR → UX Flows → Roadmap
  - Bước 3 gộp 5 giai đoạn cũ vào một lõi sáng tạo: 3A Experience Foundations → 3B Product Concept Sprint (NEW) → 3C-3F Wireframes + Prototype Sprint + UX Direction Gate → 3G UI Blueprint → 3H High-Fi
  - UI/hi-fi chạy **trước** FR: FR và UX Flows kế thừa thiết kế đã Render-Validated làm bằng chứng
  - `Project_Overview` retired — architecture/tech content hấp thụ vào PRD §7.2.1 Key Architectural Decisions (medium/large; small skip với confirm)
- **3B Product Concept Sprint (chống đóng hộp + chất riêng)**
  - `skills/project-docs-wireframes/references/concept-sprint.md` (NEW): Divergence Quota ≥3 hướng cấu trúc, Anti-Default-Pattern Checklist, traceability tới research anchor + UC coverage, Identity Statement ("chất riêng": 1 đoạn + 3 signature elements vs top-3 đối thủ), rejected-directions archive
  - `doc-templates/Prototype_Concept.md` (NEW): template project-level — selected direction + identity + directions + rejected archive + Pencil evidence + downstream bindings
  - **Concept Gate §18.6** (`mobile-ui-master` 1.6.0 → 1.7.0): weighted 100đ (Concept-Metaphor Fit 20, UC Coverage 20, Distinctiveness 20, Live-Product Potential 20, Feasibility 10, Coherence 10) + hard fails (reskin, thiếu checklist, identity generic, thiếu archive)
  - **`/pencil-ui --concept`** (`mobile-ui-pencil-renderer` 1.3.0 → 1.4.0 + `references/concept-rendering.md` NEW): render concept board `PROJECT / Concept-X / board` theo hướng; renderer KHÔNG chọn hướng thắng — user quyết, orchestrator ghi `concept_direction`
- **State schema v3** (`project-docs-state-v3`): `pencil.phase` thêm `concept`; thêm `concept_status`, `concept_review_status`, `concept_direction`; migration in-place v2→v3
- **Skills map per-step** trong command: mỗi bước liệt kê skill sử dụng (yêu cầu người dùng)
- **Tests** — `tests/test_pencil_workflow_contract.py` thêm `test_v23_concept_sprint_contract_is_consistent_across_layers` (state v3 + concept fields + §18.6 + concept-sprint.md + Prototype_Concept.md + retirement Overview); 15/15 pass

### Changed
- `commands/ios-project-docs.md` — rewrite 6 bước, 8 phân đoạn Step 3, `handoff_step = 3` cho cả 4 handoff Pencil, deprecated `--design-system` / removed `--visual-direction`
- `commands/pencil-ui.md` — 5 actions (`--concept/--lowfi/--prototype/--highfi/--review`), auto-detect route theo phase mới
- `skills/project-docs-wireframes` — Phase A Concept Sprint trước Step 0; prerequisites thêm `Prototype_Concept.md` approved; `handoff_step` 5→3
- `skills/project-docs-workflow` + `project-docs-contract` — chain table 6 bước, handoff checkpoints 3B/3C/3H, ID allocation table, loop-back rules, sub-spec triggers theo số bước mới
- `skills/project-docs-prd` + `doc-templates/PRD.md` — absorb Overview (§7.2.1 + cross-references)
- Doc-templates (UC/Wireframes/FR/UX_Flows/Roadmap/Experience_Model) — dependencies + step labels theo v2.3

### Removed (cleanup)
- `skills/project-docs-overview/` + `doc-templates/Project_Overview.md` — retired; toàn bộ tham chiếu trỏ về PRD (historical notes trong CHANGELOG giữ nguyên)

## [2.1.0] - 2026-XX-XX

### Added — Functional Prototype Sprint (Project Docs Workflow v2.2)
- **Step 5 — Functional Prototype Sprint** between Pencil Low-Fi and UX Direction Gate
  - `wireframes/0N-[slug].md §D` Function Visibility Matrix (IMMEDIATE / CONTEXTUAL / PROGRESSIVE / SECONDARY / RARE)
  - State sequence (`P0/P1/...`) with per-transition trigger, visibility change, recovery, next-state
  - Task Path (decisions, taps/gestures, mode switches, recovery cost)
  - Function Placement + Disclosure Model + Risks
  - Prototype Critique + Remove 30% + Power User stress tests
  - Prototype Comparison + existing UX Direction Gate (now uses rationale + Low-Fi + Functional Prototype evidence; "Task clarity" renamed to "Task & Function Clarity", same weight 15)
- **EI class coverage rules**: Core prototypes top 2 Low-Fi directions (mandatory); Supporting prototypes winner only when interaction is non-trivial/contextual/state-heavy/progressive/gesture-based; Commodity skips with justification
- **No new workflow ID prefix** — Prototype states use canonical `EI-XXX / Prototype-A / P<n>` names within EI scope
- **Pencil renderer** (`mobile-ui-pencil-renderer` 1.0.0 → 1.3.0)
  - 1.1.0 Resumable Step 5 / Step 8 handoffs (split lowfi/highfi review state)
  - 1.2.0 Screen Value + Anti-Boxing review (Creative Information Composition reference)
  - 1.3.0 Functional Prototype Sprint (`--prototype` action, target-specific evidence checks, `prototype_status` + `prototype_review_status` state fields)
- **Designer Brain** (`mobile-ui-master-skill` 1.4.0 → 1.6.0)
  - 1.5.0 Creative Information Composition + Screen Value Density (`references/12-creative-information-composition.md`, Container Justification, anti-boxing rules, density states)
  - 1.6.0 Functional Prototype Evidence Review (`mode=review target=prototype`, non-weighted evidence check §18.5, no new master mode)
- **Pencil UI command** (`/pencil-ui`) — new `--prototype` action + auto-detect routing
- **State schema** v2.2 — `pencil.{prototype_status, prototype_review_status, phase = "idle | lowfi | prototype | highfi | complete"}`
- **State ownership rules** — explicit skill/orchestrator/renderer boundaries; skills set `gate_passed`, orchestrator sets `approved` + `confirmed_at`, renderer sets Pencil fields
- **Tests** (untracked → tracked) — `tests/test_functional_prototype_sprint_contract.py` (5 tests) + `tests/test_pencil_workflow_contract.py` (9 tests); 14/14 pass

### Removed (cleanup)
- `doc-templates/wireframes/_wireframes-skeleton.md` — content merged inline into `project-docs-wireframes/SKILL.md §5.2` (§A Domain+Source EI / §B Divergent Concepts / §C Low-Fi Evidence / §D Functional Prototype Sprint / §E Prototype Comparison / §F UX Direction Gate / §G Approved Wireframes); all 11 references migrated
- `skills/mobile-ui-pencil-skill/` (32 files: SKILL.md, INSTALL.md, README.md, evals/, recipes/, references/, templates/) — replaced by `mobile-ui-pencil-renderer/` in v2.1; v2.2 finally removes stale files

### Fixed
- `commands/ios-project-docs.md` — aligned with v2.2 reality: added `prototype_review_status` to state schema, corrected `review_target = "prototype"` (not null) in 5E, documented renderer ownership of `prototype_status` / `prototype_review_status`, replaced invalid `phase = "none"` with `phase = "idle"`, fixed Commodity EI rule + canonical naming

## [2.0.2] - 2025-XX-XX

### Fixed
- Patch release over 2.0.1 (no functional changes recorded in CHANGELOG; documented retroactively for completeness)

## [2.0.1] - 2025-01-22

### Added
- **Enhanced PRD Market Research** (project-docs-prd skill)
  - New "Option B" AI-Assisted Discovery for users without clear direction
  - Global market opportunities research with IAP business model suggestions
  - Propose 2-3 directions with target user, problem, core action, IAP strategy

### Enhanced
- **Comprehensive Market Research Phase (Phase 2)**
  - Strict data freshness: Only 2025-2026 data (January 2025 to current)
  - Minimum 18 sources across 6 categories (was 14)
  - New "Data Range" column in Evidence Table with format `[2025-01 to 2026-XX]`
  - Data Quality Priority: Real-time app store > Platform estimates > Media > Community

### Improved
- **Academic & Industry Reports**: Queries now target 2025-2026 reports with `after:2024-12-31` filter
- **News & Tech Blogs**: All queries use date filters, publication dates verified
- **App Store Intelligence**: Enhanced Sensor Tower, AppMagic, Apptopia integration
- **Community & Social**: Reddit, HN, Product Hunt filtered for 2025-2026 content

### Data Sources
- Sensor Tower: Blog, reports, market indices, download/revenue estimates
- AppMagic: Public top charts, live rankings, market research
- Apptopia: Public charts, trending, market data/statistical models
- AppTweak: ASO insights, keyword rankings
- Direct app store analysis: iOS App Store, Google Play

## [2.0.0] - 2025-01-XX

### Major Release
- Complete architecture refactor: Agents → Skills-based workflow
- Only 1 agent remains (spec-uiux-analyzer)
- All 3 commands use skill-based workflows: /project-docs, /spec, /execute
- Total 35+ skills across all layers
- 11 document templates created

### Migration
- 16 old agents removed (project-docs: 9, spec: 6, execution: 4)
- 29 new skills created
- Commands updated: project-docs.md, spec.md, execute.md
- Enhanced contracts: project-docs-contract, spec-creation-contract, execution-contract

### Stats
- 5182 insertions(+), 6409 deletions(-)
- 72 files changed

## [1.x.x] - Earlier versions
- Initial implementation
- 3-orchestrator architecture (project-docs, spec, execution)
- Agent-based workflow