# Review Luồng Project Docs (sau cleanup Cross-Review/Handoff)

## Tóm tắt

Sau khi loại bỏ Cross-Review và Handoff khỏi pipeline project-docs (xem `REMOVE_CROSS_REVIEW_HANDOFF.md`), tiến hành review lại luồng để phát hiện các vấn đề còn sót. Tổng cộng 7 issues phát hiện qua nhiều round review, trong đó:
- 3 issues cần sửa (consistency trong workflow skill)
- 2 issues cần sửa (scaling metric + indentation)
- 1 issue deferred (out of scope — SPEC_WORKFLOW_GUIDE.md)
- 1 confirmed clean (OPENCODE files)

**Trạng thái pipeline hiện tại (7 doc + 1 sub-step + 1 completion):**
```
1. PRD → 2. Project_Overview → 3. Use_Cases → 4. Functional_Requirements
→ 5. Wireframes → 6. UX_Flows → 6b. UI/UX Analysis → 7. Project_Implementation_Roadmap
→ Step 8: Completion
```

---

## Vấn đề 1: "10 Steps" trong commands/ios-project-docs.md:10

### Mô tả

| Vị trí | Nội dung hiện tại | Đếm thực tế |
|---|---|---|
| `commands/ios-project-docs.md:10` | `## Workflow: 10 Steps in Order` | 9 (1, 2, 3, 4, 5, 6, 6b, 7, 8) |

### Tác động

- LLM hoặc user đọc command file sẽ thấy "10 Steps" nhưng đếm chỉ được 9
- Step counting sai — gây confusion khi check progress
- Có thể là leftover từ lúc còn Cross-Review + Handoff (9 + 2 - 2 = 9, hoặc 10 bao gồm cả completion)

### Đề xuất

| File | Dòng | Trước | Sau |
|---|---|---|---|
| `commands/ios-project-docs.md` | 10 | `## Workflow: 10 Steps in Order` | `## Workflow: 9 Steps in Order` |

---

## Vấn đề 2: UI/UX Analysis (6b) thiếu trong workflow skill Document Chain

### Mô tả

| Nguồn | Có 6b? |
|---|---|
| `commands/ios-project-docs.md` chain table (line 18-27) | ✓ Có row 6b |
| `skills/project-docs-workflow/SKILL.md` Document Chain table (line 68-74) | ✗ Không có |
| `skills/project-docs-workflow/SKILL.md` PREREADIS (line 8-26) | ✗ Không list `uiux-analysis-workflow/SKILL.md` |

### Tác động

- Command file (user-facing) có 6b, workflow skill (orchestrator) không có
- LLM đọc workflow skill sẽ không invoke uiux-analysis-workflow cho Step 6b
- Hai files describe cùng pipeline nhưng khác structure → inconsistency

### Đề xuất

**File: `skills/project-docs-workflow/SKILL.md`**

1. **Document Chain table (sau line 73):** Thêm row 6b
```markdown
| 6b | (UI/UX Analysis) | uiux-analysis-workflow | (gates for design-ui files) | Wireframes | none |
| 7 | Project_Implementation_Roadmap.md | project-docs-roadmap | gate-roadmap | all above | Project_Implementation_Roadmap.md |
```

2. **PREREADIS (sau line 25):** Thêm line 15
```markdown
15. `{{IDE_CONFIG_DIR}}skills/uiux-analysis-workflow/SKILL.md` (for Step 6b, when UI/UX Analysis is needed)
```

3. **PREREADIS "Only after reading all 14 files" → "all 15 files"** (nếu thêm 1 file)

---

## Vấn đề 3: "Step 7: Completion" numbering lẫn lộn trong workflow skill

### Mô tả

| Vị trí | Nội dung | Vấn đề |
|---|---|---|
| `skills/project-docs-workflow/SKILL.md:74` | `\| 7 \| Project_Implementation_Roadmap.md \|` | Step 7 = Roadmap |
| `skills/project-docs-workflow/SKILL.md:99` | `### Step 7: Completion` | Step 7 = Completion (trùng!) |

### Tác động

- Step 7 dùng cho 2 thứ khác nhau trong cùng file
- LLM confused khi xử lý: "Tôi đang ở Step 7 nào — Roadmap hay Completion?"
- Command file dùng `### Step 8: Completion` (line 85) → khác workflow

### Đề xuất

**File: `skills/project-docs-workflow/SKILL.md`**

| Dòng | Trước | Sau |
|---|---|---|
| 99 | `### Step 7: Completion` | `### Step 8: Completion` |
| 100 | (text below) | giữ nguyên |

---

## Vấn đề 4: shared/SPEC_WORKFLOW_GUIDE.md còn Cross-Review + Handoff (DEFER)

### Mô tả

| Vị trí | Nội dung |
|---|---|
| `shared/SPEC_WORKFLOW_GUIDE.md:121` | `8. Runs cross-review (consistency + traceability) and proposes fixes` |
| `shared/SPEC_WORKFLOW_GUIDE.md:129` | `**Handoff rule**:` |

### Tác động

- File `SPEC_WORKFLOW_GUIDE.md` describe **broader orchestration** (không chỉ project-docs pipeline)
- Có thể là optional/best-practice cross-review tại level cao hơn (sau khi cả spec execution)
- Cập nhật file này **ngoài scope** của plan cleanup pipeline

### Đề xuất

- **Defer:** Đánh dấu file này cần review riêng
- Plan tương lai: xem xét SPEC_WORKFLOW_GUIDE.md có cần align với pipeline mới không

---

## Vấn đề 5: shared/OPENCODE_AGENTS.md + OPENCODE_COMMANDS.md clean

### Mô tả (informational)

Các file shared/OPENCODE_*.md được scan và **không có stale pipeline references**. Chỉ có `SPEC_WORKFLOW_GUIDE.md` (Issue 4) cần xem xét.

### Đề xuất

- Không cần sửa
- Confirm: pipeline cleanup không ảnh hưởng đến OPENCODE_AGENTS.md và OPENCODE_COMMANDS.md

---

## Vấn đề 6: Flows scaling — Contract vs Skill dùng metrics khác nhau

### Mô tả

So sánh scaling counts cho "Flows" giữa 3 nguồn:

| Nguồn | Small | Medium | Large | Metric |
|---|---|---|---|---|
| `project-docs-contract/SKILL.md:124,127,131` | "Flows: 3-5" | "Flows: 6-10" | "Flows: 10+" | **Ambiguous** (không rõ metric nào) |
| `project-docs-flows/SKILL.md:125-127` | "2-3 journeys" | "3-5 journeys" | "5+ journeys" | High-level journeys |
| `doc-templates/UX_Flows.md:85-87` | "2-3 journeys" | "3-5 journeys" | "5+ journeys" | High-level journeys (match skill) |
| `doc-templates/UX_Flows.md:121-123` | "3-5 detailed flows" | "6-10 flows" | "10+ flows" | Per-screen nav flows |

### Tác động

- Contract "Flows" (3-5/6-10/10+) match với template §3 "per-screen detailed flows" nhưng KHÔNG match với skill "high-level journeys" (2-3/3-5/5+)
- Nếu LLM/agent hiểu Contract "Flows" = "high-level journeys" → sẽ tạo 3-5 journeys khi skill muốn 2-3 → count off 50%
- Nếu hiểu "Flows" = "per-screen detailed flows" → match contract nhưng template §2 lại conflict với §3
- Template UX_Flows.md dùng 2 hệ số khác nhau (journeys vs detailed flows) cho 2 sections → không nhất quán

### Đề xuất

**File: `skills/project-docs-contract/SKILL.md`**

Đổi tên cột "Flows" → "Per-Screen Nav Flows" trong 3 dòng scaling:
```diff
- - Use Cases: 10-18 | FRs: 12-25 | Screens: ≥12 (incl. modals/overlays) | Flows: 3-5 | Phases: 1-2
+ - Use Cases: 10-18 | FRs: 12-25 | Screens: ≥12 (incl. modals/overlays) | Per-Screen Nav Flows: 3-5 | Phases: 1-2

- - Use Cases: 20-35 | FRs: 50-100 | Screens: ≥25 (incl. modals/overlays) | Flows: 6-10 | Phases: 2-4
+ - Use Cases: 20-35 | FRs: 50-100 | Screens: ≥25 (incl. modals/overlays) | Per-Screen Nav Flows: 6-10 | Phases: 2-4

- - Use Cases: 35+ | FRs: 100+ | Screens: ≥40 (incl. modals/overlays) | Flows: 10+ | Phases: 4+
+ - Use Cases: 35+ | FRs: 100+ | Screens: ≥40 (incl. modals/overlays) | Per-Screen Nav Flows: 10+ | Phases: 4+
```

Thêm 1 dòng note giải thích sự khác biệt với skill (sau line 134, sau Large scaling):
```markdown
> **Flows metric scope:** The "Per-Screen Nav Flows" count above is the **target** for detailed screen-to-screen navigation flows (per-template §3). The `project-docs-flows` skill additionally defines a "High-Level Journeys" count (2-3 / 3-5 / 5+ for Small/Medium/Large) — these are separate metrics, not duplicates.
```

---

## Vấn đề 7: Workflow PREREQUISITES indentation lệch

### Mô tả

`project-docs-workflow/SKILL.md` lines 8-14 có indentation lệch:

```
 8. `{{IDE_CONFIG_DIR}}skills/project-docs-prd/SKILL.md`     ← 1 space
 9. `{{IDE_CONFIG_DIR}}skills/project-docs-overview/SKILL.md`
10. `{{IDE_CONFIG_DIR}}skills/project-docs-uc/SKILL.md`
  11. `{{IDE_CONFIG_DIR}}skills/project-docs-fr/SKILL.md`    ← 3 spaces
  12. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/SKILL.md`
  13. `{{IDE_CONFIG_DIR}}skills/project-docs-flows/SKILL.md`
  14. `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/SKILL.md`
  
  Only after reading all 14 files, proceed with the workflow below.   ← 2 spaces
```

### Tác động

- 7 entries đầu (1-7) cho templates, không bị indent lệch
- 4 entries sau (11-14) bị indent thừa 2 spaces
- "Only after reading" line cũng bị indent thừa
- Visual inconsistency; có thể do edit trước (xóa line `project-docs-review`)

### Đề xuất

**File: `skills/project-docs-workflow/SKILL.md`**

Xóa 2 spaces thừa ở lines 11-14 và dòng "Only after reading":

```diff
-  11. `{{IDE_CONFIG_DIR}}skills/project-docs-fr/SKILL.md`
+ 11. `{{IDE_CONFIG_DIR}}skills/project-docs-fr/SKILL.md`
-  12. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/SKILL.md`
+ 12. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/SKILL.md`
-  13. `{{IDE_CONFIG_DIR}}skills/project-docs-flows/SKILL.md`
+ 13. `{{IDE_CONFIG_DIR}}skills/project-docs-flows/SKILL.md`
-  14. `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/SKILL.md`
+ 14. `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/SKILL.md`
-  
+ 
-  Only after reading all 14 files, proceed with the workflow below.
+ Only after reading all 14 files, proceed with the workflow below.
```

---

## Tóm tắt

| # | Vấn đề | File | Mức | Trạng thái |
|---|---|---|---|---|
| 1 | "10 Steps" sai | `commands/ios-project-docs.md:10` | 🟡 Count | Cần sửa |
| 2 | 6b missing từ workflow skill | `skills/project-docs-workflow/SKILL.md` | 🟡 Consistency | Cần sửa |
| 3 | "Step 7: Completion" trùng numbering | `skills/project-docs-workflow/SKILL.md:99` | 🔵 Minor | Cần sửa |
| 4 | SPEC_WORKFLOW_GUIDE.md còn cross-review/handoff | `shared/SPEC_WORKFLOW_GUIDE.md` | 🔵 Out of scope | Defer |
| 5 | OPENCODE_AGENTS/COMMANDS clean | (none) | ✓ Confirmed | Không sửa |
| 6 | Flows scaling metric không rõ (Contract vs Skill) | `skills/project-docs-contract/SKILL.md` | 🟡 Metric | Cần sửa |
| 7 | Workflow PREREQUISITES indentation lệch | `skills/project-docs-workflow/SKILL.md` | 🔵 Formatting | Cần sửa |

### Kết luận

Pipeline project-docs giờ clean 7-step với 1 sub-step (6b) và 1 completion (Step 8). Tổng cộng **6 issues cần sửa** (1, 2, 3, 6, 7 — trong đó 2, 3, 7 cùng file workflow skill), **1 issue defer** (Issue 4 — SPEC_WORKFLOW_GUIDE.md), **1 confirmed clean** (Issue 5). Các issues đều là consistency/formatting nhỏ — dễ sửa, không ảnh hưởng logic. Issue 4 (SPEC_WORKFLOW_GUIDE) deferred cho plan riêng.
