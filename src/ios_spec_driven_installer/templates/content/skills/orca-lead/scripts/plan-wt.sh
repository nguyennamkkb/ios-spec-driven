#!/bin/bash
# Open, list and close one git worktree per plan: worktree plan-<slug> on branch plan/<slug>.
# Usage:
#   plan-wt.sh open <slug> [--base <ref>]
#   plan-wt.sh status
#   plan-wt.sh close <slug> [--force]   (--force: drop a dirty or unmerged worktree; an unmerged branch is kept)

set -euo pipefail

repo=$(git rev-parse --path-format=absolute --git-common-dir | sed 's#/\.git$##')
cmd="${1:-}"

worktree_path() {
    git -C "$repo" worktree list --porcelain | awk -v b="refs/heads/plan/$1" '
        /^worktree /{p=substr($0,10)} $0=="branch " b {print p; exit}'
}

case "$cmd" in
open)
    slug="${2:?slug required}"; shift 2
    base=main
    [ "${1:-}" = "--base" ] && base="${2:?ref required}"
    if [ -n "$(worktree_path "$slug")" ]; then
        echo "[EXISTS] $(worktree_path "$slug")"; exit 0
    fi
    alive=$(git -C "$repo" worktree list --porcelain | grep -c '^branch refs/heads/plan/' || true)
    if [ "$alive" -ge 3 ]; then
        echo "[LIMIT] $alive plan worktrees alive; merge and close one first (plan-wt.sh status)"; exit 5
    fi
    orca worktree create --name "plan-$slug" --branch "plan/$slug" --base-branch "$base" \
        --repo "path:$repo" --setup skip --json | grep -v '"_keepalive"' >/dev/null
    path=$(worktree_path "$slug")
    [ -n "$path" ] || { echo "[FAILED] worktree for plan/$slug not found"; exit 1; }
    echo "[OPEN] $path"
    echo "[BRANCH] plan/$slug from $base @ $(git -C "$path" rev-parse --short HEAD)"
    ;;
status)
    git -C "$repo" worktree list --porcelain | awk '/^worktree /{p=substr($0,10)} /^branch refs\/heads\/plan\//{print p" "substr($0,19)}' |
    while read -r path branch; do
        counts=$(git -C "$repo" rev-list --left-right --count "main...$branch")
        dirty=$(git -C "$path" status --porcelain | wc -l | tr -d ' ')
        echo "$branch  ahead $(echo "$counts" | awk '{print $2}') behind $(echo "$counts" | awk '{print $1}')  dirty $dirty  $(git -C "$path" log -1 --format='%h %s')  $path"
    done
    ;;
close)
    slug="${2:?slug required}"
    force="${3:-}"
    path=$(worktree_path "$slug")
    [ -n "$path" ] || { echo "[MISSING] no worktree on plan/$slug"; exit 1; }
    if [ "$force" != "--force" ]; then
        if [ -n "$(git -C "$path" status --porcelain)" ]; then
            echo "[DIRTY] uncommitted changes in $path; commit them or pass --force"; exit 2
        fi
        if ! git -C "$repo" merge-base --is-ancestor "plan/$slug" main; then
            echo "[UNMERGED] plan/$slug is not merged into main; pass --force to drop it"; exit 3
        fi
    fi
    orca terminal close --worktree "path:$path" --all --json | grep -v '"_keepalive"' >/dev/null || true
    if ! git -C "$repo" merge-base --is-ancestor "plan/$slug" main; then
        git -C "$repo" branch -f "kept/$slug" "plan/$slug" >/dev/null
        echo "[KEPT] unmerged work saved as branch kept/$slug"
    fi
    orca worktree rm --worktree "path:$path" --force --json | grep -v '"_keepalive"' >/dev/null
    for _ in $(seq 1 60); do [ -d "$path" ] || break; sleep 3; done
    [ -d "$path" ] && { echo "[PENDING] $path still being deleted; rerun close later"; exit 4; }
    git -C "$repo" worktree prune
    if ! git -C "$repo" rev-parse --verify --quiet "refs/heads/plan/$slug" >/dev/null; then
        echo "[CLOSED] plan/$slug (orca removed the branch with the worktree)"
    elif git -C "$repo" merge-base --is-ancestor "plan/$slug" main; then
        git -C "$repo" branch -d "plan/$slug" >/dev/null
        echo "[CLOSED] plan/$slug (branch deleted)"
    else
        echo "[CLOSED] worktree removed; unmerged branch plan/$slug kept (git branch -D plan/$slug to drop it)"
    fi
    ;;
*)
    echo "Usage: $0 open <slug> [--base <ref>] | status | close <slug> [--force]"; exit 1
    ;;
esac
