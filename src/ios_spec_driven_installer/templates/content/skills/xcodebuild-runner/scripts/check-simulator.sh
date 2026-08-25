#!/bin/bash
# Kiểm tra simulator đang booted. Nếu không có → báo user bật.
# Output format:
#   [STATUS] BOOTED | NO_SIMULATOR
#   [DEVICE] iPhone 17 (iOS 27.0)
#   [UDID] D696F193-FF6D-4D58-BD1E-30CE439EA8D5

set -e

# Tìm simulator đang booted
BOOTED_LINE=$(xcrun simctl list devices booted 2>/dev/null | grep -E "Booted" | head -1 || true)

if [ -z "$BOOTED_LINE" ]; then
    echo "[STATUS] NO_SIMULATOR"
    echo ""
    echo "Không tìm thấy simulator đang bật."
    echo ""
    echo "Available simulators:"
    echo ""
    # Chỉ list iPhone/iPad, không list watchOS/tvOS
    xcrun simctl list devices available 2>/dev/null | grep -E "^\s+(iPhone|iPad)" | grep -v "unavailable" | head -10
    echo ""
    echo "Vui lòng mở Simulator app và bật 1 device, sau đó chạy lại."
    exit 0
fi

# Parse device name và UDID
# Format: "    iPhone 17 (D696F193-FF6D-4D58-BD1E-30CE439EA8D5) (Booted)"
# UDID là UUID 36 chars (hex + dashes), khác với "Booted" text
UDID=$(echo "$BOOTED_LINE" | grep -oE '[A-F0-9]{8}-[A-F0-9]{4}-[A-F0-9]{4}-[A-F0-9]{4}-[A-F0-9]{12}' | head -1)
# Tách phần trước UDID bằng awk, lấy phần đầu (device name)
# Trim cả trailing "( " nếu có
DEVICE_NAME=$(echo "$BOOTED_LINE" | awk -F"($UDID)" '{print $1}' | sed -E 's/[[:space:]]+\($//' | xargs)

# Lấy iOS version
IOS_VERSION=$(xcrun simctl list devices booted 2>/dev/null | grep -B1 "$UDID" | grep -oE "iOS [0-9.]+" | head -1 || echo "iOS unknown")

echo "[STATUS] BOOTED"
echo "[DEVICE] $DEVICE_NAME ($IOS_VERSION)"
echo "[UDID] $UDID"
