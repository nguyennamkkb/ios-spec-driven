#!/bin/bash
# Runs XCTest on a booted simulator with concise, actionable output.
set -euo pipefail

scheme_override=""
only_testing=()
timeout_seconds="${XCODEBUILD_TEST_TIMEOUT:-900}"
finish_grace_seconds="${XCODEBUILD_FINISH_GRACE:-30}"
stall_seconds="${XCODEBUILD_STALL_SECONDS:-180}"
test_allowance_seconds="${XCODEBUILD_TEST_ALLOWANCE:-120}"

usage() {
    echo "Usage: $0 [--scheme NAME] [--only-testing IDENTIFIER]... [--timeout SECONDS]"
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --scheme)
            [ "$#" -ge 2 ] || { usage; exit 1; }
            scheme_override="$2"
            shift 2
            ;;
        --scheme=*) scheme_override="${1#*=}"; shift ;;
        --only-testing)
            [ "$#" -ge 2 ] || { usage; exit 1; }
            only_testing+=("$2")
            shift 2
            ;;
        --only-testing=*) only_testing+=("${1#*=}"); shift ;;
        --timeout)
            [ "$#" -ge 2 ] || { usage; exit 1; }
            timeout_seconds="$2"
            shift 2
            ;;
        --timeout=*) timeout_seconds="${1#*=}"; shift ;;
        -h|--help) usage; exit 0 ;;
        *)
            echo "[STATUS] UNKNOWN_ARG"
            echo "Unknown argument: $1"
            usage
            exit 1
            ;;
    esac
done

if ! [[ "$timeout_seconds" =~ ^[1-9][0-9]*$ ]]; then
    echo "[STATUS] INVALID_TIMEOUT"
    echo "--timeout must be a positive number of seconds."
    exit 1
fi

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
project_dir="$(pwd)"
test_log=$(mktemp -t xcodebuild_test_log)
timeout_marker=$(mktemp -t xcodebuild_test_timeout)
rm -f "$timeout_marker"
source "$script_dir/run-lock.sh"

cleanup() {
    rm -f "$test_log" "$timeout_marker"
    release_run_lock
}
trap cleanup EXIT

workspace=$(ls -d *.xcworkspace 2>/dev/null | head -1 || true)
project=$(ls -d *.xcodeproj 2>/dev/null | head -1 || true)
if [ -z "$workspace" ] && [ -z "$project" ]; then
    echo "[STATUS] NO_PROJECT"
    echo "No .xcworkspace or .xcodeproj found in $project_dir"
    exit 1
fi

if [ -n "$workspace" ]; then
    target_type="workspace"
    target_path="$project_dir/$workspace"
    build_target=("-workspace" "$target_path")
    project_name="$workspace"
else
    target_type="project"
    target_path="$project_dir/$project"
    build_target=("-project" "$target_path")
    project_name="$project"
fi
project_basename="${project_name%%.*}"

if [ -n "$scheme_override" ]; then
    scheme="$scheme_override"
    echo "[SCHEME] $scheme (override)"
else
    scheme=$(xcodebuild "${build_target[@]}" -list -json 2>/dev/null | python3 -c '
import json, sys
data = json.load(sys.stdin)
schemes = data.get(sys.argv[1], {}).get("schemes", [])
project_name = sys.argv[2]
if project_name in schemes:
    print(project_name)
else:
    ignored = ("test", "widget", "pods", "firebase", "google")
    for candidate in schemes:
        if not any(word in candidate.lower() for word in ignored):
            print(candidate)
            break
' "$target_type" "$project_basename" || true)
    if [ -z "$scheme" ]; then
        echo "[STATUS] NO_SCHEME"
        echo "No app scheme was found in $project_name; pass --scheme NAME."
        exit 1
    fi
    echo "[SCHEME] $scheme (auto-detected)"
fi

acquire_run_lock "$project_dir/.build-cli" || exit $?

sim_output=$("$script_dir/check-simulator.sh")
echo "$sim_output" | grep -E '^\[' | head -3
if echo "$sim_output" | grep -q 'NO_SIMULATOR'; then
    echo "[STATUS] NO_SIMULATOR"
    exit 1
fi
udid=$(echo "$sim_output" | awk '/^\[UDID\]/{print $2}')

"$script_dir/kill-processes.sh" "--$target_type" "$target_path" | grep -E '^\['

test_selection_args=()
if [ "${#only_testing[@]}" -gt 0 ]; then
    for identifier in "${only_testing[@]}"; do
        test_selection_args+=("-only-testing:$identifier")
    done
fi

cores=$(sysctl -n hw.ncpu 2>/dev/null || echo 4)
if [ "$cores" -gt 8 ]; then jobs=8; else jobs="$cores"; fi

echo "[TESTING]..."
start_time=$(date +%s)
test_exit=0
test_command=(
    xcodebuild test
    "${build_target[@]}"
    -scheme "$scheme"
    -destination "platform=iOS Simulator,id=$udid"
    -derivedDataPath "$project_dir/.build-cli"
    -configuration Debug
    -parallel-testing-enabled NO
    -maximum-concurrent-test-simulator-destinations 1
    -test-timeouts-enabled YES
    -default-test-execution-time-allowance "$test_allowance_seconds"
    COMPILER_INDEX_STORE_ENABLE=NO
    ONLY_ACTIVE_ARCH=YES
    BUILD_LIBRARY_FOR_DISTRIBUTION=NO
    -jobs "$jobs"
)
if [ "${#test_selection_args[@]}" -gt 0 ]; then
    test_command+=("${test_selection_args[@]}")
fi
# Keep the Mac awake for the whole run: an idle sleep pauses xcodebuild and
# the simulator, and the run then looks hung for as long as the Mac sleeps.
caffeinate -i -w "$$" < /dev/null > /dev/null 2>&1 &

"${test_command[@]}" > "$test_log" 2>&1 < /dev/null &
xcodebuild_pid=$!
echo "[LIVE_LOG] $test_log"

# Poll a wall-clock deadline in this shell instead of a background `sleep`
# watchdog: a backgrounded `sleep` outlives the script and keeps the caller's
# stdout pipe open, so `script | sed` waits for it to finish.
# xcodebuild sometimes prints its final result ("** TEST … **", XCTest's
# "Test Suite 'Selected tests' …" or Swift Testing's "Test run with N tests …")
# and then never exits, or stops writing while the simulator sits idle. Both used to wait
# for the full deadline: stop after a short grace once the result line is
# out, and treat a log that has not grown for stall_seconds as hung.
finish_pattern="\\*\\* TEST (SUCCEEDED|FAILED|EXECUTE FAILED|INTERRUPTED) \\*\\*|^Test Suite '(Selected tests|All tests)' (passed|failed)|Test run with [0-9]+ tests?.* (passed|failed)"
suite_started_pattern="Test Suite '(Selected tests|All tests)' started"
suite_ended_pattern="Test Suite '(Selected tests|All tests)' (passed|failed)"
# Unit and UI tests run as separate bundles, each printing its own
# "Selected tests" result, so a result line only means the run is over when
# every started suite has ended.
run_finished() {
    grep -qE "\\*\\* TEST (SUCCEEDED|FAILED|EXECUTE FAILED|INTERRUPTED) \\*\\*" "$test_log" && return 0
    grep -qE "$finish_pattern" "$test_log" || return 1
    local started ended
    started=$(grep -cE "$suite_started_pattern" "$test_log" || true)
    ended=$(grep -cE "$suite_ended_pattern" "$test_log" || true)
    [ "$ended" -ge "$started" ]
}
deadline=$((start_time + timeout_seconds))
finished_at=""
finished_hung=no
stalled=no
last_size=-1
last_growth=$start_time
while kill -0 "$xcodebuild_pid" 2>/dev/null; do
    now=$(date +%s)
    size=$(wc -c < "$test_log" 2>/dev/null || echo 0)
    if [ "$size" -ne "$last_size" ]; then
        last_size=$size
        last_growth=$now
    fi
    if run_finished; then
        finished_at=${finished_at:-$now}
    else
        finished_at=""
    fi
    if [ -n "$finished_at" ] && [ $((now - finished_at)) -ge "$finish_grace_seconds" ] && [ $((now - last_growth)) -ge "$finish_grace_seconds" ]; then
        finished_hung=yes
        "$script_dir/kill-processes.sh" "--$target_type" "$target_path" >> "$test_log" 2>&1 || true
        break
    fi
    if [ -z "$finished_at" ] && [ $((now - last_growth)) -ge "$stall_seconds" ]; then
        stalled=yes
        touch "$timeout_marker"
        "$script_dir/kill-processes.sh" "--$target_type" "$target_path" >> "$test_log" 2>&1 || true
        break
    fi
    if [ "$now" -ge "$deadline" ]; then
        if run_finished; then
            finished_hung=yes
            "$script_dir/kill-processes.sh" "--$target_type" "$target_path" >> "$test_log" 2>&1 || true
            break
        fi
        touch "$timeout_marker"
        "$script_dir/kill-processes.sh" "--$target_type" "$target_path" >> "$test_log" 2>&1 || true
        break
    fi
    sleep 1
done
wait "$xcodebuild_pid" 2>/dev/null || test_exit=$?
if [ "$finished_hung" = yes ]; then
    if grep -qE "\\*\\* TEST (FAILED|EXECUTE FAILED|INTERRUPTED) \\*\\*|^Test Suite '(Selected tests|All tests)' failed|Test run with [0-9]+ tests?.* failed" "$test_log"; then test_exit=1; else test_exit=0; fi
fi
end_time=$(date +%s)
test_time=$((end_time - start_time))
cp "$test_log" "$project_dir/.build-cli/last-test.log" 2>/dev/null || true

test_summary=$(grep -E 'Executed [0-9]+ tests?, with ([0-9]+ tests? skipped and )?[0-9]+ failures?' "$test_log" | tail -1 || true)
test_count=$(printf '%s\n' "$test_summary" | sed -nE 's/.*Executed ([0-9]+) tests?, with.*/\1/p')
skipped_count=$(printf '%s\n' "$test_summary" | sed -nE 's/.*with ([0-9]+) tests? skipped and.*/\1/p')
failure_count=$(printf '%s\n' "$test_summary" | sed -nE 's/.*(with|and) ([0-9]+) failures?.*/\2/p')
# Swift Testing has no XCTest "Executed N tests" line. It ends with
# "✔/✘ Test run with N tests in M suites …" and marks each failed test with
# "✘ Test name() failed"; parallel runs print "Test case '…' failed" instead.
swift_test_count=$(grep -E 'Test run with [0-9]+ tests?' "$test_log" | tail -1 | sed -nE 's/.*Test run with ([0-9]+) tests?.*/\1/p' || true)
swift_failure_count=$(grep -cE "^✘ Test [^ ]+\(.*\) failed|^Test case '.*' failed" "$test_log" || true)
test_count=$(( ${test_count:-0} + ${swift_test_count:-0} ))
failure_count=$(( ${failure_count:-0} + ${swift_failure_count:-0} ))
# Only compiler-shaped errors ("error: …" or "path:line:col: error: …"); runtime
# log lines such as "save failed with error: …" are not build errors.
compile_errors=$(grep -E '(^|: )error:' "$test_log" | grep -v -E '^[[:space:]]{8,}error:|swiftinterface|swiftmodule|could not read priors|sendLog|print\(|/Pods/|SourcePackages/|\.build/checkouts/' || true)
test_failures=$(grep -E "Test Case '.*' failed|^Test case '.*' failed|recorded an issue|:[0-9]+: error:" "$test_log" || true)
warnings=$(grep -E 'warning:' "$test_log" | grep -v -E '^[[:space:]]{8,}warning:|swiftinterface|swiftmodule|DEBUG_INFORMATION_FORMAT|Skipping duplicate build file|no rule to process file|Could not read priors|/Pods/|SourcePackages/|\.build/checkouts/' | head -50 || true)
compile_error_count=$(printf '%s\n' "$compile_errors" | grep -c 'error:' || true)
warning_count=$(printf '%s\n' "$warnings" | grep -c 'warning:' || true)
cache_corrupt=no
grep -qE '(swiftinterface|swiftmodule).*error' "$test_log" && cache_corrupt=yes || true

echo
if [ "$finished_hung" = yes ]; then
    echo "[HINT] xcodebuild printed its result but did not exit; it was stopped and the status comes from the result line."
fi
if [ -f "$timeout_marker" ]; then
    echo "[STATUS] TIMEOUT"
    echo "[TEST_TIME] ${test_time}s"
    if [ "$stalled" = yes ]; then
        echo "[HINT] The log did not grow for ${stall_seconds}s before any result line; the run was stopped as hung."
    else
        echo "[HINT] The run exceeded ${timeout_seconds}s and was stopped to release simulator resources."
    fi
    echo "[LOG] $project_dir/.build-cli/last-test.log"
    echo
    echo "[LAST_LINES]"
    tail -n 15 "$test_log" | cut -c1-300
    exit 3
fi
if [ "$test_exit" -eq 0 ]; then
    echo "[STATUS] SUCCESS"
    echo "[TESTS] $test_count"
    [ -n "$skipped_count" ] && echo "[SKIPPED] $skipped_count"
    echo "[FAILURES] 0"
    echo "[ERRORS] $compile_error_count"
    echo "[WARNINGS] $warning_count"
    echo "[TEST_TIME] ${test_time}s"
    exit 0
fi
if [ "$cache_corrupt" = yes ] && [ "$compile_error_count" -eq 0 ]; then
    echo "[STATUS] CACHE_CORRUPT"
    echo "[TEST_TIME] ${test_time}s"
    echo "[HINT] A pre-built framework cache error was detected."
    exit 2
fi

echo "[STATUS] FAILED"
echo "[TESTS] $test_count"
[ -n "$skipped_count" ] && echo "[SKIPPED] $skipped_count"
echo "[FAILURES] $failure_count"
echo "[ERRORS] $compile_error_count"
echo "[WARNINGS] $warning_count"
echo "[TEST_TIME] ${test_time}s"
if [ -n "$test_failures" ]; then
    echo
    echo "[TEST_FAILURES]"
    echo "$test_failures"
fi
if [ -n "$compile_errors" ]; then
    echo
    echo "[ERRORS]"
    echo "$compile_errors"
fi
exit 1
