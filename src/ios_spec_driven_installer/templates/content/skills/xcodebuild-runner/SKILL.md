---
name: xcodebuild-runner
description: Chạy xcodebuild cho iOS Simulator một cách tối ưu — kiểm tra simulator, kill processes cũ, filter output chỉ giữ errors/warnings quan trọng. Dùng khi cần build iOS app để verify code hoạt động, không dump toàn bộ log thừa.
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

### Step 0: Tìm scheme (nếu chưa biết)

```bash
# Workspace
xcodebuild -workspace <workspace>.xcworkspace -list -json | python3 -m json.tool

# Project (không có workspace)
xcodebuild -project <project>.xcodeproj -list -json | python3 -m json.tool
```

Tìm trong JSON `workspace.schemes[].name` hoặc `schemes[].name` — chọn scheme app (không phải Pods/dependency).

Ví dụ filter nhanh:
```bash
# Chỉ lấy tên schemes
xcodebuild -workspace <workspace>.xcworkspace -list -json | python3 -c "
import json, sys
data = json.load(sys.stdin)
for s in data.get('workspace', {}).get('schemes', []):
    print(s['name'])
"
```

### Step 1: Kill old processes (giải phóng RAM/CPU)

```bash
bash scripts/kill-processes.sh
```

Kill tất cả `xcodebuild`, `swift-frontend`, `clang`, `ld` processes đang chạy để giảm tải máy.

### Step 2: Check simulator

```bash
bash scripts/check-simulator.sh
```

Output:
- Nếu **booted**: dùng simulator đó
- Nếu **không có booted**: list available simulators + báo user cần bật

### Step 3: Run build

```bash
# Chỉ định scheme cụ thể (khuyến nghị)
bash scripts/xcodebuild.sh --scheme AR-DRAWING
```

Tự động:
- Detect workspace hoặc project
- Detect scheme (hoặc dùng `--scheme` override)
- Dùng booted simulator
- Filter output (chỉ errors + warnings)
- Trả về status: SUCCESS / FAILED / CACHE_CORRUPT / NO_SIMULATOR

> 💡 **Khuyến nghị**: luôn dùng `--scheme` khi biết tên scheme chính xác. Auto-detect chỉ là fallback — có thể chọn nhầm scheme của Pods nếu filter không đủ.

> 📋 **Chưa biết scheme?** → xem **Step 0** ở trên.

## Scripts

| Script | Mục đích |
|--------|----------|
| `scripts/kill-processes.sh` | Kill xcodebuild/swift-frontend processes |
| `scripts/check-simulator.sh` | Check booted simulator, return device ID |
| `scripts/xcodebuild.sh` | Main build script với output filter |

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
❌ ĐỪNG skip kill processes — máy chậm
❌ ĐỪNG assume simulator có sẵn — luôn check

## Examples

### Example 1: Standard build (auto-detect)
```bash
bash scripts/kill-processes.sh
bash scripts/check-simulator.sh  # Returns: iPhone 17 booted
bash scripts/xcodebuild.sh      # Returns: SUCCESS, 0 errors
```

### Example 2: Build với scheme cụ thể
```bash
bash scripts/xcodebuild.sh --scheme AR-DRAWING
# Output: [SCHEME] AR-DRAWING (override)
```

### Example 3: No simulator booted
```bash
bash scripts/check-simulator.sh
# Output: NO_SIMULATOR
# "Không tìm thấy simulator đang bật. Vui lòng mở Simulator app và bật 1 device."
```

### Example 4: Build với errors
```bash
bash scripts/xcodebuild.sh
# Output: FAILED, 3 errors
# Liệt kê 3 errors chi tiết với file:line
```

### Example 5: Build cho project khác (tái sử dụng skill)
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
