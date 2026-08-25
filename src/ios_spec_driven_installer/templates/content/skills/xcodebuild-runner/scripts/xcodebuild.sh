#!/bin/bash
# Main build script. Tự động detect workspace/project + scheme, build, filter output.
# Output: chỉ errors + warnings + status. Không dump full log.
#
# Usage:
#   bash xcodebuild.sh                    # Auto-detect scheme
#   bash xcodebuild.sh --scheme MyApp     # Override scheme

set -e

# ============================================================
# Argument parsing
# ============================================================

SCHEME_OVERRIDE=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --scheme)
            SCHEME_OVERRIDE="$2"
            shift 2
            ;;
        --scheme=*)
            SCHEME_OVERRIDE="${1#*=}"
            shift
            ;;
        -h|--help)
            echo "Usage: $0 [--scheme SCHEME_NAME]"
            echo ""
            echo "Options:"
            echo "  --scheme NAME   Chỉ định scheme cụ thể (khuyến nghị)"
            echo "  -h, --help      Hiển thị help"
            exit 0
            ;;
        *)
            echo "[STATUS] UNKNOWN_ARG"
            echo "Unknown argument: $1"
            echo "Usage: $0 [--scheme SCHEME_NAME]"
            exit 1
            ;;
    esac
done

# ============================================================
# Setup
# ============================================================

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(pwd)"
BUILD_LOG=$(mktemp -t xcodebuild_log)
trap "rm -f $BUILD_LOG" EXIT

# ============================================================
# Step 1: Detect workspace / project
# ============================================================

WORKSPACE=$(ls -d *.xcworkspace 2>/dev/null | head -1 || true)
PROJECT=$(ls -d *.xcodeproj 2>/dev/null | head -1 || true)

if [ -z "$WORKSPACE" ] && [ -z "$PROJECT" ]; then
    echo "[STATUS] NO_PROJECT"
    echo "Không tìm thấy .xcworkspace hoặc .xcodeproj trong $(pwd)"
    exit 1
fi

if [ -n "$WORKSPACE" ]; then
    TARGET_TYPE="workspace"
    TARGET_PATH="$PROJECT_DIR/$WORKSPACE"
    BUILD_TARGET=("-workspace" "$TARGET_PATH")
    BUILD_TARGET_DISPLAY="-workspace $TARGET_PATH"
    PROJECT_NAME="$WORKSPACE"
else
    TARGET_TYPE="project"
    TARGET_PATH="$PROJECT_DIR/$PROJECT"
    BUILD_TARGET=("-project" "$TARGET_PATH")
    BUILD_TARGET_DISPLAY="-project $TARGET_PATH"
    PROJECT_NAME="$PROJECT"
fi

# Tên project dùng cho DerivedData path (bỏ extension .xcworkspace / .xcodeproj)
PROJECT_BASENAME=$(basename "$PROJECT_NAME" | cut -d. -f1)

# ============================================================
# Step 2: Detect scheme
# ============================================================

# Ưu tiên dùng --scheme override nếu có
if [ -n "$SCHEME_OVERRIDE" ]; then
    SCHEME="$SCHEME_OVERRIDE"
    echo "[SCHEME] $SCHEME (override)"
else
    # Auto-detect từ workspace/project
    if [ -n "$WORKSPACE" ]; then
        # Lấy scheme đầu tiên không phải Pods/dependencies
        # Bỏ dòng "Schemes:" (header) và các dòng scheme phổ biến của dependencies
        SCHEME=$(xcodebuild -workspace "$WORKSPACE" -list 2>/dev/null \
            | grep -E "^\s+[A-Za-z]" \
            | grep -v -E "^\s+Schemes:" \
            | grep -v -E "(Pods|TikTok|Firebase|Google|SnapKit|Alamofire|Reactive|Moya|RxSwift|FBSDK|Lottie|Fitted|Adjust|DGCharts)" \
            | head -1 | xargs || true)
    else
        SCHEME=$(xcodebuild -project "$PROJECT" -list 2>/dev/null \
            | grep -E "^\s+[A-Za-z]" \
            | grep -v -E "^\s+Schemes:" \
            | head -1 | xargs || true)
    fi

    if [ -z "$SCHEME" ]; then
        echo "[STATUS] NO_SCHEME"
        echo "Không tìm thấy scheme iOS app trong $PROJECT_NAME"
        echo "Gợi ý: dùng --scheme để chỉ định: bash $0 --scheme YourSchemeName"
        exit 1
    fi

    echo "[SCHEME] $SCHEME (auto-detected)"
fi

# ============================================================
# Step 3: Check simulator
# ============================================================

SIM_OUTPUT=$("$SCRIPT_DIR/check-simulator.sh")
echo "$SIM_OUTPUT" | grep -E "^\[" | head -3

if echo "$SIM_OUTPUT" | grep -q "NO_SIMULATOR"; then
    echo "[STATUS] NO_SIMULATOR"
    exit 1
fi

UDID=$(echo "$SIM_OUTPUT" | grep "^\[UDID\]" | awk '{print $2}')

# ============================================================
# Step 4: Stop an existing build for this project only
# ============================================================

"$SCRIPT_DIR/kill-processes.sh" "--$TARGET_TYPE" "$TARGET_PATH" | grep -E "^\["

# ============================================================
# Step 5: Run build (capture full log)
# ============================================================

echo "[BUILDING]..."
START_TIME=$(date +%s)
NUM_CORES=$(sysctl -n hw.ncpu 2>/dev/null || echo 4)

# Build với output capture và tối ưu tốc độ
xcodebuild build \
    "${BUILD_TARGET[@]}" \
    -scheme "$SCHEME" \
    -destination "platform=iOS Simulator,id=$UDID" \
    -configuration Debug \
    COMPILER_INDEX_STORE_ENABLE=NO \
    ONLY_ACTIVE_ARCH=YES \
    BUILD_LIBRARY_FOR_DISTRIBUTION=NO \
    -jobs "$NUM_CORES" \
    > "$BUILD_LOG" 2>&1 || BUILD_EXIT=$?

END_TIME=$(date +%s)
BUILD_TIME=$((END_TIME - START_TIME))

# ============================================================
# Step 6: Filter output - chỉ errors + warnings quan trọng
# ============================================================

# Tách errors thành 2 loại:
# - ERRORS_PROJECT: trong source code của project (luôn luôn in)
# - ERRORS_DEPS: trong Pods/SPM (chỉ in khi build FAILED để user biết cần fix)
#
# Bỏ qua:
# - Source code strings (indent > 8 spaces) — vd: `sendLog("...error: ...")`
# - Pre-built framework (swiftinterface/swiftmodule, could not read priors)

# Errors trong source code của project (filter bỏ Pods/SPM)
# KHÔNG giới hạn số lượng — lỗi có thể cascading (lỗi A gây ra lỗi B, C...)
# → cần xem TẤT CẢ errors để hiểu context
ERRORS_PROJECT=$(grep -E "error:" "$BUILD_LOG" \
    | grep -v -E "^[[:space:]]{8,}error:" \
    | grep -v -E "(swiftinterface|swiftmodule)" \
    | grep -v -E "could not read priors" \
    | grep -v -E "sendLog|print\(" \
    | grep -v -E "/Pods/|SourcePackages/|\.build/checkouts/" \
    | grep -v -E "in target '.*' from project '(Pods|.*Package)'" \
    || true)

# Errors trong Pods/SPM (chỉ dùng khi build FAILED)
ERRORS_DEPS=$(grep -E "error:" "$BUILD_LOG" \
    | grep -v -E "^[[:space:]]{8,}error:" \
    | grep -v -E "(swiftinterface|swiftmodule)" \
    | grep -v -E "could not read priors" \
    | grep -v -E "sendLog|print\(" \
    | grep -E "/Pods/|SourcePackages/|\.build/checkouts/|in target '.*' from project '(Pods|.*Package)'" \
    || true)

# Lọc warnings tương tự — bỏ source code strings + pre-built cache + Pods/SPM
# Giới hạn 50 warnings vì warnings ít critical và thường nhiều
WARNINGS=$(grep -E "warning:" "$BUILD_LOG" \
    | grep -v -E "^[[:space:]]{8,}warning:" \
    | grep -v -E "(swiftinterface|swiftmodule)" \
    | grep -v -E "DEBUG_INFORMATION_FORMAT" \
    | grep -v -E "Skipping duplicate build file" \
    | grep -v -E "no rule to process file" \
    | grep -v -E "Could not read priors" \
    | grep -v -E "sendLog|print\(" \
    | grep -v -E "/Pods/|SourcePackages/|\.build/checkouts/" \
    | grep -v -E "in target '.*' from project '(Pods|.*Package)'" \
    | head -50 || true)

ERROR_COUNT=$(echo "$ERRORS_PROJECT" | grep -c "error:" || true)
ERROR_DEPS_COUNT=$(echo "$ERRORS_DEPS" | grep -c "error:" || true)
WARNING_COUNT=$(echo "$WARNINGS" | grep -c "warning:" || true)

# Detect cache corrupt: build exit != 0 nhưng không có errors thật (do swiftinterface/swiftmodule cache)
HAS_CACHE_CORRUPT=$(grep -qE "(swiftinterface|swiftmodule).*error" "$BUILD_LOG" && echo "yes" || echo "no")

# ============================================================
# Step 7: Output
# ============================================================

if [ -z "${BUILD_EXIT:-}" ]; then
    echo ""
    echo "[STATUS] SUCCESS"
    echo "[BUILD_TIME] ${BUILD_TIME}s"
    echo "[ERRORS] $ERROR_COUNT"
    echo "[WARNINGS] $WARNING_COUNT"
    # Chỉ hiển thị count — không list chi tiết warnings (chỉ errors mới quan trọng)

    # Nếu có cache corrupt warning nhưng build vẫn success → báo thêm
    if [ "$HAS_CACHE_CORRUPT" = "yes" ]; then
        echo ""
        echo "[HINT] Build success nhưng pre-built cache bị corrupt."
        echo "       Đề xuất clean để build nhanh hơn lần sau:"
        echo "       rm -rf ~/Library/Developer/Xcode/DerivedData/${PROJECT_BASENAME}-*"
        echo "       xcodebuild -resolvePackageDependencies $BUILD_TARGET_DISPLAY -scheme $SCHEME"
    fi

    exit 0
elif [ "$HAS_CACHE_CORRUPT" = "yes" ] \
    && [ "$ERROR_COUNT" -eq 0 ] \
    && [ "$ERROR_DEPS_COUNT" -eq 0 ]; then
    # Build fail nhưng chỉ vì cache corrupt, không có errors nào
    # Lưu ý: chưa chắc chắn 100% source code OK — chỉ là không có errors thật
    echo ""
    echo "[STATUS] CACHE_CORRUPT"
    echo "[BUILD_TIME] ${BUILD_TIME}s"
    echo "[ERRORS] 0 detected"
    echo ""
    echo "[HINT] Pre-built framework cache bị corrupt. Đã tự detect."
    echo "       Chạy lần lượt:"
    echo "       1. rm -rf ~/Library/Developer/Xcode/DerivedData/${PROJECT_BASENAME}-*"
    echo "       2. xcodebuild -resolvePackageDependencies $BUILD_TARGET_DISPLAY -scheme $SCHEME"
    echo "       3. bash $0 --scheme $SCHEME"
    exit 2
else
    echo ""
    echo "[STATUS] FAILED"
    echo "[BUILD_TIME] ${BUILD_TIME}s"
    echo "[ERRORS] $ERROR_COUNT"
    echo "[ERRORS_DEPS] $ERROR_DEPS_COUNT"
    echo "[WARNINGS] $WARNING_COUNT"

    # In errors trong source code của project
    if [ -n "$ERRORS_PROJECT" ] && [ "$ERROR_COUNT" -gt 0 ]; then
        echo ""
        echo "[ERRORS]"
        echo "$ERRORS_PROJECT"
    fi

    # In errors trong Pods/SPM (chỉ khi build FAILED)
    if [ -n "$ERRORS_DEPS" ] && [ "$ERROR_DEPS_COUNT" -gt 0 ]; then
        echo ""
        echo "[ERRORS_DEPS] (Pods/SPM)"
        echo "$ERRORS_DEPS"
    fi
    # Chỉ hiển thị count warnings — không list chi tiết (errors mới quan trọng)

    # Nếu lỗi do pre-built framework corrupt, gợi ý clean
    if grep -qE "(swiftinterface|swiftmodule).*error" "$BUILD_LOG"; then
        echo ""
        echo "[HINT] Pre-built framework cache bị corrupt."
        echo "       Chạy: rm -rf ~/Library/Developer/Xcode/DerivedData/${PROJECT_BASENAME}-*"
        echo "       Sau đó: xcodebuild -resolvePackageDependencies $BUILD_TARGET_DISPLAY -scheme $SCHEME"
    fi

    exit 1
fi
