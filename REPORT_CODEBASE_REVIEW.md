# Báo cáo review codebase: iOS Spec-Driven Installer

## Mục tiêu
- Review nhanh các phần quan trọng của bộ cài:
  - CLI (`src/ios_spec_driven_installer/cli.py`)
  - Logic cài/ gỡ/ validate (`src/ios_spec_driven_installer/installer.py`)
  - Packaging & entrypoint (`pyproject.toml`)
- Chỉ ra các rủi ro/lỗi có thể gây cài đặt sai, fail validate, hoặc làm mất dữ liệu.
- Đề xuất cách giải quyết theo ưu tiên kỹ thuật.

---

## Các vấn đề phát hiện

### A) Frontmatter parsing trong `_copy_and_transform_agent()` (rủi ro Medium — hiện tại low impact)

**File:** `src/ios_spec_driven_installer/installer.py`  
**Vị trí:** dòng 277, hàm `_copy_and_transform_agent()`

**Triệu chứng / nguyên nhân:**

Frontmatter được parse bằng regex cứng:

```py
frontmatter_pattern = r"^---\n(.*?)\n---\n(.*)$"
frontmatter_match = re.match(frontmatter_pattern, content, re.DOTALL)
```

Regex chỉ match đúng format chính xác:
- Dùng newline `\n` (không hỗ trợ `\r\n` — Windows line endings)
- Không cho phép khoảng trắng quanh `---`
- Đòi frontmatter bắt đầu ngay ở byte đầu tiên của file (không BOM, không whitespace)

**Hậu quả:**

Khi regex **không** match → rơi vào nhánh `if not frontmatter_match:` (dòng 280):
- Chạy path transformation (`{{IDE_CONFIG_DIR}}` → `.opencode/`)
- Nhưng **bỏ qua toàn bộ tools mapping** (dòng 293-334)
- Với IDE **OpenCode**, tools field giữ nguyên định dạng Claude (comma-separated: `Read, Write, Edit`) thay vì YAML OpenCode (`tools:\n  write: true\n  edit: true`)
- OpenCode sẽ không hiểu tools format này → agent bị lỗi khi sử dụng

**Tình trạng hiện tại:**

Agent system trong pipeline đã bị thay thế bởi skill-based orchestration. Thư mục `content/agents/` chỉ chứa file `placeholder.md`. Hàm `_copy_and_transform_agent()` hiện tại không được gọi trong luồng cài đặt thực tế. **Rủi ro thực tế: thấp**, nhưng code vẫn tồn tại và là technical debt nếu agent system được dùng lại trong tương lai.

**Cách giải quyết:**

- Option 1 (nhanh): xóa hoàn toàn logic `_copy_and_transform_agent()` và `_run_agent_compatibility_preflight()` nếu agent system không còn sử dụng
- Option 2 (giữ lại): làm parsing tolerant hơn:
  - Hỗ trợ cả `\n` và `\r\n`
  - Cho phép trailing whitespace sau `---`
  - Cho phép whitespace/BOM trước frontmatter
  - Dùng regex linh hoạt hơn: `r"^[\s\S]*?---\s*\n(.*?)\n---\s*\n(.*)$"` hoặc dùng thư viện `yaml`

---

### B) An toàn ghi đè / xóa thư mục trong `install()` (rủi ro High)

**File:** `src/ios_spec_driven_installer/installer.py`  
**Vị trí:** dòng 100-101, hàm `install()`

**Triệu chứng / nguyên nhân:**

Khi target config dir đã tồn tại, installer xóa toàn bộ không điều kiện:

```py
if self.target_config_dir.exists():
    shutil.rmtree(self.target_config_dir)
```

Cơ chế backup có tồn tại nhưng được gọi ở tầng CLI (`cli.py`) với 2 điểm yếu:
1. Backup là **optional** — user có thể dùng flag `--no-backup`
2. Backup dùng `shutil.copytree()` không có error handling — nếu fail (permission, disk full) thì `rmtree` vẫn chạy tiếp

Thêm vào đó, không có guardrail kiểm tra thư mục có "giống" một installation trước đó hay không trước khi xóa.

**Hậu quả:**

- User trỏ nhầm `target_dir` vào project có dữ liệu quan trọng trong `.claude/` / `.opencode/` / `.trae/` → **mất toàn bộ dữ liệu không thể phục hồi**
- Project có custom content trong config dir (settings, custom agents, custom commands) bị xóa sạch

**Cách giải quyết:**

1. Thêm guardrail trước `rmtree`:
   - Kiểm tra thư mục có chứa các file marker của toolkit không (vd: `skills/project-docs-contract/SKILL.md`)
   - Nếu không có marker → từ chối xóa, yêu cầu user xác nhận mạnh hơn
2. Đảm bảo backup luôn chạy trước khi xóa (không phụ thuộc vào flag):
   - Tích hợp backup vào chính hàm `install()` thay vì chỉ ở CLI
3. Thêm cơ chế merge thay vì delete+recreate:
   - Chỉ xóa file cũ nếu file mới khác

---

### C) Drift giữa `validate()` (hardcoded required_files) và templates thực tế (rủi ro Medium)

**File:** `src/ios_spec_driven_installer/installer.py`  
**Vị trí:** dòng 393-505, hàm `validate()`

**Triệu chứng / nguyên nhân:**

`validate()` có danh sách `required_files` hardcode ~85 file paths:

| Nhóm | Số lượng | Trạng thái |
|------|----------|-----------|
| Skills | 34 | Khớp ✅ |
| Doc Templates | 11 | Khớp ✅ |
| Scripts | 2 | Khớp ✅ |
| Shared Guides (.md) | 7 | Khớp ✅ |
| Design Tokens (.json) | 10 | Khớp ✅ |
| Commands | 5 | Khớp ✅ |
| IDE-specific configs | 2-3 | Khớp ✅ |

**Hiện tại danh sách khớp hoàn toàn với thư mục templates.** Tuy nhiên mỗi lần thêm/bớt skill, template, hoặc command đều phải cập nhật thủ công. Nếu quên → false negative "Installation incomplete" dù install đúng, hoặc false positive (bỏ qua file mới).

**Hậu quả:**

- CI/người dùng nhận thông báo "Installation incomplete" dù thực tế vẫn ổn (false negative)
- validate chỉ kiểm tra "file tồn tại", không kiểm tra nội dung hoặc transform correctness

**Cách giải quyết:**

1. Chuyển sang manifest động:
   - Tạo script sinh `required_files` từ cấu trúc thư mục `templates/content/` và `templates/formats/{ide}/`
   - Hoặc lưu manifest file `required_files.json` trong package, tự động sinh khi build
2. Nâng cấp validate:
   - Kiểm tra content tối thiểu: Xác nhận `{{IDE_CONFIG_DIR}}` đã được thay thế đúng trong các file đã transform
   - Dùng checksum hoặc pattern match để verify nội dung file quan trọng

---

## Tóm tắt & Ưu tiên

| # | Vấn đề | Mức | Impact thực tế | Hành động |
|---|--------|-----|---------------|-----------|
| A | Frontmatter parsing quá strict | Medium | Thấp (agent system không active) | Xóa code chết hoặc sửa regex tolerant |
| B | `rmtree` không guardrail | High | Cao (mất dữ liệu user) | Thêm marker check + bắt buộc backup |
| C | validate() hardcode | Medium | Trung bình (hiện khớp, dễ drift) | Chuyển sang manifest động |

### Kế hoạch xử lý khuyến nghị

1. **Bước 1 — Bảo vệ dữ liệu**: Sửa `install()` — thêm guardrail kiểm tra marker trước `rmtree`, tích hợp backup vào hàm
2. **Bước 2 — Dọn code chết**: Xóa `_copy_and_transform_agent()` và `_run_agent_compatibility_preflight()` nếu agent system không còn dùng
3. **Bước 3 — Bảo trì validate**: Chuyển `required_files` sang derive từ thư mục templates
