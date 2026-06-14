# Luồng Wireframes → UX Flows → Roadmap → Cross-Review → Handoff

## Tổng quan

Đánh giá tính nhất quán giữa các skill, template, contract, và quality gate trong luồng từ Wireframes đến khi bàn giao.

```
Wireframes.md          UX_Flows.md            Roadmap.md              Review
══════════════         ════════════           ════════════           ══════════
WF-XXX IDs       ────► §3 Screen Nav Flows ──► § FR→Spec→File
UX Enhancements  ────► §3.5 Enhance. Flows ──► § Traceability Matrix
Screen layouts   ────► §4 Navigation Patterns  § File Breakdown
Task Flows (UC)  ────► §2 High-Level Journeys  § Dependency Graph
Entry/exit       ────► §5 Error Handling       § GAP Analysis
                                              └───► Cross-Review ──► Handoff
```

---

## Vấn đề 1: Flows skill (10 sections) vs template (12 sections)

### Mô tả

| Nguồn | Số section | Danh sách |
|-------|------------|-----------|
| **Flows skill** (dòng 70-79) | 10 | Introduction, High-Level Journeys, Screen Navigation, UX Enhancement, Navigation Patterns, Error Handling, Loading States, Offline, Accessibility, Flow Summary |
| **Flows template** | 12 | Thêm §9 Onboarding & Tutorials, §10 Performance Considerations, §12 Future Enhancements |

### Tác động

LLM nhận được 2 tập hướng dẫn khác nhau. Skill nói "create sections 1-10", template có 12 sections. Output sẽ bị thiếu Onboarding, Performance, hoặc Future Enhancements.

### File cần sửa

| File | Hành động |
|------|-----------|
| `project-docs-flows/SKILL.md` dòng 70-79 | Thêm §9 Onboarding, §10 Performance, §12 Future vào danh sách |
| Hoặc `doc-templates/UX_Flows.md` | Bỏ §9, §10, §12 nếu không cần thiết |

---

## Vấn đề 2: gate-flows "every core screen" vs skill "every WF-XXX"

### Mô tả

| Nguồn | Văn bản |
|-------|---------|
| **Flows skill** Non-Neg #1 (dòng 19) | "**Every WF-XXX** from Wireframes.md MUST appear in at least one flow" |
| **Quality Gate** `gate-flows` (dòng 321) | "Journey Coverage: Pass/Fail (every **core screen** in a flow)" |

### Tác động

Quality gate có ngưỡng thấp hơn skill. Một tài liệu Flows có thể pass quality gate (chỉ cần "core screens") nhưng vi phạm Non-Negotiable Rule của chính skill (yêu cầu **tất cả** WF-XXX). Không biết tiêu chí nào được ưu tiên.

### File cần sửa

| File | Hành động |
|------|-----------|
| `project-docs-quality-gates/SKILL.md` dòng 321 | Đổi `every core screen` → `every WF-XXX screen` |

---

## Vấn đề 3: Flows đọc FR nhưng Workflow không liệt kê FR là dependency

### Mô tả

| Nguồn | Dependency |
|-------|-----------|
| **Flows skill** Step 1 (dòng 55) | Đọc FR để biết "feature scope" |
| **Workflow chain** (dòng 74) | "Depends on: PRD, Use_Cases, Wireframes" — **không có FR** |

### Tác động

FR không thực sự bắt buộc cho Flows (flows quan tâm đến WF screens và UX enhancements từ Wireframes). Nhưng skill nói đọc FR — nếu Workflow không bắt FR tồn tại, skill có thể chạy khi FR chưa được tạo. Kết quả: đọc file không tồn tại → lỗi.

### File cần sửa

| File | Hành động |
|------|-----------|
| `project-docs-flows/SKILL.md` dòng 55 | Ghi chú FR là "supplemental — read if available" |
| Hoặc `project-docs-workflow/SKILL.md` dòng 74 | Thêm FR vào dependency |

---

## Vấn đề 4: Roadmap skill "6 traceability mappings" nhưng chỉ có 3

### Mô tả

Roadmap skill (dòng 139-141) nói:
> "Traceability Matrix — six mappings (3 spec-level + 3 file-level)"

Nhưng thực chất chỉ có 3 cột traceability:
1. FR → Spec → File
2. UC → Spec → Screen (WF)
3. WF → Spec → Component

Các mục còn lại (GAP Report, File Breakdown, GAP Analysis) là section riêng, không phải "traceability matrix columns."

### Tác động

LLM có thể cố tạo ra 6 mapping matrix thay vì 3, gây dư thừa.

### File cần sửa

| File | Hành động |
|------|-----------|
| `project-docs-roadmap/SKILL.md` dòng 139 | Sửa `six mappings (3 spec-level + 3 file-level)` → `three mappings` |

---

## Vấn đề 5: Review skill chưa được refactor

### Mô tả

Tất cả 6 skill trong pipeline đã được refactor với cấu trúc mới:
1. `Required Skills & Files`
2. `Non-Negotiable Rules` (đầu file)
3. `When to Use / Objective / Prerequisites`
4. `Workflow`
5. `Quality Gates`
6. `Error Handling`
7. `Output Contract`

Nhưng `project-docs-review/SKILL.md` vẫn ở định dạng cũ:
- Còn `skills:` YAML frontmatter (dòng 8-10) — đã bị xóa khỏi tất cả skill khác
- Không có `Required Skills & Files` section
- `Non-Negotiable Rules` ở cuối thay vì đầu
- Không có `Error Handling` section
- Không có `Output Contract` section

### Tác động

Không nhất quán với phần còn lại của hệ thống. LLM phải xử lý 2 định dạng khác nhau khi đọc pipeline.

### File cần sửa

| File | Hành động |
|------|-----------|
| `project-docs-review/SKILL.md` | Refactor theo cấu trúc mới, xóa `skills:` YAML, thêm `Required Skills & Files`, di chuyển `Non-Negotiable Rules` lên đầu, thêm `Error Handling` + `Output Contract` |

---

## Vấn đề 6: Review "max 15 total issues" quá cứng cho large project

### Mô tả

Review skill (dòng 79): "Max 15 total issues across all severities combined"

Với large project (100+ FRs, 40+ screens, 7 tài liệu), giới hạn 15 issues có thể bỏ sót vấn đề thực sự.

### Tác động

Reviewer có thể dừng báo cáo sau khi đạt 15 issues, bỏ qua các vấn đề nghiêm trọng ở cuối pipeline.

### File cần sửa

| File | Hành động |
|------|-----------|
| `project-docs-review/SKILL.md` dòng 79 | Thêm ghi chú: "Scale up for large projects (25+ for >100 FRs)" hoặc tính cap theo project size |

---

## Vấn đề 7: Flows template §1.3 mô tả "Rounded Rectangle" không tồn tại trong Mermaid

### Mô tả

Flows template (dòng 18):
> `Rounded Rectangle: Action/Process`

Mermaid flowchart không có node shape "rounded rectangle". Các shape hợp lệ: default (rectangle), stadium (rounded), subroutine (rounded), cylindrical, circle, asymmetric, rhombus (diamond), hexagon, parallelogram, trapezoid.

### Tác động

LLM có thể cố tạo `Rounded Rectangle` node → syntax error trong Mermaid diagram.

### File cần sửa

| File | Hành động |
|------|-----------|
| `doc-templates/UX_Flows.md` dòng 18 | Đổi `Rounded Rectangle` → `Stadium/Rounded Box` hoặc xóa notation này |

---

## Vấn đề 8: Roadmap template dùng `FR-X.X` notation

### Mô tả

Roadmap template Spec Registry (dòng 43):
> `Covers (FR, UC, WF) | FR-X.X`

Format `FR-X.X` là section reference (FR section 2.1) chứ không phải FR ID (FR-012). Contract dùng format `FR-XXX`.

### Tác động

LLM có thể tạo FR ID với dấu chấm (FR-1.1, FR-2.3) không khớp với contract ID scheme.

### File cần sửa

| File | Hành động |
|------|-----------|
| `doc-templates/Project_Implementation_Roadmap.md` dòng 43 | Đổi `FR-X.X` → `FR-XXX` hoặc ghi chú rõ đây là placeholder section ref |

---

## Vấn đề 9: Flows template §3 navigation flows có field "User Action?" không khớp Mermaid

### Mô tả

Flows template dòng 103-105:
```mermaid
B --> C{User Action?}
C -->|Action 1| D[[Next Screen 1]]
```

Node `{User Action?}` là decision node nhưng tên quá chung chung. Nên là điều kiện cụ thể như `{Valid credentials?}`.

### Tác động

LLM sẽ copy-paste "User Action?" cho mọi flow, làm giảm chất lượng.

### File cần sửa

| File | Hành động |
|------|-----------|
| `doc-templates/UX_Flows.md` dòng 103 | Đổi `{User Action?}` → `{Decision condition — e.g., Valid input?}` |

---

## Tóm tắt

| # | Mức | Vấn đề | Files cần sửa |
|---|------|--------|---------------|
| 1 | 🟡 | Flows skill (10) vs template (12) sections | `project-docs-flows/SKILL.md` + `UX_Flows.md` |
| 2 | 🟡 | gate-flows "core screen" vs skill "every WF-XXX" | `project-docs-quality-gates/SKILL.md` |
| 3 | 🟡 | Flows đọc FR nhưng Workflow không có FR dependency | `project-docs-flows/SKILL.md` hoặc `project-docs-workflow/SKILL.md` |
| 4 | 🔵 | Roadmap "6 mappings" nhưng thực tế chỉ 3 | `project-docs-roadmap/SKILL.md` |
| 5 | 🟡 | Review skill chưa refactor | `project-docs-review/SKILL.md` |
| 6 | 🔵 | Review "max 15 issues" cứng | `project-docs-review/SKILL.md` |
| 7 | 🔵 | Flows template "Rounded Rectangle" không có trong Mermaid | `doc-templates/UX_Flows.md` |
| 8 | 🔵 | Roadmap template `FR-X.X` notation | `doc-templates/Project_Implementation_Roadmap.md` |
| 9 | 🔵 | Flows template "User Action?" quá chung chung | `doc-templates/UX_Flows.md` |

### Kết luận

Luồng Wireframes → Handoff có traceability chain đầy đủ (WF→Flows→Roadmap qua FR/UC/WF IDs). Các vấn đề tập trung vào:
- **Section count mismatch** giữa skill và template (Flows)
- **Quality gate wording** không khớp skill (gate-flows "core screen")
- **Review skill** chưa được refactor theo cấu trúc mới
- **Minor template issues** (Mermaid syntax, placeholder naming)
