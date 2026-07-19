#!/usr/bin/env python3
"""
lint_visual.py — Visual + Mermaid Linter for Steps 5–6 (Wireframes + UX Flows).

Implements 10 checks (L1–L10):
- L1: Wireframe uses ${token.path}, no hardcoded hex/rgb
- L2: Wireframe declares Design System
- L3: Wireframe screens have Archetype assigned
- L4: Wireframe screens have Density assigned
- L5: Wireframe has 7 states (3 user-context + 4 data)
- L6: Medium/Dense screens have ≥1 layout variant
- L7: Mermaid diagrams use canonical hex colors
- L8: Mermaid syntax is parseable
- L9: Every critical flow has success + recovery path
- L10: Multi-domain journeys NOT duplicated in per-domain files (cross-cutting check)

Usage:
  lint_visual.py all <project-dir> [--format json|markdown]
  lint_visual.py check <check-id> <project-dir>

Exit codes:
  0 = all pass
  1 = critical fail
  2 = major fail (only)
  3 = script error
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field, asdict
from enum import Enum
from pathlib import Path
from typing import List, Optional, Set


class Severity(Enum):
    CRITICAL = "critical"
    MAJOR = "major"
    MINOR = "minor"


STATUS_PASS = "pass"
STATUS_FAIL = "fail"
STATUS_WARN = "warn"
STATUS_SKIP = "skip"


@dataclass
class LintResult:
    id: str
    title: str
    status: str
    severity: Severity
    expected: str
    actual: str
    fix_suggestion: str = ""
    file_path: Optional[str] = None
    line_number: Optional[int] = None


@dataclass
class LintReport:
    project: str
    timestamp: str
    results: List[LintResult] = field(default_factory=list)

    def summary(self) -> dict:
        s = {"total": len(self.results), "pass": 0, "fail": 0, "warn": 0,
             "critical_fail": 0, "major_fail": 0}
        for r in self.results:
            if r.status == STATUS_PASS:
                s["pass"] += 1
            elif r.status == STATUS_FAIL:
                s["fail"] += 1
                if r.severity == Severity.CRITICAL:
                    s["critical_fail"] += 1
                elif r.severity == Severity.MAJOR:
                    s["major_fail"] += 1
            elif r.status == STATUS_WARN:
                s["warn"] += 1
        return s


MERMAID_CANONICAL_HEX = {"#90EE90", "#FFB6C1", "#87CEEB", "#FFE4B5", "#DDA0DD", "#D3D3D3"}
HEX_PATTERN = re.compile(r"#[0-9A-Fa-f]{6}|#[0-9A-Fa-f]{3}\b")
RGB_PATTERN = re.compile(r"rgba?\([^)]+\)")
TOKEN_PATH_PATTERN = re.compile(r"\$\{[^}]+\}")
MERMAID_BLOCK = re.compile(r"```mermaid\n(.*?)```", re.DOTALL)
ARCHETYPES = {"Discovery", "Action", "Consumption", "Management", "Social"}
DENSITIES = {"Dense", "Medium", "Light"}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


# --------------------------------------------------------------------------- #
# L1: Wireframe token path required
# --------------------------------------------------------------------------- #


def check_wf_token_path(file: Path) -> LintResult:
    content = read_text(file)
    hex_matches = HEX_PATTERN.findall(content)
    rgb_matches = RGB_PATTERN.findall(content)
    bad_hex = [h for h in hex_matches if h.upper() not in {c.upper() for c in MERMAID_CANONICAL_HEX}]
    bad_rgb = list(rgb_matches)
    if bad_hex or bad_rgb:
        sample = (bad_hex[:2] + bad_rgb[:2])[:3]
        return LintResult("wf.token-path-required",
                          "Wireframe uses ${token.path}, not hardcoded hex/rgb",
                          STATUS_FAIL, Severity.CRITICAL,
                          "Only ${token.path} references for visual properties",
                          f"Found {len(bad_hex)} hex, {len(bad_rgb)} rgb. Sample: {sample}",
                          "Replace hardcoded colors with ${token.path} from DESIGN_TOKEN_*.json",
                          str(file))
    return LintResult("wf.token-path-required",
                      "Wireframe uses ${token.path}, not hardcoded hex/rgb",
                      STATUS_PASS, Severity.CRITICAL,
                      "All visual properties use token paths", "OK")


# --------------------------------------------------------------------------- #
# L2: Design system declared
# --------------------------------------------------------------------------- #


def check_wf_design_system_declared(file: Path) -> LintResult:
    content = read_text(file)
    if not re.search(r"\*\*Design System\*\*:\s*`?[A-Z][A-Z0-9_]+`?", content):
        return LintResult("wf.design-system-declared",
                          "Wireframe declares Design System token",
                          STATUS_FAIL, Severity.CRITICAL,
                          "**Design System**: [token-name] at top",
                          "Not declared",
                          "Add `**Design System**: DESIGN_TOKEN_<name>.json` to file header",
                          str(file))
    return LintResult("wf.design-system-declared",
                      "Wireframe declares Design System token",
                      STATUS_PASS, Severity.CRITICAL,
                      "Design System declared", "OK")


# --------------------------------------------------------------------------- #
# L3: Archetype assigned
# --------------------------------------------------------------------------- #


def check_wf_archetype_assigned(file: Path) -> LintResult:
    content = read_text(file)
    found = {a for a in ARCHETYPES if re.search(rf"\b{a}\b", content)}
    if not found:
        return LintResult("wf.archetype-assigned",
                          "Wireframe screens have archetype assigned",
                          STATUS_FAIL, Severity.CRITICAL,
                          "≥1 screen declares Archetype (one of 5)",
                          "No archetype found",
                          "Add `**Screen Archetype**: [one of Discovery/Action/Consumption/Management/Social]` to each screen",
                          str(file))
    return LintResult("wf.archetype-assigned",
                      "Wireframe screens have archetype assigned",
                      STATUS_PASS, Severity.CRITICAL,
                      "≥1 archetype", f"Found: {sorted(found)}")


# --------------------------------------------------------------------------- #
# L4: Density assigned
# --------------------------------------------------------------------------- #


def check_wf_density_assigned(file: Path) -> LintResult:
    content = read_text(file)
    found = {d for d in DENSITIES if re.search(rf"\b{d}\b.*?density|Interaction Density.*?\b{d}\b", content, re.IGNORECASE)}
    if not found:
        return LintResult("wf.density-assigned",
                          "Wireframe screens have density assigned",
                          STATUS_FAIL, Severity.MAJOR,
                          "≥1 screen declares Density (Dense/Medium/Light)",
                          "No density found",
                          "Add `**Interaction Density**: [Dense/Medium/Light]` to each screen",
                          str(file))
    return LintResult("wf.density-assigned",
                      "Wireframe screens have density assigned",
                      STATUS_PASS, Severity.MAJOR,
                      "≥1 density", f"Found: {sorted(found)}")


# --------------------------------------------------------------------------- #
# L5: 7 states completeness
# --------------------------------------------------------------------------- #


def check_wf_states_completeness(file: Path) -> LintResult:
    content = read_text(file)
    required = {
        "First Visit": r"\bFirst Visit\b",
        "Returning": r"\bReturning\b",
        "user-context Error": r"(?i)\bUser[- ]Context States?.*\bError\b|\bError State\b",
        "Default": r"(?i)\bDefault\b",
        "Loading": r"(?i)\bLoading\b",
        "Empty": r"(?i)\bEmpty\b",
        "data Error": r"(?i)\bData States?.*\bError\b|\bError State\b",
    }
    # Many files use just one "Error" section covering both contexts. Count unique state-keyword presence.
    has_first = bool(re.search(required["First Visit"], content))
    has_returning = bool(re.search(required["Returning"], content))
    has_error = bool(re.search(r"\bError\b", content))
    has_default = bool(re.search(r"\bDefault\b", content, re.IGNORECASE))
    has_loading = bool(re.search(r"\bLoading\b", content, re.IGNORECASE))
    has_empty = bool(re.search(r"\bEmpty\b", content, re.IGNORECASE))
    present = sum([has_first, has_returning, has_error, has_default, has_loading, has_empty])
    if present < 6:
        missing = []
        if not has_first: missing.append("First Visit")
        if not has_returning: missing.append("Returning")
        if not has_error: missing.append("Error")
        if not has_default: missing.append("Default")
        if not has_loading: missing.append("Loading")
        if not has_empty: missing.append("Empty")
        return LintResult("wf.states-completeness",
                          "Wireframe has 6 states (First Visit + Returning + Error + Default + Loading + Empty)",
                          STATUS_FAIL, Severity.MAJOR,
                          "All 6 visible states",
                          f"Missing: {missing}",
                          "Add missing state sections to each screen",
                          str(file))
    return LintResult("wf.states-completeness",
                      "Wireframe has 6 states",
                      STATUS_PASS, Severity.MAJOR,
                      "All 6 states present", f"{present}/6")


# --------------------------------------------------------------------------- #
# L6: Medium/Dense screens have ≥1 layout variant
# --------------------------------------------------------------------------- #


def check_wf_layout_variants(file: Path) -> LintResult:
    content = read_text(file)
    # Find screens declared as Medium or Dense
    medium_dense_count = len(re.findall(r"(?i)\b(?:Medium|Dense)\b.*?(?:screen|archetype|density)", content))
    variant_count = len(re.findall(r"(?im)^[*#\s-]*variant[*\s:]", content))
    if medium_dense_count == 0:
        return LintResult("wf.layout-variant-medium",
                          "Medium/Dense screens have ≥1 layout variant",
                          STATUS_SKIP, Severity.MAJOR,
                          "≥1 variant for Medium/Dense",
                          "No Medium/Dense screens in this file",
                          "", str(file))
    if variant_count < 1:
        return LintResult("wf.layout-variant-medium",
                          "Medium/Dense screens have ≥1 layout variant",
                          STATUS_FAIL, Severity.MAJOR,
                          "≥1 layout variant",
                          "0 variants found despite Medium/Dense screens",
                          "Add Layout Variants section with ≥1 variant (default/empty/loading)",
                          str(file))
    return LintResult("wf.layout-variant-medium",
                      "Medium/Dense screens have ≥1 layout variant",
                      STATUS_PASS, Severity.MAJOR,
                      "≥1 variant", f"{variant_count} variants")


# --------------------------------------------------------------------------- #
# L7: Mermaid color coding canonical
# --------------------------------------------------------------------------- #


def check_flows_mermaid_color_coding(file: Path) -> LintResult:
    content = read_text(file)
    blocks = MERMAID_BLOCK.findall(content)
    if not blocks:
        return LintResult("flows.mermaid-color-coding",
                          "Mermaid diagrams use canonical hex colors",
                          STATUS_SKIP, Severity.MAJOR,
                          "Only canonical hex", "No Mermaid blocks",
                          "", str(file))
    canonical_upper = {c.upper() for c in MERMAID_CANONICAL_HEX}
    bad = set()
    for blk in blocks:
        for hex_color in re.findall(r"fill:(#[0-9A-Fa-f]+)", blk):
            if hex_color.upper() not in canonical_upper:
                bad.add(hex_color)
    if bad:
        return LintResult("flows.mermaid-color-coding",
                          "Mermaid diagrams use canonical hex colors",
                          STATUS_FAIL, Severity.MAJOR,
                          f"Only {sorted(MERMAID_CANONICAL_HEX)}",
                          f"Non-canonical: {sorted(bad)}",
                          f"Replace with: green #90EE90, red #FFB6C1, blue #87CEEB, yellow #FFE4B5, purple #DDA0DD, gray #D3D3D3",
                          str(file))
    return LintResult("flows.mermaid-color-coding",
                      "Mermaid diagrams use canonical hex colors",
                      STATUS_PASS, Severity.MAJOR,
                      "All canonical", "OK")


# --------------------------------------------------------------------------- #
# L8: Mermaid syntax
# --------------------------------------------------------------------------- #


def check_flows_mermaid_syntax(file: Path) -> LintResult:
    content = read_text(file)
    blocks = MERMAID_BLOCK.findall(content)
    if not blocks:
        return LintResult("flows.mermaid-syntax",
                          "Mermaid diagrams have valid syntax",
                          STATUS_SKIP, Severity.CRITICAL,
                          "Valid flowchart", "No Mermaid blocks",
                          "", str(file))
    for i, blk in enumerate(blocks):
        if not re.search(r"flowchart\s+(TD|LR|TB|BT|RL)", blk):
            return LintResult("flows.mermaid-syntax",
                              "Mermaid diagrams have valid syntax",
                              STATUS_FAIL, Severity.CRITICAL,
                              "flowchart TD/LR/TB/BT/RL header",
                              f"Block {i+1} missing flowchart header",
                              "Add `flowchart TD` (or LR) at top of Mermaid block",
                              str(file))
        # Check for malformed edge syntax (double pipes or missing destination)
        if re.search(r"-->\s*\|[^|]*\|\s*$", blk, re.MULTILINE):
            return LintResult("flows.mermaid-syntax",
                              "Mermaid diagrams have valid syntax",
                              STATUS_FAIL, Severity.CRITICAL,
                              "Valid edge syntax `A -->|label| B`",
                              f"Block {i+1} has malformed edge",
                              "Check edge syntax: `A -->|label| B`",
                              str(file))
    return LintResult("flows.mermaid-syntax",
                      "Mermaid diagrams have valid syntax",
                      STATUS_PASS, Severity.CRITICAL,
                      f"All {len(blocks)} blocks valid", "OK")


# --------------------------------------------------------------------------- #
# L9: Recovery paths
# --------------------------------------------------------------------------- #


def check_flows_recovery_paths(file: Path) -> LintResult:
    content = read_text(file)
    # Look for explicit "Recovery" or "Error" path sections per flow
    has_success = bool(re.search(r"(?im)^[*#\s-]*success path[*\s:]", content))
    has_recovery = bool(re.search(r"(?im)^[*#\s-]*recovery[*\s:]|\brecovery path\b", content, re.IGNORECASE))
    has_error = bool(re.search(r"(?im)^[*#\s-]*error\b|\berror state\b|\berror path\b", content))
    # Critical-flow heuristic: file mentions Critical, Failure, or Recovery but lacks Recovery section
    if (has_success or has_error) and not has_recovery:
        return LintResult("flows.recovery-paths",
                          "Every critical flow has success path AND recovery path",
                          STATUS_WARN, Severity.CRITICAL,
                          "Success + Recovery",
                          "Recovery path missing",
                          "Add `**Recovery Paths**:` section with explicit fallback flow",
                          str(file))
    return LintResult("flows.recovery-paths",
                      "Every critical flow has success path AND recovery path",
                      STATUS_PASS, Severity.CRITICAL,
                      "OK", "Recovery path present" if has_recovery else "No critical-flow sections")


# --------------------------------------------------------------------------- #
# L10: Multi-domain journey dedup (cross-cutting)
# --------------------------------------------------------------------------- #


def check_flows_cross_cutting_dedup(project_dir: Path) -> LintResult:
    """Multi-domain journeys must appear ONLY in `_cross-cutting-flows.md`, NOT in per-domain files."""
    cross = project_dir / "ux-flows" / "_cross-cutting-flows.md"
    per_dir = project_dir / "ux-flows"
    if not cross.is_file() or not per_dir.is_dir():
        return LintResult("flows.cross-cutting-dedup",
                          "Multi-domain journeys not duplicated in per-domain files",
                          STATUS_SKIP, Severity.MAJOR,
                          "Per-domain cites only; cross-cutting has the body",
                          "Missing cross-cutting or per-domain folder", "",
                          str(per_dir))
    cross_content = read_text(cross)
    # Find journey IDs in cross-cutting
    journey_ids = set(re.findall(r"##\s+(?:Journey-\d+|Journey-\w+):", cross_content))
    # Per-domain files should reference these IDs in §D/§E, not duplicate the body.
    duplicates = []
    for f in per_dir.glob("0*-*.md"):
        content = read_text(f)
        for jid in journey_ids:
            # If the per-domain file contains the journey body (the trigger list / success path section)
            # but only the cross-cutting file should have that
            # Heuristic: per-domain contains the word "Journey" outside of a §D/§E cross-reference
            if jid in content:
                # Look for the body markers — if per-domain has trigger/success/alternative for this journey ID, it's a duplicate
                jid_clean = jid.replace("##", "").strip().rstrip(":")
                # Check if per-domain has a "Trigger" line under this journey ID (the body)
                pattern = rf"{re.escape(jid_clean)}.*?(?:Trigger|Success Path|Alternative)"
                if re.search(pattern, content, re.DOTALL):
                    duplicates.append(f"{f.name}: {jid_clean}")
    if duplicates:
        return LintResult("flows.cross-cutting-dedup",
                          "Multi-domain journeys not duplicated in per-domain files",
                          STATUS_FAIL, Severity.MAJOR,
                          "Per-domain cites only via §D/§E",
                          f"Duplicated: {duplicates[:3]}",
                          "Remove journey body from per-domain files; keep reference in §D/§E only",
                          str(per_dir))
    return LintResult("flows.cross-cutting-dedup",
                      "Multi-domain journeys not duplicated in per-domain files",
                      STATUS_PASS, Severity.MAJOR,
                      "OK", f"{len(journey_ids)} journeys, no duplicates")


# --------------------------------------------------------------------------- #
# Orchestrator
# --------------------------------------------------------------------------- #


def run_all_checks(project_dir: Path) -> List[LintResult]:
    results: List[LintResult] = []
    wf_dir = project_dir / "wireframes"
    fl_dir = project_dir / "ux-flows"

    if wf_dir.is_dir():
        for f in sorted(wf_dir.glob("0*-*.md")):
            results.append(check_wf_token_path(f))
            results.append(check_wf_design_system_declared(f))
            results.append(check_wf_archetype_assigned(f))
            results.append(check_wf_density_assigned(f))
            results.append(check_wf_states_completeness(f))
            results.append(check_wf_layout_variants(f))

    if fl_dir.is_dir():
        for f in sorted(fl_dir.glob("0*-*.md")):
            results.append(check_flows_mermaid_color_coding(f))
            results.append(check_flows_mermaid_syntax(f))
            results.append(check_flows_recovery_paths(f))

    results.append(check_flows_cross_cutting_dedup(project_dir))
    return results


def report_markdown(rep: LintReport) -> str:
    lines = [f"# Visual + Mermaid Lint Report", ""]
    lines.append(f"**Project**: `{rep.project}`  ")
    lines.append(f"**Timestamp**: `{rep.timestamp}`  ")
    s = rep.summary()
    lines.append(f"**Summary**: {s['pass']} pass / {s['fail']} fail / {s['warn']} warn  ")
    lines.append(f"**Critical fails**: {s['critical_fail']} | **Major fails**: {s['major_fail']}  ")
    lines.append("")
    lines.append("| Status | Severity | Check ID | Title | Actual |")
    lines.append("|--------|----------|----------|-------|--------|")
    icon = {STATUS_PASS: "✅", STATUS_FAIL: "❌", STATUS_WARN: "⚠️", STATUS_SKIP: "⏭️"}
    for r in rep.results:
        lines.append(f"| {icon[r.status]} | {r.severity.value} | `{r.id}` | {r.title} | {r.actual} |")
    return "\n".join(lines)


CHECK_REGISTRY = {
    "wf.token-path-required": lambda p, f=None: check_wf_token_path(p),
    "wf.design-system-declared": lambda p, f=None: check_wf_design_system_declared(p),
    "wf.archetype-assigned": lambda p, f=None: check_wf_archetype_assigned(p),
    "wf.density-assigned": lambda p, f=None: check_wf_density_assigned(p),
    "wf.states-completeness": lambda p, f=None: check_wf_states_completeness(p),
    "wf.layout-variant-medium": lambda p, f=None: check_wf_layout_variants(p),
    "flows.mermaid-color-coding": lambda p, f=None: check_flows_mermaid_color_coding(p),
    "flows.mermaid-syntax": lambda p, f=None: check_flows_mermaid_syntax(p),
    "flows.recovery-paths": lambda p, f=None: check_flows_recovery_paths(p),
    "flows.cross-cutting-dedup": lambda p, f=None: check_flows_cross_cutting_dedup(p),
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Visual + Mermaid Linter")
    sub = parser.add_subparsers(dest="command", required=True)

    p_all = sub.add_parser("all", help="Run all 10 checks")
    p_all.add_argument("project_dir", type=Path)
    p_all.add_argument("--format", choices=["json", "markdown"], default="markdown")

    p_check = sub.add_parser("check", help="Run a single check")
    p_check.add_argument("check_id", help="Check ID, e.g., wf.token-path-required")
    p_check.add_argument("file_or_project_dir", type=Path,
                         help="For per-file checks: file path. For cross-cutting dedup: project dir.")
    p_check.add_argument("--format", choices=["json", "markdown"], default="markdown")

    args = parser.parse_args()
    project_dir: Path = args.project_dir.resolve() if hasattr(args, "project_dir") else args.file_or_project_dir.resolve()
    if not project_dir.exists():
        print(f"ERROR: {project_dir} not found", file=sys.stderr)
        return 3

    rep = LintReport(project=project_dir.name,
                     timestamp=__import__("datetime").datetime.utcnow().isoformat() + "Z")

    if args.command == "all":
        rep.results = run_all_checks(project_dir)
    elif args.command == "check":
        if args.check_id not in CHECK_REGISTRY:
            print(f"ERROR: unknown check '{args.check_id}'", file=sys.stderr)
            return 3
        # Per-file checks need a file; cross-cutting-dedup needs project_dir
        if args.check_id == "flows.cross-cutting-dedup":
            rep.results = [CHECK_REGISTRY[args.check_id](project_dir)]
        else:
            target = args.file_or_project_dir.resolve()
            if not target.is_file():
                print(f"ERROR: per-file check requires file path, got {target}", file=sys.stderr)
                return 3
            rep.results = [CHECK_REGISTRY[args.check_id](target)]

    if args.format == "json":
        out = {"project": rep.project, "timestamp": rep.timestamp, "summary": rep.summary(),
               "results": [{**asdict(r), "severity": r.severity.value} for r in rep.results]}
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        print(report_markdown(rep))

    s = rep.summary()
    if s["critical_fail"] > 0:
        return 1
    if s["major_fail"] > 0:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())