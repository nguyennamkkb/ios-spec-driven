---
name: xcodebuild-runner
description: Chạy xcodebuild cho iOS Simulator một cách tối ưu — dừng build cũ của đúng project, kiểm tra simulator, filter output chỉ giữ errors/warnings quan trọng. Dùng khi cần build iOS app để verify code hoạt động, không dump toàn bộ log thừa.
---

# xcodebuild-runner Skill

Chạy `xcodebuild` cho iOS Simulator với output tối ưu — chỉ hiển thị errors/warnings quan trọng, không dump toàn bộ log.

## When to use

- User yêu cầu "build", "compile", "check lỗi" iOS app
- User yêu cầu kiểm tra code Swift có compile được không
- Cần verify build trước khi commit
- Cần biết app build thành công/thất bại trên simulator nào

## When NOT to use

- Build cho real device (cần signing config)
- Archive cho App Store (cần distribution config)
- Test flight upload

## Workflow

Chỉ cần **1 lệnh duy nhất**:

```bash
bash scripts/xcodebuild.sh --scheme AR-DRAWING
```

`xcodebuild.sh` tự động làm tất cả:
1. Detect workspace / project
2. Detect scheme (hoặc dùng `--scheme` override)
3. Dừng build `xcodebuild` cũ của đúng workspace/project hiện tại
4. Check simulator đang boot — nếu không có thì báo user
5. Run build + filter output
6. Trả về status: `SUCCESS` / `FAILED` / `CACHE_CORRUPT` / `NO_SIMULATOR`

> 💡 **Khuyến nghị**: luôn dùng `--scheme` khi biết tên scheme. Auto-detect chỉ là fallback.

### Bước 0 (tuỳ chọn): Tìm scheme nếu chưa biết

```bash
# Workspace
xcodebuild -workspace <workspace>.xcworkspace -list -json | python3 -m json.tool

# Project (không có workspace)
xcodebuild -project <project>.xcodeproj -list -json | python3 -m json.tool
```

Tìm trong JSON `workspace.schemes[].name` — chọn scheme app (không phải Pods/dependency).

## Scripts (internal)

| Script | Loại | Mục đích |
|--------|------|----------|
| `scripts/xcodebuild.sh` | **Main** | User gọi trực tiếp. Build + filter output. |
| `scripts/kill-processes.sh` | Internal helper | `xcodebuild.sh` tự gọi. Chỉ dừng cây process của build cũ cho đúng workspace/project. |
| `scripts/check-simulator.sh` | Internal helper | `xcodebuild.sh` tự gọi. Check booted simulator. |

> ⚠️ Không cần gọi `kill-processes.sh` / `check-simulator.sh` riêng — `xcodebuild.sh` tự quản lý.

## Output format

Script trả về JSON-like output để dễ parse:

```
[STATUS] SUCCESS | FAILED | CACHE_CORRUPT | NO_SIMULATOR
[SCHEME] AR-DRAWING
[DESTINATION] iPhone 17 (iOS 27.0)
[ERRORS] 3
[WARNINGS] 12
[BUILD_TIME] 2m 15s

[ERRORS]
1. HomeViewController.swift:142 — cannot find 'foo' in scope
2. ...
```

> ⚠️ **Chỉ hiển thị danh sách ERRORS** — warnings chỉ đếm số lượng (`[WARNINGS] N`), không list chi tiết vì warnings thường ít ảnh hưởng nghiêm trọng.

Không dump:
- **Danh sách warnings** (chỉ đếm count) — tránh noise
- Pre-built framework errors (thường do cache corrupt, không phải code issue)
- Verbose build steps
- dSYM warnings (build setting, không quan trọng)
- Dependency resolution logs

## Bypass cache khi cần

Nếu build fail với lỗi pre-built framework corrupt, script sẽ tự in `[HINT]` với lệnh clean. Hoặc chạy thủ công:
```bash
# Tên project basename tự động (bỏ extension .xcworkspace / .xcodeproj)
PROJECT=$(basename *.xcworkspace *.xcodeproj 2>/dev/null | head -1 | cut -d. -f1)
xcodebuild -resolvePackageDependencies -workspace *.xcworkspace -scheme <YourScheme>
rm -rf ~/Library/Developer/Xcode/DerivedData/${PROJECT}-*
```

## Anti-patterns

❌ ĐỪNG chạy `xcodebuild build` thẳng không filter — output 1000+ dòng
❌ ĐỪNG dump toàn bộ warnings — chỉ relevant
❌ ĐỪNG global-kill `clang`, `swift-frontend`, `ld`, hay process của project khác
❌ ĐỪNG assume simulator có sẵn — luôn check

## Examples

### Example 1: Standard build
```bash
bash scripts/xcodebuild.sh --scheme AR-DRAWING
# Output: SUCCESS, 0 errors, 4 warnings
```

### Example 2: No simulator booted
```bash
bash scripts/xcodebuild.sh --scheme AR-DRAWING
# Output: NO_SIMULATOR
# "Không tìm thấy simulator đang bật. Vui lòng mở Simulator app và bật 1 device."
```

### Example 3: Build với errors (cascading)
```bash
bash scripts/xcodebuild.sh --scheme AR-DRAWING
# Output: FAILED, 5 errors
# [ERRORS]
#   /path/HomeViewController.swift:142:28: error: cannot find 'foo' in scope
#   /path/HomeViewController.swift:200:13: error: type mismatch
#   ...
# (Hiển thị TẤT CẢ errors — không truncate vì lỗi có thể cascading)
```

### Example 4: Build cho project khác (tái sử dụng skill)
```bash
cd /path/to/other/ios-project
bash /path/to/xcodebuild-runner/scripts/xcodebuild.sh --scheme OtherApp
# Tự detect workspace/project mới, dùng scheme "OtherApp"
```

## Integration với skill khác

- **investigate**: Khi build fail → dùng investigate để phân tích root cause
- **careful**: Khi cần clean DerivedData → dùng careful

## Notes

- Script assume project ở working directory hiện tại (`pwd` = root của iOS project)
- iOS Simulator ID có thể thay đổi khi user reset
- **Tái sử dụng cho project khác**: chỉ cần `cd` vào project khác + dùng `--scheme`. Skill tự detect workspace/project mới.
- Auto-detect scheme: lấy scheme đầu tiên trong workspace không phải Pods/dependencies. Nếu sai → dùng `--scheme` override.
