#!/bin/bash
# Open, list and close one git worktree per plan through Paseo.
#   wt.sh open <slug> [--base <ref>] [--background]
#   wt.sh status
#   wt.sh close <slug> [--force]    (unmerged branch is saved as kept/<slug>)
set -euo pipefail

PASEO=${PASEO_BIN:-$(command -v paseo || echo /Applications/Paseo.app/Contents/Resources/bin/paseo)}
repo=$(git rev-parse --path-format=absolute --git-common-dir | sed 's#/\.git$##')
cmd="${1:-}"

worktree_path() {
    git -C "$repo" worktree list --porcelain | awk -v b="refs/heads/plan/$1" '
        /^worktree /{p=substr($0,10)} $0=="branch " b {print p; exit}'
}

workspace_id() {
    "$PASEO" workspace ls --background --json | python3 -c '
import json, sys
path = sys.argv[1]
for workspace in json.load(sys.stdin):
    if workspace.get("cwd") == path:
        print(workspace["workspaceId"])
        break
' "$1"
}

plan_worktrees() {
    git -C "$repo" worktree list --porcelain | grep -c '^branch refs/heads/plan/' || true
}

case "$cmd" in
open)
    slug="${2:?slug required}"
    shift 2
    base=main
    background=""
    while [ $# -gt 0 ]; do
        case "$1" in
            --base) base="${2:?ref required}"; shift 2 ;;
            --background) background="--background"; shift ;;
            *) shift ;;
        esac
    done
    existing=$(worktree_path "$slug")
    if [ -n "$existing" ]; then echo "[EXISTS] $existing"; exit 0; fi
    alive=$(plan_worktrees)
    if [ "$alive" -ge 3 ]; then
        echo "[LIMIT] $alive plan worktrees alive; merge and close one first (wt.sh status)"
        exit 5
    fi
    created=$("$PASEO" workspace create --isolation worktree --mode branch-off \
        --new-branch "plan/$slug" --base "$base" --path "$repo" ${background:+"$background"} --json)
    path=$(python3 -c 'import json,sys; print(json.load(sys.stdin)["cwd"])' <<<"$created")
    echo "[OPEN] $path"
    echo "[BRANCH] plan/$slug from $base @ $(git -C "$path" rev-parse --short HEAD)"
    ;;
status)
    git -C "$repo" worktree list --porcelain |
        awk '/^worktree /{p=substr($0,10)} /^branch refs\/heads\/plan\//{print p" "substr($0,19)}' |
        while read -r path branch; do
            counts=$(git -C "$repo" rev-list --left-right --count "main...$branch")
            dirty=$(git -C "$path" status --porcelain | wc -l | tr -d ' ')
            echo "$branch  ahead $(awk '{print $2}' <<<"$counts") behind $(awk '{print $1}' <<<"$counts")" \
                 "dirty $dirty  $(git -C "$path" log -1 --format='%h %s')  $(workspace_id "$path")  $path"
        done
    ;;
close)
    slug="${2:?slug required}"
    force="${3:-}"
    path=$(worktree_path "$slug")
    if [ -z "$path" ]; then echo "[MISSING] no worktree on plan/$slug"; exit 1; fi
    merged=no
    if git -C "$repo" merge-base --is-ancestor "plan/$slug" main; then merged=yes; fi
    if [ "$force" != "--force" ]; then
        if [ -n "$(git -C "$path" status --porcelain)" ]; then
            echo "[DIRTY] uncommitted changes in $path; commit them or pass --force"
            exit 2
        fi
        if [ "$merged" = no ]; then
            echo "[UNMERGED] plan/$slug is not merged into main; pass --force to drop the worktree"
            exit 3
        fi
    fi
    if [ "$merged" = no ]; then
        git -C "$repo" branch -f "kept/$slug" "plan/$slug" >/dev/null
        echo "[KEPT] unmerged work saved as branch kept/$slug"
    fi
    workspace=$(workspace_id "$path")
    if [ -z "$workspace" ]; then
        echo "[WARN] no Paseo workspace owns $path; removing with git"
        git -C "$repo" worktree remove --force "$path"
    else
        "$PASEO" workspace archive "$workspace" >/dev/null
    fi
    for _ in $(seq 1 60); do [ -d "$path" ] || break; sleep 2; done
    if [ -d "$path" ]; then echo "[PENDING] $path still being deleted; rerun close later"; exit 4; fi
    git -C "$repo" worktree prune
    if [ "$merged" = yes ]; then
        git -C "$repo" branch -d "plan/$slug" >/dev/null
        echo "[CLOSED] plan/$slug (branch deleted)"
    else
        echo "[CLOSED] worktree removed; branch plan/$slug kept (drop with git branch -D plan/$slug)"
    fi
    ;;
*)
    echo "Usage: $0 open <slug> [--base <ref>] [--background] | status | close <slug> [--force]"
    exit 1
    ;;
esac
