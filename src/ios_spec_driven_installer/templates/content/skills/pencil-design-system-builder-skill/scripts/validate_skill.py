#!/usr/bin/env python3

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

required_files = [
    "SKILL.md",
    "README.md",
    "catalog/component-catalog.md",
    "references/reference-analysis.md",
    "references/color-system.md",
    "references/typography.md",
    "references/tokens.md",
    "references/component-architecture.md",
    "references/component-authoring.md",
    "evals/completeness-eval.md",
    "evals/consistency-eval.md",
    "evals/reference-fidelity-eval.md",
]

problems = []

for rel in required_files:
    if not (ROOT / rel).exists():
        problems.append(f"Missing required file: {rel}")

catalog = ROOT / "catalog/component-catalog.md"
if catalog.exists():
    text = catalog.read_text(encoding="utf-8")
    names = re.findall(r"\|\s*\d+\s*\|\s*`([^`]+)`\s*\|", text)
    unique = sorted(set(names))
    if len(unique) < 60:
        problems.append(f"Only {len(unique)} unique components found; need >= 60.")
    else:
        print(f"Unique components: {len(unique)}")

reference = ROOT / "assets/reference-moodtracker.png"
if not reference.exists():
    problems.append("Bundled reference image is missing.")

if problems:
    print("FAILED")
    for p in problems:
        print(f"- {p}")
    sys.exit(1)

md_count = len(list(ROOT.rglob("*.md")))
print(f"Markdown files: {md_count}")
print("OK: skill package validated.")
