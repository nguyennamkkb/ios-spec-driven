# Mobile Spec-Driven Toolkit

Bộ skill cho agent (Claude Code, OpenCode, Trae, `.agents/`) để viết spec ứng dụng di động (iOS hoặc Android) theo chuỗi `mobile-prd` → `mobile-design-direction` → `mobile-screens` → `mobile-wireframe` → `mobile-flow` → `mobile-logic` → `mobile-roadmap`, với thiết kế làm trên Figma qua figma-agent MCP. Spec dùng từ vựng trung lập (`tools/ios-spec-shared/glossary.md`); khóa `platforms:` trong `01-prd.md` chọn profile `ios` hoặc `android`, rồi `master-swiftui-architecture` hoặc `android-compose-architect` biến spec thành code.

## Cài nhanh

Cần [uv](https://docs.astral.sh/uv/getting-started/installation/). Chạy trong thư mục dự án (iOS hoặc Android):

```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven@dev ios-spec-driven install --ide claude
```

- Thay `@dev` bằng `@main` để lấy bản phát hành.
- Cài vào thư mục khác: thêm đường dẫn sau `install` (`… install ~/MyiOSApp --ide claude`).
- Không có uv: `pip install git+https://github.com/nguyennamkkb/ios-spec-driven.git@dev`, rồi chạy `ios-spec-driven install --ide claude`.

| `--ide` | Thư mục được cài |
|---|---|
| `claude` | `.claude/` |
| `opencode` | `.opencode/` |
| `trae` | `.trae/` |
| `agents` | `.agents/` |

Không truyền `--ide` thì CLI hỏi. Thư mục cũ được sao lưu thành `.claude.backup.<thời gian>` (bỏ qua bằng `--no-backup`); `--force` ghi đè không hỏi.

## Lệnh khác

Đổi `install` trong lệnh `uvx` ở trên thành:

```bash
status      # đã cài gì
uninstall   # gỡ
info        # phiên bản, link
```

## Bắt đầu

Mở dự án trong agent và gọi `/mobile-spec`. Skill sẽ tạo `spec/`, đi từng bước và dừng chờ bạn duyệt.

Từ bước 2 cần một file Figma mở qua plugin **figma-agent-UI** (Figma desktop → Plugins → Development → figma-agent-UI): file của chính sản phẩm nếu đã có vài màn, hoặc một file tham chiếu để học phong cách. Bạn không phải vẽ màn nào — skill gom giá trị từ nguồn đó thành variables/styles rồi tự vẽ 3 proof screen bằng nội dung PRD để bạn duyệt.

## Phát triển

```bash
PYTHONPATH=src python3 -m ios_spec_driven_installer.cli install ./TestAgent --ide claude --force
python3 -m pytest -q tests
bash tools/ios-spec-shared/sync.sh   # sau khi sửa spec-conventions.md, glossary.md, profiles/ hoặc trace.py
```
