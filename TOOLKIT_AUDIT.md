# Toolkit Audit Report — Command / Skill / Template

> **Ngày tạo:** 2026-07-29
> **Phạm vi:** Bộ command, skill, doc-template, validator, design token mà AI đọc để tạo tài liệu cho ứng dụng iOS.
> **Mục đích:** Catalog hóa điểm mạnh & điểm yếu để cải tiến lần lượt. Mỗi issue có ID để track.
> **Phiên bản dự án:** `ios-spec-driven-installer` v2.0.2, branch `update/usecase`.

---

## Executive Summary

Bộ toolkit có kiến trúc **contract-driven** xuất sắc (slug 1:1 alignment, WF-XXX binding, Feature Explosion ≥3 UCs, reaction catalog citation) — đây là tư duy hiếm thấy trong không gian spec-driven AI coding. Tuy nhiên đang có **3 vấn đề nguy hiểm cần fix sớm**:

1. **README EN lệch nghiêm trọng** so với thực tế (vẫn nói "7 skills + 7 agents" trong khi template có 33 skills + 1 agent).
2. **Validators (2400+ LOC) không có test** — bất kỳ refactor nào cũng có rủi ro silent regression.
3. **Gap iOS-specific HOW** — chính `DOC_DEPTH_EVALUATION.md` (58 KB) thừa nhận pipeline tốt WHAT/WHY/WHEN nhưng thiếu SwiftUI skeleton, ViewModel spec, NavigationStack, XCTest, StoreKit 2, App Intents.

Ngoài ra còn **15 vấn đề dài hạn** cần cải thiện dần (template drift, hook silent fail, chỉ 1 Ask agent, không có feedback loop, v.v.).

---

## Methodology

Khảo sát được thực hiện qua:
- Đọc toàn bộ 10 file `.py` trong `src/ios_spec_driven_installer/` (~2900 LOC).
- Đọc tất cả 33 SKILL.md trong `templates/content/skills/`.
- Đọc 5 commands + 8 master doc-templates + 15 skeleton files.
- Đọc 5 validators với 60+ checks tổng cộng.
- Đọc `DOC_DEPTH_EVALUATION.md` (58 KB), `README.md`, `README.vi.md`.
- Git log 5 commit gần nhất: 187 files changed, +10.080/-30.329 dòng.

Phân loại severity: **CRITICAL** (block user/adoption) · **HIGH** (ảnh hưởng lớn) · **MEDIUM** (giảm chất lượng) · **LOW** (nice-to-have).

---

## ĐIỂM MẠNH (đáng giữ, đáng học hỏi)

### S-01 · Contract-Driven Architecture ⭐ Điểm nổi bật nhất

- **Slug 1:1 alignment** xuyên suốt 5 file (`use-cases/01-auth.md` ↔ `functional-requirements/01-auth.md` ↔ `wireframes/01-auth.md` ↔ `ux-flows/01-auth.md` ↔ `roadmap/01-auth.md`).
- **WF-XXX binding contract** — ID màn hình gán ở UC §0.4 phải dùng verbatim ở Wireframes/Flows/Roadmap.
- **AC verbatim carry-forward** — text AC từ UC phải xuất hiện y nguyên trong FR (check `check_fr_ac_verbatim` trong `validate_project_docs.py`).

**Bài học:** Hợp đồng càng cụ thể (đến từng ký tự), AI càng ít bịa. Pattern nên nhân rộng.

### S-02 · Feature Explosion ≥3 UCs per PRD feature

Ép LLM phân rã chi tiết thay vì gộp mơ hồ. Tránh "feature nguyên khối", phát hiện edge cases sớm, tạo coverage matrix UC↔Screen có ý nghĩa.

**Bài học:** Ép AI "over-decompose" là chiến lược tốt — dễ merge lại, khó tách ra.

### S-03 · Reaction Catalog + Citation bắt buộc §X.Y

`_actions-catalog.md` chuẩn hóa vocabulary (modal/inline/haptic/transition/recovery). Mọi UC **phải cite §X.Y**.

Chống LLM bịa pattern ("sẽ có một modal bounce animation"), tạo DSL domain-specific cho UI/UX.

**Áp dụng tương tự:** `_nfr-catalog.md`, `_app-wide-patterns.md` (cho wireframes/flows).

### S-04 · Split-by-domain from start

Quyết định kiến trúc: 1 PRD feature → 5 file markdown (~200-500 dòng mỗi cái). Sub-spec rule tự động (>5 High FRs / >15 FRs / >500 dòng → split). Master file chỉ là **index**, không chứa content.

**Bài học:** "Monolithic intermediate" là anti-pattern. Chia nhỏ để AI dễ đọc/diff/refactor.

### S-05 · Hệ thống Validator deterministic + LLM-judged

5 scripts, 2400+ LOC, 60+ checks:
- 22 checks trong `validate_project_docs.py` (slug alignment N-way, ID sequence, coverage, AC verbatim).
- 10 checks G1-G10 cho dependency graph (Kahn's algorithm no-cycle, ≤3 specs/phase).
- 10 checks L1-L10 cho visual/Mermaid (canonical color regex, syntax).
- Severity levels CRITICAL/MAJOR/MINOR → exit codes 0/1/2/3.

**Điểm mạnh:** Tư duy CI/CD cho tài liệu. Các bộ khác (Notion AI, Linear AI) thường chỉ validate structure, không validate semantic.

### S-06 · Mermaid color-coding chuẩn

`MERMAID_CANONICAL_HEX = {#90EE90,#FFB6C1,#87CEEB,#FFE4B5,#DDA0DD,#D3D3D3}` cho 6 trạng thái (success/error/info/warning/special/neutral). Lint check đảm bảo mọi flowchart dùng đúng hex.

**Bài học:** Ràng buộc visual representation bằng regex giúp AI output đồng nhất.

### S-07 · State machine cho Spec workflow

`draft_requirements → approved_requirements → draft_design → approved_design → draft_tasks → approved_tasks → executed`.

Tường minh, dễ hook vào IDE để đảm bảo user confirm trước khi next.

### S-08 · Hook auto-update task status

`templates/content/hooks/update_task_status.py` (201 LOC) — PostToolUse hook phát hiện file `.swift` được edit → tự đối sánh với `tasks.md` registry → tự set `[x]`.

**Closed-loop automation** hiếm thấy trong các bộ AI coding toolkit khác.

### S-09 · Multi-IDE từ cùng 1 template source

Cùng `templates/content/**` ship cho Claude/OpenCode/Trae. Chỉ `formats/<ide>/*` khác nhau. → **DRY cao**, bảo trì dễ.

### S-10 · 11 Design Token files + forced selection

`DESIGN_TOKEN_*.json` cho 11 style archetypes (FUNCTIONAL_MINIMALISM, NEOMORPHISM, NEOBRUTALISM, BENTO_GRID, AURORA_GRADIENTS, GLASSMORPHISM, TYPOGRAPHIC_DRIVEN, CARDS_LAYERING, MOTION_FIRST, DARK_MODE_FIRST, SOFT_SKEUOMORPHISM).

Wireframes skill phải **chọn 1 trước** rồi mới tạo screen.

**Bài học:** Có nhiều lựa chọn + ép quyết định sớm = output nhất quán hơn.

---

## ĐIỂM YẾU (catalog theo ID để cải tiến lần lượt)

### 🔴 CRITICAL — Fix ngay

#### I-01 · README EN lệch nghiêm trọng so với thực tế

**Severity:** CRITICAL
**File:** `README.md` (root)
**Effort:** 2-4 giờ

**Mô tả:** README EN vẫn mô tả:
- "7 Specialized Skills" — thực tế có 33 skills trong `templates/content/skills/`
- "7 Workflow Agents" — thực tế chỉ còn 1 agent (`agents/ask.md`)
- Tên skill cũ: `dev-spec-driven`, `ios-architecture`, `ios-components`, `ios-ui-ux`, `ios-debug`, `mcp-xcode`, `mcp-figma` — đã được thay thế bằng `project-docs-*`, `spec-*`, `execution-*`, `pencil-design`.

**Hậu quả:** User mới đọc README EN sẽ hiểu sai hoàn toàn về sản phẩm. Đây là **first-impression failure**.

**Cách fix:**
1. Cập nhật README EN bám sát README VI (vì VI đã được tái cấu trúc đúng).
2. Cấu trúc đề xuất: Overview → 3 orchestrators → 4 modes → 33 skills catalog (chia 6 nhóm) → 5 commands → 5 validators → 11 design tokens → Multi-IDE.
3. Loại bỏ mọi reference đến 7-skills/7-agents model.

**Tiêu chí done:**
- README EN mô tả 3 orchestrators giống README VI.
- README EN liệt kê đúng 33 skills theo 6 nhóm.
- README EN liệt kê 5 commands, 5 validators.

---

#### I-02 · Validators không có unit test

**Severity:** CRITICAL
**File:** `templates/content/scripts/{validate_project_docs,validate_traceability,validate_dependency_graph,validate_agent_compatibility,lint_visual}.py` (tổng ~2400 LOC)
**Effort:** 1-2 ngày

**Mô tả:** 2400+ LOC Python validation logic không có bất kỳ unit test nào. Bất kỳ refactor nào (đổi tên field, đổi regex Mermaid canonical hex, đổi slug alignment algorithm) đều có rủi ro silent regression.

So sánh: chỉ cần ~150-300 LOC `pytest fixtures/test_validate_*.py` là đủ happy-path + edge-case cho 5 validators.

**Cách fix:**
1. Tạo `templates/content/scripts/tests/` với:
   - `test_validate_project_docs.py` — test mỗi check ID (1 happy + 1 fail mỗi check).
   - `test_validate_traceability.py` — test cho clean chain + broken references.
   - `test_validate_dependency_graph.py` — test Kahn's no-cycle, ≤3 specs/phase.
   - `test_validate_agent_compatibility.py` — test frontmatter parse.
   - `test_lint_visual.py` — test Mermaid regex, archetype, density.
2. Thêm `pytest.ini` hoặc `[tool.pytest]` vào `pyproject.toml`.
3. Thêm CI workflow `.github/workflows/test-validators.yml` chạy trên PR.

**Tiêu chí done:**
- ≥80% coverage cho 5 validators.
- CI fail khi validator bị break.

---

#### I-03 · Gap iOS-specific HOW (DOC_DEPTH_EVALUATION đã thừa nhận)

**Severity:** CRITICAL
**File:** `DOC_DEPTH_EVALUATION.md` đã liệt kê; skill thiếu: `templates/content/skills/ios-architecture/`, `ios-components/`, `ios-ui-ux/`
**Effort:** 1-2 tuần

**Mô tả:** Chính tài liệu nội bộ (58 KB) thừa nhận pipeline tốt **WHAT/WHY/WHEN** nhưng chưa đủ **HOW cho iOS cụ thể**:
- SwiftData/Core Data schema (chỉ có AC cho "lưu trữ local", không có schema spec)
- SwiftUI component skeleton (chỉ có archetype, không có skeleton code)
- ViewModel/state specifications (không có template `@Observable`, `@State`, `@Binding`)
- NavigationStack và typed routes (không có `Route<T>` enum pattern)
- XCTest/XCUITest specifications (không có test skeleton)
- Asset catalog specifics (không có `Assets.xcassets` directory map)
- `Info.plist` permissions (không có permission template)
- `PrivacyInfo.xcprivacy` (chưa đề cập)
- StoreKit 2 (Tier 3, chưa có skill)
- Widgets, Live Activities, App Intents (Tier 3, chưa có skill)
- Sign in with Apple, APNs (Tier 3, chưa có skill)

**Hiện trạng:** Wireframes.md chỉ mô tả "vùng", "archetype", "density" — không có skeleton SwiftUI view để AI copy/edit.

**Cách fix (đề xuất chia tier):**

**Tier 1 (1 tuần):** Đóng gap thiết yếu
1. Thêm `templates/content/doc-templates/swiftui-skeleton.md` — SwiftUI View skeleton theo archetype (Discovery/Action/Consumption/Management/Social).
2. Thêm `templates/content/doc-templates/viewmodel-spec.md` — `@Observable` ViewModel pattern với `@State`, `@Binding`, async streams.
3. Thêm `templates/content/doc-templates/navigation-routes.md` — `enum Route: Hashable` + `NavigationStack(path: $router.path)`.
4. Cập nhật `skills/ios-architecture/SKILL.md` trỏ tới 3 skeleton mới.

**Tier 2 (1 tuần):** Validation + tests
5. Thêm `templates/content/doc-templates/xctest-spec.md` — XCTest skeleton, property-based testing gắn vào property ID (P1, P2).
6. Thêm section "Asset catalog map" trong `Wireframes.md` skeleton → liệt kê `.xcassets` cần tạo.
7. Thêm `Info.plist permissions` section trong `Project_Overview.md` template.

**Tier 3 (2 tuần):** Nâng cao
8. StoreKit 2 skill mới: `skills/ios-storekit/SKILL.md` + skeleton cho IAP flow.
9. App Intents skill mới: `skills/ios-appintents/SKILL.md` + Shortcuts integration.
10. Widgets + Live Activities skill: `skills/ios-widgets/SKILL.md`.

**Tiêu chí done:**
- `DOC_DEPTH_EVALUATION.md` Tier 1/2 checklist đánh dấu ✅.
- Ít nhất 5 SwiftUI skeleton template cho 5 archetypes.
- ViewModel + NavigationStack skeleton có validator riêng.

---

### 🟠 HIGH — Fix trong ngắn hạn

#### I-04 · Hook silent fail + chỉ support `.swift`

**Severity:** HIGH
**File:** `templates/content/hooks/update_task_status.py` (201 LOC)
**Effort:** 0.5 ngày

**Mô tả:**
1. Hook có try/except cuối cùng nuốt mọi lỗi để "không chặn flow". User **không bao giờ biết** hook có chạy đúng hay không.
2. Auto-detect chỉ trigger với file path kết thúc `.swift`. Nếu user code bằng Kotlin Multiplatform (`.kt`), Flutter (`.dart`), React Native (`.tsx`) → hook không hoạt động.

**Cách fix:**
1. Ghi log vào `<config-dir>/logs/hooks.log` (mỗi lần chạy: timestamp, action, target, result).
2. Thêm CLI command `ios-spec-driven hook-status` để user check hook health.
3. Mở rộng extension allowlist: `.swift`, `.kt`, `.dart`, `.tsx`, `.ts`, `.js`. Hoặc đọc `spec.lang` từ spec metadata.
4. Khi không match → log warning thay vì silent return.

**Tiêu chí done:**
- Log file tồn tại và có entries.
- Multi-language auto-detect.

---

#### I-05 · `.claude/` (và `.opencode/`, `.trae/`) không git-track được

**Severity:** HIGH
**File:** `.gitignore` line 59
**Effort:** Hướng dẫn user

**Mô tả:** `.gitignore` chứa `/.claude/`, `/.opencode/`, `/.mcp.json`. User commit tài liệu (`Use_Cases.md`, `Functional_Requirements.md`, ...) nhưng commit **không có workflow file** (skill activation, hook config, commands).

Khi mất IDE local hoặc onboard thành viên mới → không thể reproduce workflow từ git history.

**Cách fix:**
1. Hướng dẫn user commit `commands/` và `specs/` (không phải `skills/` vì là stock).
2. Thêm `commands/README.md` khuyến nghị track.
3. Hoặc: cung cấp CLI flag `--install-mode=git-friendly` chỉ copy commands + specs, không copy stock skills.
4. Cập nhật `installer.py` để print warning khi `.gitignore` chứa `/.claude/`.

**Tiêu chí done:**
- Document rõ nên commit folder nào.
- CLI có flag hỗ trợ track commands/specs.

---

#### I-06 · Thiếu canonical examples (good vs bad)

**Severity:** HIGH
**File:** Tất cả SKILL.md
**Effort:** 2-3 ngày/skill

**Mô tả:** Mỗi SKILL.md mô tả format và quy tắc, nhưng **không có file ví dụ** so sánh UC tốt vs UC dở, FR tốt vs FR dở.

`stop-slop` skill có 3 references files (`examples.md`, `phrases.md`, `structures.md`) — đây là pattern nên copy cho mọi skill.

**Cách fix:**
1. Với mỗi skill trong 3 orchestrator (`project-docs-uc`, `project-docs-fr`, `project-docs-wireframes`, `project-docs-flows`, `project-docs-roadmap`, `spec-requirements`, `spec-design`, `spec-tasks`), thêm folder `references/`:
   - `examples/good-*.md` — ví dụ đạt chuẩn.
   - `examples/bad-*.md` — ví dụ sai (để AI học negative pattern).
   - `anti-patterns.md` — catalog lỗi thường gặp.
2. Cập nhật `validate_project_docs.py` để detect "anti-pattern markers" trong output.

**Tiêu chí done:**
- 5 skill chính có `references/examples/{good,bad}-*.md`.
- Validator flag được anti-pattern markers.

---

#### I-07 · Sub-spec rule không tự động thực thi

**Severity:** HIGH
**File:** `validate_project_docs.py` (chỉ check `check_master_line_count` và `line_count`)
**Effort:** 1 tuần

**Mô tả:** Quy tắc "Sub-spec: >5 High FRs OR >15 FRs OR >500 dòng → split" — nhưng không có script nào **thực hiện split hoặc đề xuất split**. AI phải tự quyết định cách chia, dễ tạo file không đối xứng.

**Cách fix:**
1. Thêm check `check_sub_split_recommendation` vào `validate_project_docs.py`:
   - Đọc `wireframes/0N-[slug].md`, count FRs, count lines.
   - Nếu vượt threshold → output `MINOR` warning + đề xuất slug con (`0N-[slug]-{a,b}.md`).
2. Thêm CLI mode `--auto-split` (sandbox) — generator file mới không touch file cũ.
3. Document quy tắc slug hierarchy trong `project-docs-contract/SKILL.md`.

**Tiêu chí done:**
- Validator đề xuất split khi vượt threshold.
- `project-docs-contract` có section "Slug hierarchy rules".

---

#### I-08 · Validators chỉ check structure, không check semantic

**Severity:** HIGH
**File:** Tất cả validators
**Effort:** 1-2 tuần

**Mô tả:**
- "≥3 UCs per feature" — LLM dễ dàng sinh 3 UCs lặp lại thay vì 3 UCs phân biệt.
- "≥6 states per screen" — LLM có thể list 6 states copy-paste.
- Không có check semantic: "3 UCs có overlap >50% không?", "6 states có trạng thái trùng không?".

→ Validator bắt structure, không bắt **substance**.

**Cách fix:**
1. Thêm `--llm-judge` mode cho `validate_project_docs.py`: gọi LLM với prompt "đánh giá UC-001, UC-002, UC-003 có overlap >50% không?".
2. Cache kết quả trong `.project-docs-state.json` để không gọi lại.
3. Document cost vs benefit trong `project-docs-quality-gates/SKILL.md`.

**Tiêu chí done:**
- `--llm-judge` mode hoạt động end-to-end.
- Có baseline đo overlap giữa các UCs.

---

### 🟡 MEDIUM — Cải thiện dần

#### I-09 · Hardcoded thresholds không adaptive

**Severity:** MEDIUM
**File:** `validate_project_docs.py`, `validate_dependency_graph.py`, `lint_visual.py`
**Effort:** 3-5 ngày

**Mô tả:** Các threshold hardcode:
- ≤3 specs/phase (G4)
- >5 High FRs / >15 FRs / >500 dòng → split
- ≥3 UCs per PRD feature
- ≥6 states per screen
- ≥12/25/40 screens theo size tier

Hoạt động cho app trung bình nhưng:
- **App 3 screens** vẫn phải tuân thủ "≥6 states per screen" → over-engineering.
- **App 100 screens** vẫn giới hạn "≤3 specs/phase" → 33+ phases.
- **PRD 50 features** → split-by-domain cực kỳ nặng.

**Cách fix:**
1. Cho phép user override thresholds trong `.project-docs-state.json`:
   ```json
   {
     "size": "large",
     "overrides": {
       "specs_per_phase_max": 5,
       "states_per_screen_min": 4
     }
   }
   ```
2. Validator đọc override trước khi dùng default.
3. Document overrides trong `project-docs-quality-gates/SKILL.md`.

**Tiêu chí done:**
- Validator tôn trọng override.
- Documented override schema.

---

#### I-10 · Mermaid color codes quá rigid

**Severity:** MEDIUM
**File:** `templates/content/scripts/lint_visual.py` (hằng số `MERMAID_CANONICAL_HEX`)
**Effort:** 1 ngày

**Mô tả:** 6 hex color cố định. Designer muốn thêm màu thứ 7 (warning) → phải update cả skill, validator, tài liệu. Không có cơ chế override.

**Cách fix:**
1. Cho phép user define `MERMAID_HEX_CUSTOM` trong `.project-docs-state.json`.
2. Validator merge default + custom.

**Tiêu chí done:**
- Custom colors qua file config.

---

#### I-11 · README VI ≠ README EN ≠ SKILL content (lệch ngôn ngữ)

**Severity:** MEDIUM
**File:** `README.md`, `README.vi.md`, tất cả SKILL.md (toàn tiếng Anh)
**Effort:** 1-2 tuần (ongoing)

**Mô tả:** User Việt đọc README VI rồi vào skill sẽ thấy "context switch" sang tiếng Anh. Không có message tiếng Việt trong runtime skill.

**Cách fix:**
1. Thêm header comment tiếng Việt vào đầu mỗi SKILL.md quan trọng (5 dòng tóm tắt).
2. Cho phép skill output tiếng Việt khi user prompt tiếng Việt (`project-docs-uc` đã có thể detect).
3. Document behavior trong README.

**Tiêu chí done:**
- 5 skill chính có VI summary header.
- Output skill theo ngôn ngữ user.

---

#### I-12 · Pencil-design integration chưa đầy đủ

**Severity:** MEDIUM
**File:** `templates/content/skills/pencil-design/SKILL.md`, wireframes template
**Effort:** 1 tuần

**Mô tả:** `pencil-design` skill tồn tại nhưng:
- `wireframes.md` template vẫn text-only.
- Không có script để convert wireframes → `.pen` file.
- Không có validator kiểm tra "wireframes đã được convert sang Pencil chưa".

**Cách fix:**
1. Thêm `templates/content/scripts/wireframes_to_pencil.py` — đọc `wireframes/0N-*.md`, sinh `.pen` skeleton.
2. Hoặc: thêm section "Pencil mapping" trong `_wireframes-skeleton.md` (A→G sections map sang layers).
3. Validator mới `check_pencil_sync` trong `lint_visual.py`.

**Tiêu chí done:**
- Wireframes có thể convert sang .pen skeleton.
- Validator kiểm tra drift giữa md và .pen.

---

#### I-13 · Thiếu feedback loop telemetry

**Severity:** MEDIUM
**File:** Toàn bộ toolkit
**Effort:** 2 tuần

**Mô tả:** Sau khi user ship app, không có cơ chế:
- Telemetry: feature nào estimate sai, UC nào bị miss.
- Postmortem: PRD nào có AC sai.
- Improve: cập nhật skill dựa trên actual usage.

Chỉ là push-based (maintainer → user), không có pull-based (user → maintainer).

**Cách fix:**
1. Thêm optional `--telemetry on` mode trong CLI (off by default vì privacy).
2. Thu thập: validate failures, hook triggers, command usage.
3. Cung cấp `ios-spec-driven report-usage` để user review local stats.

**Tiêu chí done:**
- Telemetry opt-in hoạt động.
- Local stats report có ý nghĩa.

---

#### I-14 · Chỉ có 1 Ask agent — thiếu chuyên biệt hóa

**Severity:** MEDIUM
**File:** `templates/content/agents/`
**Effort:** 1 tuần

**Mô tả:** `agents/ask.md` duy nhất là read-only research agent. Không có:
- `code-reviewer`
- `test-writer`
- `refactor-planner`
- `debugger`

So sánh: Claude Code mặc định có Explore, Plan, general-purpose, statusline-setup. Skill-based toolkit đã chọn bỏ agent ecosystem nhưng **không thay thế bằng gì tương đương**.

**Cách fix:**
1. Thêm 3 agent files: `agents/{researcher,planner,reviewer}.md`.
2. Cập nhật `commands/` trỏ tới agent mới khi phù hợp.
3. Document trong `AGENT_COMPATIBILITY_CHECKLIST.md`.

**Tiêu chí done:**
- 3 agents mới hoạt động qua commands.
- Commands tận dụng agent chuyên biệt.

---

#### I-15 · Sub-spec depth >2 chưa có guidance

**Severity:** MEDIUM
**File:** `validate_dependency_graph.py` (G9), `project-docs-roadmap/SKILL.md`
**Effort:** 3-5 ngày

**Mô tả:** G9 check "sub-spec depth ≤2". Nhưng nếu PRD có 20 features, mỗi feature có 3 sub-specs → depth 3-4. Không tài liệu nào hướng dẫn xử lý case này.

**Cách fix:**
1. Document pattern "Phase grouping" trong `project-docs-roadmap/SKILL.md`:
   - Depth 1 = phase.
   - Depth 2 = spec (một PRD feature = một spec).
   - Depth 3 = sub-spec (phân nhánh trong spec).
   - Depth 4+ = chưa hỗ trợ — khuyến nghị tách phase.
2. Update G9 để warning (không fail) cho depth 3, fail cho depth 4+.

**Tiêu chí done:**
- Documented pattern.
- Validator warning vs fail đúng chỗ.

---

### 🟢 LOW — Nice to have

#### I-16 · Không có rollback khi validator fail

**Severity:** LOW
**Effort:** 1 ngày

Nếu `validate_project_docs.py all` exit code 2 (MAJOR), không có:
- Báo cáo fix tự động (auto-fix mode).
- Diff suggestion.
- Snapshot pre-validation để revert.

**Fix đề xuất:** Thêm `--snapshot` flag tạo `.project-docs-state.json.snapshot-{timestamp}` trước khi validate.

---

#### I-17 · Template drift — không version pinning

**Severity:** LOW
**Effort:** 1 tuần

User install v2.0.2 nhận template snapshot. Maintainer update template sau 1 tháng → user cũ **không có cách nâng cấp** ngoài reinstall (sẽ mất customizations).

**Fix đề xuất:** Thêm `templates/manifest.json` với version per-skill. CLI command `ios-spec-driven upgrade --skill <name>` cho từng skill.

---

#### I-18 · Lint visual chưa kiểm tra WCAG

**Severity:** LOW
**Effort:** 2-3 ngày

Wireframes có section "Accessibility" trong `_app-wide-patterns.md` nhưng lint_visual.py không enforce:
- Color contrast ratio.
- Touch target size.
- Screen reader labels.

**Fix đề xuất:** Thêm checks L11-L13 trong `lint_visual.py`.

---

#### I-19 · Test execution không tự động chạy

**Severity:** LOW
**Effort:** 2 ngày

`execution-verify` skill yêu cầu user chạy test manually. Không có CLI auto-run.

**Fix đề xuất:** Thêm script `templates/content/scripts/run_spec_tests.py` đọc `tasks.md`, gọi `xcodebuild test` cho mỗi task.

---

#### I-20 · Workflow CLI interactive prompt không nhất quán

**Severity:** LOW
**Effort:** 0.5 ngày

`cli.py` chỉ prompt IDE selection khi install (line ~80-90). Uninstall không prompt. Status không prompt. → User phải nhớ flag.

**Fix đề xuất:** Consistent prompt UX cho mọi subcommand.

---

## PRIORITY ROADMAP

### Sprint 1 (tuần này) — Quick wins
- [ ] **I-01** Đồng bộ README EN với thực tế (2-4 giờ)
- [ ] **I-04** Hook silent fail + multi-language (0.5 ngày)
- [ ] **I-20** Consistent CLI prompt UX (0.5 ngày)

### Sprint 2 (tuần sau) — Test infrastructure
- [ ] **I-02** Unit test cho 5 validators (1-2 ngày)
- [ ] **I-09** Adaptive thresholds (3-5 ngày)

### Sprint 3 (2 tuần) — iOS gap Tier 1
- [ ] **I-03a** SwiftUI skeleton template theo 5 archetypes
- [ ] **I-03b** ViewModel + NavigationStack spec template
- [ ] **I-03c** Cập nhật `ios-architecture/SKILL.md` trỏ tới skeleton

### Sprint 4 (1 tháng) — iOS gap Tier 2 + documentation
- [ ] **I-03d** XCTest spec template
- [ ] **I-06** Canonical examples cho 5 skill chính
- [ ] **I-05** Document git-track strategy

### Sprint 5 (ongoing) — Long-term improvements
- [ ] **I-07** Auto-split recommendation
- [ ] **I-08** LLM-judge semantic checks
- [ ] **I-10** Custom Mermaid colors
- [ ] **I-11** Vietnamese skill headers
- [ ] **I-12** Pencil integration sync
- [ ] **I-13** Telemetry opt-in
- [ ] **I-14** 3 specialized agents
- [ ] **I-15** Depth >2 pattern
- [ ] **I-16 / I-17 / I-18 / I-19** Other LOW items

---

## TỔNG KẾT

| Severity | Count | Tổng effort |
|---|---:|---:|
| CRITICAL | 3 | ~2 tuần |
| HIGH | 5 | ~3 tuần |
| MEDIUM | 7 | ~6 tuần |
| LOW | 5 | ~1 tuần |
| **Tổng** | **20** | **~12 tuần** |

### Top 3 nên làm ngay (đã chọn):
1. **I-01** Đồng bộ README EN (2-4 giờ) — first impression.
2. **I-02** Unit test validators (1-2 ngày) — bảo vệ refactor.
3. **I-03** Đóng gap iOS Tier 1 (1-2 tuần) — gap lớn nhất theo chính tài liệu nội bộ thừa nhận.

### Top 3 nên làm dài hạn:
1. **I-17** Template version manifest + upgrade path.
2. **I-13** Feedback loop telemetry.
3. **I-11** Multi-language skill content (ít nhất VI/EN song song).

---

## Phụ lục · File mapping

| Concern | Files |
|---|---|
| Build/ship | `pyproject.toml`, `MANIFEST.in`, `uv.lock`, `README.md`, `README.vi.md` |
| CLI + installer | `src/ios_spec_driven_installer/cli.py`, `installer.py`, `__init__.py` |
| Templates ship đến user | `templates/.mcp.json`, `templates/formats/{claude,opencode,trae}/*`, `templates/content/{skills,commands,scripts,hooks,shared,doc-templates,agents}/` |
| Validators | `templates/content/scripts/{validate_project_docs,validate_traceability,validate_dependency_graph,lint_visual,validate_agent_compatibility}.py` |
| Hook | `templates/content/hooks/update_task_status.py` |
| Docs nội bộ | `DOC_DEPTH_EVALUATION.md`, `CLAUDE.md`, `AGENTS.md` |

---

*File này sẽ được cập nhật mỗi khi 1 issue được xử lý. Mỗi issue có ID ổn định (I-01 → I-20) để reference trong commit message và PR.*