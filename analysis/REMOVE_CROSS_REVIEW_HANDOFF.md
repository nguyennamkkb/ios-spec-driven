# Loại bỏ Cross-Review & Handoff khỏi Pipeline

## Mục tiêu

Rút gọn pipeline project-docs từ 9 bước xuống 7 bước. Kết thúc ở Roadmap, hiển thị completion summary rồi dừng. `project-docs-review` vẫn giữ lại như standalone tool (không bị xóa).

```
Trước:  PRD → Overview → UC → FR → Wireframes → Flows → Roadmap → Cross-Review → Handoff
Sau:    PRD → Overview → UC → FR → Wireframes → Flows → Roadmap → [completion summary + dừng]
```

---

## Vấn đề cần giải quyết

1. Cross-Review là bước thừa — mỗi document đã có quality gate riêng kiểm tra traceability, orphan IDs, placeholders
2. Handoff là bước trống — chỉ hiển thị summary và gợi ý `/ios-spec`, có thể gộp vào cuối Roadmap step
3. `project-docs-review` reference xuyên suốt pipeline gây phình to không cần thiết
4. Một số "handoff footer" và "cross-review gate" text còn sót trong quality-gates skill

---

## Kế hoạch Triển khai

### File 1: `project-docs-contract/SKILL.md`

| # | Dòng | Hành động | Trước | Sau |
|---|------|-----------|-------|-----|
| 1 | 4 | Sửa description | `...plus Roadmap and Cross-Review...` | `...plus Roadmap...` |
| 2 | 28-30 | Xóa 3 dòng | Steps 8, 9, 10 | — |
| 3 | 38 | Xóa dòng | `- Cross-Review happens after Roadmap, before final approval.` | — |
| 4 | 98 | Sửa text | `fail the cross-review gate` | `fail the quality gate` |
| 5 | 227 | Sửa Non-Neg #8 | `...cross-review result.` | `...quality gate result.` |

### File 2: `project-docs-workflow/SKILL.md`

| # | Dòng | Hành động | Trước | Sau |
|---|------|-----------|-------|-----|
| 1 | 4 | Sửa description | `...from PRD through cross-review.` | `...from PRD through Roadmap.` |
| 2 | 26 | Xóa dòng | `15. \`project-docs-review/SKILL.md\`` | — |
| 3 | 28 | Sửa text | `all 15 files` | `all 14 files` |
| 4 | 76-77 | Xóa 2 dòng chain table | Rows 8 (Cross-Review) và 9 (Handoff) | — |
| 5 | 102-109 | Xóa section | `### Step 8: Cross-Review` toàn bộ | — |
| 6 | 111-116 | Thay section | `### Step 9: Handoff` | `### Step 8: Completion` (summary + `/ios-spec` gợi ý) |
| 7 | 179-182 | Sửa Output Contract | `After handoff, present:` | `After Roadmap is approved, present:` |

### File 3: `project-docs-roadmap/SKILL.md`

| # | Dòng | Hành động | Trước | Sau |
|---|------|-----------|-------|-----|
| 1 | 20 | Xóa dòng | `5. \`project-docs-review/SKILL.md\` — Cross-review...` | — |
| 2 | 156-158 | Xóa section | `### Step 8: Cross-Review` toàn bộ | — |

### File 4: `project-docs-quality-gates/SKILL.md`

| # | Dòng | Hành động | Trước | Sau |
|---|------|-----------|-------|-----|
| 1 | 40 | Sửa text | `...ready for handoff` | `...ready` |
| 2 | 46 | Sửa text | `...blocks handoff` | `...blocks progression` |
| 3 | 129 | Đổi tên heading | `##### Handoff Footer` | `##### Delivery Footer` |

### File 5: `project-docs-lifecycle/SKILL.md`

| # | Dòng | Hành động | Trước | Sau |
|---|------|-----------|-------|-----|
| — | — | **Không cần sửa** | Không reference Cross-Review hay Handoff | — |

### File 6: `project-docs-review/SKILL.md`

| # | Dòng | Hành động |
|---|------|-----------|
| 1 | 34 | Sửa `When to Use`: xóa "Before the Handoff step" |
| 2 | 36 | Sửa `When to Use`: xóa "During \`project-docs-workflow\` Step 8 (Cross-Review)" |
| 3 | 99 | Sửa: "blocks delivery. Must fix before handoff" → "blocks delivery. Must fix" |

File này **giữ lại** để dùng độc lập khi user gọi trực tiếp.

---

## Tóm tắt

| File | Số vị trí cần sửa |
|------|------------------|
| `project-docs-contract/SKILL.md` | 5 |
| `project-docs-workflow/SKILL.md` | 7 |
| `project-docs-roadmap/SKILL.md` | 2 |
| `project-docs-quality-gates/SKILL.md` | 3 |
| `project-docs-review/SKILL.md` | 3 |
| **Tổng** | **20 chỉnh sửa trên 5 file** |

### Kết quả sau khi triển khai

- Pipeline: **7 bước** (PRD → Overview → UC → FR → Wireframes → Flows → Roadmap)
- Sau Roadmap: completion summary + gợi ý `/ios-spec` → dừng
- `project-docs-review` vẫn dùng được như standalone tool, không nằm trong pipeline
- Không file nào bị xóa
