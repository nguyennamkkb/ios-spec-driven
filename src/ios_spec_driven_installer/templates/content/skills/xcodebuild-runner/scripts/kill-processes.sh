#!/bin/bash
# Kill các processes xcodebuild/swift-frontend đang chạy để giải phóng RAM/CPU
# Kill: xcodebuild, swift-frontend, swift-driver, clang, ld, lld, dsymutil, clang-frontend

set -e

KILLED=0
PATTERNS=(
    "xcodebuild"
    "swift-frontend"
    "swift-driver"
    "clang"
    "ld "
    "lld"
    "dsymutil"
    "clang-frontend"
)

for pattern in "${PATTERNS[@]}"; do
    PIDS=$(pgrep -f "$pattern" 2>/dev/null | grep -v "$$" | grep -v "grep" || true)
    for pid in $PIDS; do
        # Chỉ kill nếu user-owned process
        if ps -p "$pid" -o user= 2>/dev/null | grep -q "$USER"; then
            kill -TERM "$pid" 2>/dev/null || true
            KILLED=$((KILLED + 1))
        fi
    done
done

# Đợi 1s để processes cleanup
sleep 1

# Force kill nếu còn sót
for pattern in "${PATTERNS[@]}"; do
    PIDS=$(pgrep -f "$pattern" 2>/dev/null | grep -v "$$" | grep -v "grep" || true)
    for pid in $PIDS; do
        if ps -p "$pid" -o user= 2>/dev/null | grep -q "$USER"; then
            kill -KILL "$pid" 2>/dev/null || true
        fi
    done
done

if [ $KILLED -gt 0 ]; then
    echo "[KILLED] $KILLED processes"
else
    echo "[OK] No processes to kill"
fi
