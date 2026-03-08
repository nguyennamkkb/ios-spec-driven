<a id="readme-top"></a>

[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]

<div align="center">
  <h1 align="center">Bộ Công Cụ Phát Triển iOS Theo Spec</h1>
  <p align="center">
    <a href="README.md">English</a> | Tiếng Việt
    <br />
    <br />
    Bộ workflow hướng sản xuất cho Claude Code và OpenCode.
    <br />
    Đi từ ý tưởng đến triển khai với bộ tài liệu rõ ràng: requirements -> design -> tasks -> code.
    <br />
    <br />
    <a href="https://github.com/nguyennamkkb/ios-spec-driven"><strong>Xem tài liệu »</strong></a>
    <br />
    <br />
    <a href="https://github.com/nguyennamkkb/ios-spec-driven/issues">Báo lỗi</a>
    ·
    <a href="https://github.com/nguyennamkkb/ios-spec-driven/issues">Đề xuất tính năng</a>
  </p>
</div>

<details>
  <summary>Mục lục</summary>
  <ol>
    <li><a href="#gioi-thieu">Giới thiệu</a></li>
    <li><a href="#vi-sao-hieu-qua">Vì sao hiệu quả</a></li>
    <li><a href="#kien-truc-3-orchestrator">Kiến trúc 3-Orchestrator</a></li>
    <li><a href="#cac-che-do-workflow">Các chế độ workflow</a></li>
    <li><a href="#bo-cong-cu-ban-nhan-duoc">Bộ công cụ bạn nhận được</a></li>
    <li><a href="#bat-dau-nhanh">Bắt đầu nhanh</a></li>
    <li><a href="#san-pham-dau-ra">Sản phẩm đầu ra</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#lien-he">Liên hệ</a></li>
  </ol>
</details>

## Giới thiệu

Nhiều phiên làm việc với AI bị giảm chất lượng ở bước handoff: yêu cầu chưa rõ, quyết định thiết kế rồi rạc, và khó kiểm tra tính đúng đắn khi triển khai.

Bộ toolkit này đưa vào một mô hình thực thi có kỷ luật cho đội iOS:

- xác định outcome trước khi code
- chuyển outcome thành bộ spec có cấu trúc
- liên kết task triển khai với acceptance criteria
- thực thi theo chuẩn chung và checkpoint review

Toolkit hỗ trợ cả dự án mới lẫn phát triển tính năng trên codebase hiện có.

<p align="right">(<a href="#readme-top">lên đầu trang</a>)</p>

## Vì sao hiệu quả

- **Kiến trúc 3-Orchestrator** cung cấp điểm handoff rõ ràng giữa định nghĩa dự án, tạo spec và triển khai
- **Spec có thể truy vết** giữa requirements, design và tasks
- **Chuẩn dùng lại được** cho architecture, UI components, testing và execution
- **Hỗ trợ 2 IDE** với chuyển đổi template tự động cho Claude Code và OpenCode
- **Workflow dựa trên agent** giúp tiến độ nhất quán giữa các thành viên

<p align="right">(<a href="#readme-top">lên đầu trang</a>)</p>

## Kiến trúc 3-Orchestrator

Toolkit được tổ chức xoay quanh **3 Primary Orchestrators** quản lý các giai đoạn khác nhau của vòng đợi phát triển:

```
┌─────────────────────────────────────────────────────────────────┐
│                    WORKFLOW 3-ORCHESTRATOR                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────┐    ┌──────────────────┐    ┌─────────────┐│
│  │ Project Docs      │───>│ Spec Creation    │───>│ Execution   ││
│  │ Orchestrator      │    │ Orchestrator     │    │ Orchestrator││
│  └──────────────────┘    └──────────────────┘    └─────────────┘│
│           │                       │                      │       │
│           ▼                       ▼                      ▼       │
│    PRD → Overview          requirements          implementation │
│    Use Cases → FR          design.md               verification  │
│    Wireframes → UX Flows   tasks.md                  archive     │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Trách nhiệm từng Orchestrator

| Orchestrator | Giai đoạn | Output | Invoke |
|--------------|-----------|--------|--------|
| `project-docs-orchestrator` | Định nghĩa dự án | PRD + 5 tài liệu dự án | `project-docs-*-creator` agents |
| `spec-orchestrator` | Spec tính năng | requirements + design + tasks | `spec-creator-*` agents |
| `execution-orchestrator` | Triển khai | Code hoạt động + tests | `executor-*` agents |

### Handoff giữa các Orchestrator

Các orchestrator tự động handoff cho nhau khi hoàn thành:

1. **Project Docs → Spec**: Sau khi hoàn thành PRD + 5 docs, đề xuất tạo feature spec đầu tiên
2. **Spec → Execution**: Sau khi requirements + design + tasks được duyệt, đề xuất bắt đầu triển khai
3. **Execution → Archive**: Sau khi implementation được xác minh, đề xuất archive hoặc chuyển sang feature tiếp theo

<p align="right">(<a href="#readme-top">lên đầu trang</a>)</p>

## Các chế độ workflow

### Chế độ 1: Tài liệu dự án đầy đủ (dự án mới)

Dùng khi bắt đầu từ ý tưởng và cần bộ tài liệu có cơ sở thị trường trước khi triển khai.

```text
@project-docs-orchestrator Create complete documentation for [tên dự án]
```

Ví dụ:

```text
@project-docs-orchestrator Create complete documentation for fitness tracking app
```

**Workflow:**
1. PRD (nghiên cứu thị trường, đối thủ, phạm vi MVP)
2. Project_Overview.md (tầm nhìn, kiến trúc)
3. Use_Cases.md (user stories)
4. Functional_Requirements.md (đặc tả tính năng)
5. Wireframes.md (UI mockups)
6. UX_Flows.md (user journeys)

### Chế độ 2: Spec tính năng (dự án hiện có)

Dùng để tạo spec khả thi cho tính năng trước khi triển khai.

```text
@spec-orchestrator Create spec for [tên tính năng]
```

Ví dụ:

```text
@spec-orchestrator Create spec for user-authentication feature
```

**Workflow:**
1. requirements.md (user stories, acceptance criteria)
2. design.md (kiến trúc, components)
3. tasks.md (checklist triển khai)

### Chế độ 3: Triển khai tính năng

Dùng khi spec đã hoàn thành và sẵn sàng triển khai.

```text
@execution-orchestrator Implement [tên tính năng]
```

Ví dụ:

```text
@execution-orchestrator Implement user-authentication in autopilot mode
```

**Workflow:**
1. Kiểm tra spec readiness
2. Thực thi tasks (chế độ autopilot hoặc manual)
3. Chạy phase gates (build, test, traceability)
4. Xác minh triển khai
5. Archive hoặc chuyển sang feature tiếp theo

### Chế độ 4: Triển khai nhanh (thay đổi nhỏ)

Lối tắt cho tính năng nhỏ không cần workflow spec đầy đủ.

```text
@executor-quick Implement [mô tả tính năng nhỏ]
```

<p align="right">(<a href="#readme-top">lên đầu trang</a>)</p>

## Bộ công cụ bạn nhận được

### 18 Specialized Skills

| Skill | Mục đích |
|---|---|
| `project-docs-contract` | Hợp đồng workflow PRD-first cho bộ tài liệu dự án |
| `spec-creation-contract` | Hợp đồng workflow feature-spec (requirements → design → tasks) |
| `execution-contract` | Workflow triển khai với phase gates |
| `quality-gate-prd` | Cổng chất lượng PRD (Core-8 + evidence + ràng buộc mobile) |
| `quality-gate-overview` | Cổng chất lượng Project Overview |
| `quality-gate-use-cases` | Cổng chất lượng use case và độ phủ scenario |
| `quality-gate-functional-requirements` | Cổng chất lượng functional requirement |
| `quality-gate-wireframes` | Cổng chất lượng wireframe |
| `quality-gate-ux-flows` | Tính đầy đủ của UX flows |
| `uiux-analysis-contract` | Hợp đồng output phân tích UI/UX (định dạng output nghiêm ngặt) |
| `quality-gate-ux-flows` | Cổng chất lượng UX flow |
| `ios-architecture` | MVVM, Clean Architecture, SwiftUI patterns |
| `ios-components` | Chuẩn component UI tái sử dụng |
| `ios-ui-ux` | UX patterns và accessibility |
| `ios-debug` | Debugging và tối ưu hiệu năng |
| `mcp-xcode` | Build, test, simulator, analysis |
| `mcp-figma` | Trích xuất Figma và handoff thiết kế |
| `dev-spec-driven` | Skill legacy giữ lại để tương thích ngược |

### 17 Workflow Agents

#### Primary Orchestrators (3)

| Agent | Mode | Mục đích |
|---|---|---|
| `project-docs-orchestrator` | primary | Điều phối flow PRD + 5 tài liệu dự án |
| `spec-orchestrator` | primary | Điều phối requirements → design → tasks |
| `execution-orchestrator` | primary | Điều phối implementation → verification → archive |

#### Project Documentation Agents (7)

| Agent | Output |
|---|---|
| `project-docs-prd-creator` | `PRD.md` |
| `project-docs-overview-creator` | `Project_Overview.md` |
| `project-docs-uc-creator` | `Use_Cases.md` |
| `project-docs-fr-creator` | `Functional_Requirements.md` |
| `project-docs-wireframes-creator` | `Wireframes.md` |
| `project-docs-flows-creator` | `UX_Flows.md` |
| `project-docs-review` | Review liên tài liệu |

#### Spec Creation Agents (3)

| Agent | Output |
|---|---|
| `spec-creator-requirements` | `requirements.md` |
| `spec-creator-design` | `design.md` |
| `spec-creator-tasks` | `tasks.md` |

#### Execution Agents (3)

| Agent | Mục đích |
|---|---|
| `executor-implement` | Thực thi tasks với build verification |
| `executor-verify` | Xác minh triển khai theo spec |
| `executor-quick` | Triển khai nhanh cho phạm vi nhỏ |

#### Refinement Agents (2)

| Agent | Mục đích |
|---|---|
| `spec-refiner-impact` | Điều phối route refinement theo impact |
| `spec-refiner-patch` | Áp dụng patch nhỏ cho spec |

#### Agent Phân Tích UI/UX (1)

| Agent | Mục đích |
|---|---|
| `spec-uiux-analyzer` | Phân tích sâu wireframe với WCAG 2.1, heuristics, micro-interactions |

### Shared Guides

- `COMPONENT_FORMAT.md` - Chuẩn UI component
- `PBT_GUIDE.md` - Hướng dẫn property-based testing
- `PARALLEL_EXECUTION_GUIDE.md` - Thực thi task song song
- `SPEC_WORKFLOW_GUIDE.md` - Tài liệu tham khảo workflow đầy đủ
- `AGENT_COMPATIBILITY_CHECKLIST.md` - Hướng dẫn viết agent

### Design Style System (DSS)

- DSS trong toolkit này nghĩa là shared UI style tokens và usage conventions, không phải overall system architecture design.
- Runtime style tokens được quản lý trong `shared/Styles/` (ví dụ: `AppColors.swift`, `AppFonts.swift`, `AppSpacing.swift`).
- `COMPONENT_FORMAT.md` định nghĩa style usage conventions và code patterns cho UI implementation nhất quán.

<p align="right">(<a href="#readme-top">lên đầu trang</a>)</p>

## Bắt đầu nhanh

### Điều kiện tiên quyết

- Cài [uv](https://docs.astral.sh/uv/getting-started/installation/)

### Cài cho Claude Code

```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven ios-spec-driven install --ide claude
```

### Cài cho OpenCode

```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven ios-spec-driven install --ide opencode
```

### Cấu hình Figma Token (Framelink MCP)

Sau khi cài đặt, hãy thay `YOUR_FIGMA_TOKEN` bằng token cá nhân của bạn:

- Claude Code: `.mcp.json`
- OpenCode: `.opencode/opencode.json`

Cách tạo Figma token:

- Xem hướng dẫn chính thức: https://help.figma.com/hc/en-us/articles/8085703771159-Manage-personal-access-tokens
- Quyền cần có: **File content (read)** và **Dev resources (read)**

<p align="right">(<a href="#readme-top">lên đầu trang</a>)</p>

## Sản phẩm đầu ra

### Output của Tài liệu dự án đầy đủ

```text
[.claude|.opencode]/specs/[project-name]/
  PRD.md
  Project_Overview.md
  Use_Cases.md
  Functional_Requirements.md
  Wireframes.md
  UX_Flows.md
```

### Output của Spec tính năng

```text
[.claude|.opencode]/specs/[feature-name]/
  requirements.md
  design.md
  tasks.md
  spec-state.json    # Theo dõi trạng thái workflow
```

### Output của Triển khai

```text
  Source files (Swift)
  Test files
  Updated spec-state.json (stage: done)
```

### Trình tự giao hàng hoàn chỉnh

```text
Ý tưởng
  -> @project-docs-orchestrator
       -> PRD + Project Docs
            -> @spec-orchestrator
                 -> requirements + design + tasks
                      -> @execution-orchestrator
                           -> implementation + verification
                                -> Archive / Feature tiếp theo
```

<p align="right">(<a href="#readme-top">lên đầu trang</a>)</p>

## Roadmap

- [x] Kiến trúc 3-Orchestrator (project-docs, spec, execution)
- [x] Chuẩn hóa naming convention cho agents và skills
- [x] Task permissions cho bảo mật orchestrator
- [ ] Cải thiện automated tests cho installer và template transformations
- [ ] Bổ sung release channels (`stable` và `dev`)
- [ ] Mở rộng tài liệu onboarding đa ngôn ngữ
- [ ] Mở rộng validation cho full project-document workflows

Xem [open issues](https://github.com/nguyennamkkb/ios-spec-driven/issues) để theo dõi thảo luận.

<p align="right">(<a href="#readme-top">lên đầu trang</a>)</p>

## Liên hệ

Nguyen Nam - nguyennamkkb@gmail.com

Project Link: [https://github.com/nguyennamkkb/ios-spec-driven](https://github.com/nguyennamkkb/ios-spec-driven)

<p align="right">(<a href="#readme-top">lên đầu trang</a>)</p>

<!-- MARKDOWN LINKS -->
[contributors-shield]: https://img.shields.io/github/contributors/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[contributors-url]: https://github.com/nguyennamkkb/ios-spec-driven/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[forks-url]: https://github.com/nguyennamkkb/ios-spec-driven/network/members
[stars-shield]: https://img.shields.io/github/stars/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[stars-url]: https://github.com/nguyennamkkb/ios-spec-driven/stargazers
[issues-shield]: https://img.shields.io/github/issues/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[issues-url]: https://github.com/nguyennamkkb/ios-spec-driven/issues
