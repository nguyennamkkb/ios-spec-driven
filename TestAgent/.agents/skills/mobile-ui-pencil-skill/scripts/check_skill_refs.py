#!/usr/bin/env python3
"""
Validate local Markdown links inside the skill package.

Usage:
    python3 scripts/check_skill_refs.py
"""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
md_files = list(ROOT.rglob("*.md"))
link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
problems = []

for md in md_files:
    text = md.read_text(encoding="utf-8")
    for target in link_re.findall(text):
        if "://" in target or target.startswith("#") or target.startswith("mailto:"):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        resolved = (md.parent / target).resolve()
        if not resolved.exists():
            problems.append((md.relative_to(ROOT), target))

# Also validate the canonical files named in SKILL.md as inline code.
required = [
    "references/pencil-runtime.md",
    "references/screen-frame.md",
    "references/layout-grammar.md",
    "references/grouping.md",
    "references/alignment.md",
    "references/spacing.md",
    "references/layout-tokens.md",
    "references/typography.md",
    "references/components.md",
    "references/navigation.md",
    "references/states.md",
    "references/accessibility.md",
    "references/visual-hierarchy.md",
    "references/design-review.md",
    "recipes/screen-with-bottom-cta.md",
    "recipes/screen-with-tabbar.md",
    "recipes/form-screen.md",
    "recipes/list-screen.md",
    "recipes/detail-screen.md",
    "recipes/onboarding-screen.md",
    "recipes/bottom-sheet.md",
    "evals/layout-evals.md",
    "evals/visual-evals.md",
    "evals/scoring-rubric.md",
]

for rel in required:
    if not (ROOT / rel).exists():
        problems.append(("SKILL.md", rel))

if problems:
    print("FAILED")
    for source, target in problems:
        print(f"- {source}: missing {target}")
    sys.exit(1)

print(f"OK: checked {len(md_files)} markdown files.")
