# SEALED COUNCIL & RECONCILIATION PLAYBOOK
> Tài liệu tham chiếu chi tiết cho Lead khi tổ chức Hội đồng kín và chốt quyết định kỹ thuật

---

## 1. Khi nào nên triệu tập Council?
- Thay đổi kiến trúc khó đảo ngược.
- Quyết định bảo mật, phân quyền hoặc thay đổi owning boundary.
- Tích hợp dịch vụ bên thứ ba có nguy cơ blast radius lớn.
- Khám phá domain hoàn toàn mới đối với đội ngũ.

---

## 2. Sealed First-View Protocol (Trình tự Hội đồng kín)

```
[Lead: Tạo câu hỏi trung tính + Brief chung]
                    ↓
   ┌────────────────┼────────────────┐
   ↓                ↓                ↓
[Scout]       [Architect]       [Reviewer]
(Fresh Session)(Fresh Session)  (Fresh Session)
(no-write)     (no-write)       (no-write)
   ↓                ↓                ↓
[Report A]     [Report B]       [Report C]
(Sealed)       (Sealed)         (Sealed)
   └────────────────┬────────────────┘
                    ↓
[Lead: Reconcile theo 8 trục -> Decision Record + Dissent]
```

---

## 3. Ma trận Reconcile 8 Trục (The 8-Axis Reconcile Matrix)

| Trục đánh giá | Câu hỏi kiểm tra của Lead |
| :--- | :--- |
| **1. Premise** | Các lane có bắt đầu từ cùng một cơ sở sự thật không? |
| **2. Mechanism** | Giải pháp đề xuất hoạt động dựa trên cơ chế nào? |
| **3. Boundary** | Đề xuất có nằm đúng tầng trách nhiệm (*Owning layer*) không? |
| **4. Failure Modes** | Điều gì sẽ làm giải pháp này bị sụp đổ hoặc lỗi? |
| **5. Reversibility** | Chi phí để quay đầu hoặc rollback nếu hướng đi này sai? |
| **6. Evidence** | Dữ liệu nào là thực tế quan sát được (*Observed*), dữ liệu nào là suy diễn (*Inferred*)? |
| **7. Authority** | Ai là người có thẩm quyền cao nhất chốt trade-off này? |
| **8. Proof** | Thí nghiệm / Unit test nào có thể chứng minh hoặc bác bỏ phương án? |

---

## 4. Mẫu Decision Record Hoàn chỉnh
Lưu tại `herdr-context/_decisions/NNN-<topic>.md`:

```markdown
# DECISION RECORD NNN — <Topic>

- **Decision:** <Quyết định kỹ thuật được chọn>
- **Decision Owner:** Lead (<Tên Lead>)
- **Scope Impacted:** <Danh sách module/files bị ảnh hưởng>

## Why Selected (Lý do chọn)
- <Căn cứ thực chứng và luận điểm kỹ thuật vượt trội>

## Rejected Alternatives (Phương án bị loại)
- **Option B:** <Lý do loại và cơ chế gây lỗi tiềm tàng>
- **Option C:** <Lý do loại>

## Dissent & Unresolved Unknowns (Ý kiến bất đồng bảo lưu)
- <Quan điểm thiểu số của Reviewer được giữ lại để làm cơ sở đánh giá khi giả định thay đổi>

## Required Proof before Mutation
- <Canary test hoặc điều kiện kiểm thử bắt buộc trước khi cấp write lease>
```
