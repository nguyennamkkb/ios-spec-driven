# Git forensics — read history to find the hotspots

Idea (Adam Tornhill, *Your Code as a Crime Scene*): code that changes often **and** is complex is where bugs breed and effort concentrates. Git history tells what current code doesn't say: what breaks often, who understands what, which files always change together.

All commands below are read-only. Shallow-clone repo (`git rev-parse --is-shallow-repository` = true) → history results are incomplete, note it.

## 1. Overview

```bash
git log --reverse --format='%ad %an' --date=short | head -1   # first commit
git log -1 --format='%ad %an — %s' --date=short               # latest commit
git rev-list --count HEAD                                      # total commits
git shortlog -sn --no-merges --since="12 months ago" | head    # active contributors, 12 months
git branch -r --sort=-committerdate | head                     # live branches
git tag --sort=-creatordate | head                             # most recent releases
```

## 2. Hotspots (changed often)

```bash
git log --since="12 months ago" --name-only --format= \
  | grep -vE '(^$|lock|\.lock$|\.pbxproj$|package-lock|yarn\.lock|\.snap$)' \
  | sort | uniq -c | sort -rn | head -20
```

Combine with file length to rank risk:
```bash
git log --since="12 months ago" --name-only --format= | grep -v '^$' | sort | uniq -c | sort -rn | head -40 \
  | while read n f; do [ -f "$f" ] && printf "%5d times  %6d lines  %s\n" "$n" "$(wc -l < "$f")" "$f"; done \
  | sort -k1,1nr -k3,3nr | head -15
```
Files with both many changes and long length → top candidates for risk and for careful reading.

## 3. Ownership (who understands what)

```bash
git shortlog -sn --no-merges -- path/to/module | head -5     # top editors of a module
git log --format='%an' -- path/to/file | sort | uniq -c | sort -rn | head -3
```
Only 1 person edits an important module → bus factor = 1 → record as risk, and that's the person to ask.

## 4. Temporal coupling (files always changed together)

```bash
FILE=src/cart/CartService.ts
git log --since="12 months ago" --format='%H' -- "$FILE" \
  | while read c; do git show --name-only --format= "$c"; done \
  | grep -v "^$FILE$" | grep -v '^$' | sort | uniq -c | sort -rn | head -10
```
Files that travel together but live in different modules → hidden dependency; changing this file likely means changing the other.

## 5. History of a feature / decision

```bash
git log --oneline -- path/to/feature | head -20             # evolution of a directory
git log -S "functionName" --oneline | head                   # commits adding/removing a symbol
git log --grep="refund" -i --oneline | head                  # commits mentioning a topic
git blame -w -C -L 120,160 path/to/file                       # who/when wrote this hunk (ignore whitespace, follow moves)
git log -L :functionName:path/to/file | head -80             # history of one function
```
Commit/PR messages often explain *why* — something rarely found in code.

## 6. Quality signals

```bash
git log --since="6 months ago" -i --grep='fix\|bug\|hotfix\|revert' --name-only --format= \
  | grep -v '^$' | sort | uniq -c | sort -rn | head -10      # files hit by bugfixes most
git log --since="6 months ago" --oneline | grep -ci revert   # revert count
```

## 7. Reading the results

| Signal | Interpretation |
|---|---|
| Hotspot in a config/DI file | Normal — a connection point |
| Hotspot in one very long domain file | God object, high risk, test before changing |
| Many bugfixes in the same file | Fragile logic; read existing tests first |
| Module untouched for > 1 year | Stable *or* dead code — check whether it's still called |
| Recent commits all in one area | Under active development — merge-conflict prone, ask the team |
