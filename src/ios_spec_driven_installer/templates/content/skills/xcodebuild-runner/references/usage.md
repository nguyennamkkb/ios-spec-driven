# Usage Guide — xcodebuild-runner Skill

## Quick Start

```bash
# Chạy 1 lệnh duy nhất (kill + check + build)
bash .agents/skills/xcodebuild-runner/scripts/xcodebuild.sh
```

## Workflow chi tiết

### Bước 1: Kill processes cũ (giải phóng tài nguyên)
```bash
bash .agents/skills/xcodebuild-runner/scripts/kill-processes.sh
```
Output:
- `[KILLED] 5 processes` — nếu có process đang chạy
- `[OK] No processes to kill` — nếu sạch

### Bước 2: Check simulator
```bash
bash .agents/skills/xcodebuild-runner/scripts/check-simulator.sh
```
Output (khi có simulator):
```
[STATUS] BOOTED
[DEVICE] iPhone 17 (iOS 27.0)
[UDID] D696F193-FF6D-4D58-BD1E-30CE439EA8D5
```

Output (khi không có):
```
[STATUS] NO_SIMULATOR
Không tìm thấy simulator đang bật.
Available simulators:
    iPhone 16 Pro (...)
    ...
Vui lòng mở Simulator app và bật 1 device.
```

### Bước 3: Build
```bash
bash .agents/skills/xcodebuild-runner/scripts/xcodebuild.sh
```
Output (success):
```
[SCHEME] AR-DRAWING
[DEVICE] iPhone 17 (iOS 27.0)
[UDID] D696F193-...
[KILLED] 3 processes
[BUILDING]...

[STATUS] SUCCESS
[BUILD_TIME] 135s
[ERRORS] 0
[WARNINGS] 2

[WARNINGS]
HomeViewController.swift:55 — variable was never used
HomeViewController.swift:102 — result of call to ...
```

Output (failed):
```
[STATUS] FAILED
[BUILD_TIME] 45s
[ERRORS] 3
[WARNINGS] 5

[ERRORS]
HomeViewController.swift:142 — cannot find 'foo' in scope
HomeViewController.swift:200 — type mismatch
...

[HINT] Pre-built framework cache bị corrupt.
       Chạy: rm -rf ~/Library/Developer/Xcode/DerivedData/AR-DRAWING-*
       Sau đó: xcodebuild -resolvePackageDependencies ...
```

## Output Filtering

Script **BỎ QUA** các loại output thừa:
- ❌ Pre-built framework errors (`swiftinterface`, `swiftmodule` corrupt)
- ❌ Verbose build steps
- ❌ dSYM warnings (build setting issues)
- ❌ "Could not read priors" warnings
- ❌ Duplicate file warnings
- ❌ NetConfig/private warnings
- ❌ Firebase script warnings

Script **GIỮ LẠI**:
- ✅ Source code errors (`YourFile.swift:LINE — message`)
- ✅ Source code warnings
- ✅ Build configuration errors (missing scheme, etc.)
- ✅ Hints về cách fix (clean DerivedData, etc.)

## Best Practices

### 1. Build trước khi commit
```bash
bash .agents/skills/xcodebuild-runner/scripts/xcodebuild.sh
# Nếu SUCCESS → commit
# Nếu FAILED → fix errors trước
```

### 2. Debug nhanh
```bash
# Chỉ check simulator + kill processes
bash .agents/skills/xcodebuild-runner/scripts/check-simulator.sh
bash .agents/skills/xcodebuild-runner/scripts/kill-processes.sh
```

### 3. Clean build khi gặp lỗi lạ
```bash
rm -rf ~/Library/Developer/Xcode/DerivedData/AR-DRAWING-*
xcodebuild -resolvePackageDependencies -workspace AR-DRAWING.xcworkspace -scheme AR-DRAWING
bash .agents/skills/xcodebuild-runner/scripts/xcodebuild.sh
```

## Troubleshooting

### "Không tìm thấy scheme"
- Workspace có thể có nhiều schemes (Pods, dependencies)
- Script filter các scheme phổ biến của dependencies
- Nếu scheme chính không phải `AR-DRAWING`, cần sửa script

### Build fail nhưng không thấy errors
- Có thể pre-built framework corrupt
- Chạy lệnh clean trong phần [HINT]

### Simulator không detect được
- Chạy `xcrun simctl list devices` để xem list
- Mở Simulator app → bật 1 device → chạy lại

### Build quá lâu
- Normal: lần đầu 5-10 phút (clean)
- Sau đó: 1-3 phút (incremental)
- Nếu > 10 phút → check Activity Monitor xem có nhiều xcodebuild processes không

## Customization

Nếu project có scheme khác `AR-DRAWING`:
1. Mở `scripts/xcodebuild.sh`
2. Sửa filter `grep -v -E "(Pods|...)"` để match project của bạn
3. Hoặc hardcode `SCHEME="YourScheme"`

Nếu muốn thêm filter output:
- Sửa pattern trong `ERRORS=` và `WARNINGS=` lines
- Thêm `grep -v "your_pattern"` để bỏ
