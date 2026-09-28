# Loại bỏ Step 6b (UI/UX Analysis) khỏi Pipeline Project-Docs

## Mục tiêu

Rút gọn pipeline project-docs từ 9 steps xuống 8 steps. Step 6b (UI/UX Analysis) trở thành **standalone tool**, không còn là một phần bắt buộc của pipeline. Lý do: UI/UX Analysis là bước chuyên sâu, không phải project nào cũng cần. Việc tách nó ra giúp pipeline gọn hơn và cho phép gọi độc lập khi cần.

```
Trước:  1→2→3→4→5→6→6b→7→8(Completion)
Sau:    1→2→3→4→5→6→7→8(Completion)
```

---

## Vấn đề hiện tại

Step 6b nằm giữa UX Flows (Step 6) và Roadmap (Step 7), làm:
- Tăng số bước pipeline từ 7 lên 9 (kém gọn)
- Bắt buộc mọi project phải qua UI/UX Analysis dù không cần
- Step 6b tạo thư mục `design-ui/` với 5-7 file phân tích chuyên sâu — quá nặng cho project nhỏ
- Description command file vẫn liệt kê "UI/UX Analysis" dù không phải ai cũng dùng

---

## Phạm vi ảnh hưởng

Chỉ **2 file** cần sửa. Các skill `uiux-analysis-workflow` và `uiux-analysis-contract` được **giữ lại** để dùng độc lập.

| File bị ảnh hưởng | Số vị trí |
|-------------------|-----------|
| `commands/ios-project-docs.md` | 5 |
| `skills/project-docs-workflow/SKILL.md` | 3 |
| **Tổng** | **8** |

---

## Triển khai chi tiết

### File 1: `commands/ios-project-docs.md`

| # | Dòng | Hành động | Trước | Sau |
|---|------|-----------|-------|-----|
| 1 | 2 | Sửa frontmatter description | `...Wireframes, UX Flows, UI/UX Analysis, Roadmap` | `...Wireframes, UX Flows, Roadmap` |
| 2 | 10 | Sửa số step | `## Workflow: 9 Steps in Order` | `## Workflow: 8 Steps in Order` |
| 3 | 26 | Xóa row khỏi chain table | `\| 6b \| UI/UX Analysis \| none \| \`uiux-analysis-workflow\` \| ... \|` | Xóa toàn bộ dòng |
| 4 | 67-77 | Xóa toàn bộ section | `### Step 6b: UI/UX Analysis (after Step 6 approved)` (11 dòng) | Xóa toàn bộ |
| 5 | 79 | Sửa prerequisite text | `### Step 7: ... (after Step 6b approved)` | `### Step 7: ... (after Step 6 approved)` |

### File 2: `skills/project-docs-workflow/SKILL.md`

| # | Dòng | Hành động | Trước | Sau |
|---|------|-----------|-------|-----|
| 1 | 26 | Xóa khỏi PREREQUISITES | `15. \`{{IDE_CONFIG_DIR}}skills/uiux-analysis-workflow/SKILL.md\` (for Step 6b, when UI/UX Analysis is needed)` | Xóa toàn bộ dòng |
| 2 | 28 | Sửa số file | `Only after reading all 15 files, proceed with the workflow below.` | `Only after reading all 14 files, proceed with the workflow below.` |
| 3 | 75 | Xóa khỏi Document Chain | `\| 6b \| (UI/UX Analysis) \| uiux-analysis-workflow \| (gates for design-ui files) \| Wireframes \| none \|` | Xóa toàn bộ dòng |

---

## Không cần sửa

| File | Lý do |
|------|-------|
| `project-docs-contract/SKILL.md` | Không reference Step 6b hay UI/UX Analysis |
| `project-docs-quality-gates/SKILL.md` | 6 design-ui gates (`gate-design-system`, `gate-screen-analysis`, `gate-micro-interactions`, `gate-accessibility`, `gate-consistency`, `gate-analysis-summary`) vẫn giữ nguyên — chúng hoạt động độc lập khi `uiux-analysis-workflow` được gọi |
| `uiux-analysis-workflow/SKILL.md` | **Giữ lại** — vẫn dùng được như standalone tool |
| `uiux-analysis-contract/SKILL.md` | **Giữ lại** — vẫn là contract cho workflow độc lập |

---

## Kết quả sau triển khai

```
Pipeline mới (8 steps):
  Step 1: PRD.md
  Step 2: Project_Overview.md
  Step 3: Use_Cases.md
  Step 4: Functional_Requirements.md
  Step 5: Wireframes.md
  Step 6: UX_Flows.md
  Step 7: Project_Implementation_Roadmap.md
  Step 8: Completion

Standalone tools (gọi độc lập khi cần):
  - uiux-analysis-workflow    (phân tích UI/UX chuyên sâu)
  - project-docs-review       (cross-review toàn bộ tài liệu)
```
