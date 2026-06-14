# AC-XXX.Y: Xung đột ngữ nghĩa giữa Contract và Skills

## Tóm tắt

Có sự mâu thuẫn không thể hòa giải giữa `project-docs-contract/SKILL.md` và hai kỹ năng triển khai (`project-docs-uc`, `project-docs-fr`) về cách đánh số và sở hữu `AC-XXX.Y` ID.

---

## 1. Hai định nghĩa trái ngược

### Định nghĩa trong Contract (dòng 52, 61)

```
| AC- | Acceptance Criterion | AC-012.3 |
Sub-IDs (`.Y`) extend a parent. `AC-012.3` is the third criterion of `FR-012`.
```

Contract nói: **AC extend FR**. Số XXX trong AC-XXX.Y là số FR.

### Định nghĩa trong UC Skill (dòng 253-254)

```
- `AC-XXX.Y` for acceptance criteria (AC-001.1, AC-001.2)
Once assigned, IDs never change. New items get new IDs, no renumbering.
```

UC skill nói: **AC extend UC**. AC-001.1 là acceptance criteria đầu tiên của UC-001.

### Định nghĩa trong FR Skill (dòng 138)

```
#### FR Acceptance Criteria (AC-XXX.Y)
**Source**: UC Acceptance Criteria
**Rule**: Carry forward verbatim. Do not rewrite. Do not add.
```

FR skill nói: **AC mang nguyên văn từ UC, không đánh số lại**. Điều này chỉ khả thi nếu AC extend UC.

---

## 2. Ví dụ minh họa mâu thuẫn

### Scenario: UC-001 được triển khai bởi FR-005

```
UC-001: User Login
  ├── AC-001.1: WHEN user enters valid email THEN system validates format
  ├── AC-001.2: IF password is less than 8 chars THEN system shows error
  └── AC-001.3: WHEN login succeeds THEN user is redirected to home

FR-005: Authentication System
  Source UC: UC-001
  Acceptance Criteria: AC-001.1, AC-001.2, AC-001.3
```

**Theo Contract**: AC-001.1 phải là AC-005.1 (vì AC extend FR-005). Nhưng FR skill nói "carry forward verbatim" — không được đánh số lại. **Mâu thuẫn**.

**Theo Skills**: AC-001.1 giữ nguyên. Nhưng contract nói AC-012.3 extend FR-012. AC-001.1 không extend FR nào cả — nó extend UC-001. **Mâu thuẫn**.

---

## 3. Phân tích: AC nên extend UC hay FR?

### Lập luận cho AC extend UC

1. **Ngữ nghĩa tự nhiên**: Acceptance Criteria là tiêu chí xác nhận user story (UC). "AS A user, I WANT to login, SO THAT I can access my data" — các AC xác nhận hành vi người dùng, không phải hành vi hệ thống.

2. **EARS format**: EARS (WHEN/IF/THEN) mô tả hành vi từ góc nhìn người dùng. AC thuộc về không gian UC.

3. **Nguồn gốc dữ liệu**: AC được sinh ra trong UC skill (Step 0-3), được FR mang nguyên văn. AC có nguồn gốc từ UC.

4. **ID stability**: Contract Non-Negotiable Rule #2: "Once assigned, IDs stay. No renumbering." Nếu AC extend FR, UC không thể gán AC ID ổn định — phải đợi FR được tạo rồi mới biết số. Điều này vi phạm chính rule của contract.

5. **Chuỗi traceability**: `UC-001 → AC-001.1 → Design section → Task` — rõ ràng và trực tiếp.

6. **Carry forward verbatim**: Nếu AC extend FR, mỗi lần FR được tạo cho UC, AC phải được đánh số lại. Vi phạm nguyên tắc "carry forward verbatim" của FR skill.

### Lập luận cho AC extend FR

1. **Contract hiện tại**: Đã được định nghĩa như vậy.

2. **Tập trung kỹ thuật**: FR là tài liệu kỹ thuật, AC xác nhận hành vi hệ thống — góc nhìn này coi AC là thuộc tính của FR.

### Kết luận

**AC extend UC** là lựa chọn đúng đắn vì:
- Khớp với ngữ nghĩa tự nhiên (AC xác nhận user story)
- Khớp với cách UC và FR skill đã triển khai
- Tuân thủ ID stability rule của chính contract
- Cho phép "carry forward verbatim" không cần đánh số lại

---

## 4. Tác động đến cross-reference trong Contract

Cross-Reference rule hiện tại (dòng 80):

```
| AC- criteria | FR- parent | `AC-012.1` validates `FR-012` |
```

Cần sửa thành:

```
| AC- criteria | UC- parent | `AC-012.1` validates `UC-012` |
```

AC không validate FR — FR mang AC từ UC và triển khai nó. AC validate UC.

---

## 5. Tác động đến Đặc tả (Spec Flow)

Trong luồng `spec-requirements → spec-design → spec-tasks`:

```
requirements.md:
  US-001: As a user, I want to login...
    AC-001.1: WHEN valid email THEN validate format

design.md:
  AC Coverage: AC-001.1 → implemented in section 7.1

tasks.md:
  Task 3.1.1 [AC-001.1] Create LoginViewModel
```

Ở đây AC-001.1 extend US-001 (không có FR). Mô hình này **nhất quán** với AC extend UC trong project-docs flow.

---

## 6. Tác động đến Traceability Validator

`validate_traceability.py` parse AC-XXX.Y từ requirements.md, design.md, tasks.md và kiểm tra cross-reference. Script không quan tâm AC extend cái gì — chỉ kiểm tra ID có tồn tại và được tham chiếu đúng không. **Không cần sửa**.

---

## 7. Danh sách file cần sửa

Nếu chọn **AC extend UC**:

### Sửa Contract
| File | Dòng | Thay đổi |
|------|------|----------|
| `project-docs-contract/SKILL.md` | 52 | `AC-012.3` → `AC-003.1` (example dùng UC number) |
| `project-docs-contract/SKILL.md` | 61 | `AC-012.3 is the third criterion of FR-012` → `AC-003.1 is the first criterion of UC-003` |
| `project-docs-contract/SKILL.md` | 80 | `AC-012.1 validates FR-012` → `AC-003.1 validates UC-003` |

### Không cần sửa (đã đúng)
| File | Lý do |
|------|-------|
| `project-docs-uc/SKILL.md` | Đã dùng AC extend UC (dòng 253-254) |
| `project-docs-fr/SKILL.md` | Đã nói "carry forward verbatim" (dòng 138) |
| `validate_traceability.py` | Agnostic với AC parent type |
| `project-docs-quality-gates/SKILL.md` | Không đề cập AC parent |
| `spec-creation-contract/SKILL.md` | AC extend requirement, không liên quan |

---

## 8. Kiến nghị

1. **Chấp nhận AC extend UC** — sửa 3 dòng trong contract
2. **Thêm `AF-XXX.Y`, `TF-XXX`, `SF-XXX`** vào contract ID scheme table (đang thiếu)
3. **Cập nhật contract scaling** cho khớp UC skill mới (3-5 → 10-18 UCs cho small)
