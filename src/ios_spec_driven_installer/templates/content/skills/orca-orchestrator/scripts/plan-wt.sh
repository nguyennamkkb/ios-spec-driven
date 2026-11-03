#!/bin/bash
# One git worktree per plan (plan-<slug> on branch plan/<slug>). Wrapper for worktrees.py — see its --help.
#   plan-wt.sh status | open <slug> [--base REF] | park <slug> | close <slug> | drop <slug> --yes | tidy [--dry-run]
exec python3 "$(cd "$(dirname "$0")" && pwd)/worktrees.py" "$@"
