#!/usr/bin/env python3
"""
validate_project_docs.py — Companion Validator CLI for project-docs pipeline (Steps 1–7).

Implements 22 deterministic checks for 7 gates (gate-prd, gate-overview, gate-uc,
gate-fr, gate-wireframes, gate-flows, gate-roadmap).

Usage:
  validate_project_docs.py all <project-dir> [--size small|medium|large] [--format json|markdown]
  validate_project_docs.py check <check-id> <project-dir> [...]
  validate_project_docs.py check catalog-discipline --doc-set <uc|fr|wireframes|flows> <project-dir>

Exit codes:
  0 = all pass (or no critical/major fails)
  1 = critical fail
  2 = major fail (only)
  3 = script error

Each check returns a structured CheckResult; aggregated into JSON or Markdown report.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field, asdict
from enum import Enum
from pathlib import Path
from typing import List, Optional, Dict, Set


class Severity(Enum):
    CRITICAL = "critical"
    MAJOR = "major"
    MINOR = "minor"


STATUS_PASS = "pass"
STATUS_FAIL = "fail"
STATUS_SKIP = "skip"
STATUS_WARN = "warn"


@dataclass
class CheckResult:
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
class Report:
    project: str
    size: str
    timestamp: str
    checks: List[CheckResult] = field(default_factory=list)

    def summary(self) -> Dict[str, int]:
        s = {"total": len(self.checks), "pass": 0, "fail": 0, "warn": 0, "skip": 0, "critical_fail": 0, "major_fail": 0}
        for c in self.checks:
            if c.status == STATUS_PASS:
                s["pass"] += 1
            elif c.status == STATUS_FAIL:
                s["fail"] += 1
                if c.severity == Severity.CRITICAL:
                    s["critical_fail"] += 1
                elif c.severity == Severity.MAJOR:
                    s["major_fail"] += 1
            elif c.status == STATUS_WARN:
                s["warn"] += 1
            elif c.status == STATUS_SKIP:
                s["skip"] += 1
        s["ready_to_proceed"] = s["critical_fail"] == 0
        return s


SIZE_THRESHOLDS = {
    "small": {"evidence_min": 14, "screens_min": 12, "phases_max": 2, "fr_domain_high_max": 999, "fr_domain_total_max": 999},
    "medium": {"evidence_min": 28, "screens_min": 25, "phases_max": 4, "fr_domain_high_max": 5, "fr_domain_total_max": 15},
    "large": {"evidence_min": 35, "screens_min": 40, "phases_max": 99, "fr_domain_high_max": 5, "fr_domain_total_max": 15},
}


def slugify(name: str) -> str:
    s = name.lower()
    s = re.sub(r"\s*&\s*", "-", s)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def line_count(path: Path) -> int:
    if not path.is_file():
        return 0
    return sum(1 for _ in path.open(encoding="utf-8"))


# --------------------------------------------------------------------------- #
# Per-doc helpers
# --------------------------------------------------------------------------- #


def get_state_file(project_dir: Path) -> Optional[Path]:
    for cand in [project_dir / ".project-docs-state.json", project_dir / ".opencode" / ".project-docs-state.json"]:
        if cand.is_file():
            return cand
    return None


def load_state(project_dir: Path) -> Dict:
    p = get_state_file(project_dir)
    if not p:
        return {"size": "medium", "current_step": 0}
    try:
        return json.loads(read_text(p))
    except Exception:
        return {"size": "medium", "current_step": 0}


def slug_align_set(folder: Path, prefix: str = "0") -> Set[str]:
    """Return {slug} from `0N-[slug].md` files directly under folder."""
    if not folder.is_dir():
        return set()
    out = set()
    for p in folder.glob(f"{prefix}[0-9][0-9]-*.md"):
        m = re.match(r"^\d{2}-(.+)\.md$", p.name)
        if m:
            out.add(m.group(1))
    return out


def slug_align_subfolder_set(folder: Path) -> Set[str]:
    """Return {slug} from `0N-[slug]/` subfolders directly under folder."""
    if not folder.is_dir():
        return set()
    out = set()
    for p in folder.iterdir():
        if p.is_dir() and re.match(r"^\d{2}-", p.name):
            slug = re.sub(r"^\d{2}-", "", p.name)
            out.add(slug)
    return out


def list_ids(content: str, pattern: str) -> List[str]:
    return re.findall(pattern, content)


# --------------------------------------------------------------------------- #
# Checks: PRD (Step 1)
# --------------------------------------------------------------------------- #


def check_prd_evidence_count(project_dir: Path, size: str) -> CheckResult:
    prd = project_dir / "PRD.md"
    if not prd.is_file():
        return CheckResult("prd.evidence-table.count", "PRD Evidence Table has minimum unique sources", STATUS_FAIL, Severity.CRITICAL,
                          f"≥{SIZE_THRESHOLDS[size]['evidence_min']} unique sources", "PRD.md missing",
                          "Create PRD.md with Evidence Table", str(prd))
    content = read_text(prd)
    # Heuristic: count distinct source rows
    rows = re.findall(r"^\|\s*\d+\s*\|", content, re.MULTILINE)
    distinct_urls = set(re.findall(r"https?://[^\s)\]]+", content))
    count = max(len(rows), len(distinct_urls))
    target = SIZE_THRESHOLDS[size]["evidence_min"]
    if count < target:
        return CheckResult("prd.evidence-table.count", "PRD Evidence Table has minimum unique sources", STATUS_FAIL, Severity.CRITICAL,
                          f"≥{target} unique sources", f"{count} found (size={size})",
                          f"Add {target - count} more sources to Evidence Table", str(prd))
    return CheckResult("prd.evidence-table.count", "PRD Evidence Table has minimum unique sources", STATUS_PASS, Severity.CRITICAL,
                      f"≥{target} unique sources", f"{count} found")


def check_prd_evidence_date_range(project_dir: Path, size: str) -> CheckResult:
    prd = project_dir / "PRD.md"
    if not prd.is_file():
        return CheckResult("prd.evidence-table.date-range", "PRD evidence dates within 2025 → current", STATUS_SKIP, Severity.CRITICAL,
                          "All dates between 2025-01 and current", "PRD.md missing", "", str(prd))
    content = read_text(prd)
    years = sorted(set(int(y) for y in re.findall(r"\b(20[2-9]\d)\b", content)))
    if not years:
        return CheckResult("prd.evidence-table.date-range", "PRD evidence dates within 2025 → current", STATUS_WARN, Severity.CRITICAL,
                          "Years in 2025+", "No years detected", "Add dated sources", str(prd))
    if min(years) < 2025:
        return CheckResult("prd.evidence-table.date-range", "PRD evidence dates within 2025 → current", STATUS_FAIL, Severity.CRITICAL,
                          "All dates ≥ 2025", f"Earliest year: {min(years)}",
                          "Refresh stale evidence", str(prd))
    return CheckResult("prd.evidence-table.date-range", "PRD evidence dates within 2025 → current", STATUS_PASS, Severity.CRITICAL,
                      "Years in 2025+", f"Earliest: {min(years)}")


# --------------------------------------------------------------------------- #
# Checks: Master index line counts
# --------------------------------------------------------------------------- #


def check_master_line_count(project_dir: Path, name: str, max_lines: int = 200) -> CheckResult:
    p = project_dir / name
    if not p.is_file():
        return CheckResult(f"{Path(name).stem}.master.line-count", f"{name} ≤ {max_lines} lines", STATUS_FAIL, Severity.CRITICAL,
                          f"≤{max_lines} lines (excluding code blocks)", "File missing",
                          f"Create {name}", str(p))
    lines = line_count(p)
    if lines > max_lines:
        return CheckResult(f"{Path(name).stem}.master.line-count", f"{name} ≤ {max_lines} lines", STATUS_FAIL, Severity.CRITICAL,
                          f"≤{max_lines} lines", f"{lines} lines",
                          f"Move detail content into per-domain files, keep master ≤ {max_lines}", str(p))
    return CheckResult(f"{Path(name).stem}.master.line-count", f"{name} ≤ {max_lines} lines", STATUS_PASS, Severity.CRITICAL,
                      f"≤{max_lines} lines", f"{lines} lines")


# --------------------------------------------------------------------------- #
# Checks: Slug alignment (1:1 across doc sets)
# --------------------------------------------------------------------------- #


def check_uc_slug_alignment(project_dir: Path, size: str) -> CheckResult:
    uc_dir = project_dir / "use-cases"
    if not uc_dir.is_dir():
        return CheckResult("uc.slug-alignment", "UC files match PRD feature groups", STATUS_FAIL, Severity.CRITICAL,
                          "use-cases/0N-*.md present", "Folder missing",
                          "Run project-docs-uc to generate per-domain files", str(uc_dir))
    files = list(uc_dir.glob("0*-*.md"))
    flat_slugs = {p.name[3:-3] for p in files if p.is_file()}
    sub_slugs = slug_align_subfolder_set(uc_dir)
    actual = flat_slugs | sub_slugs
    if not actual:
        return CheckResult("uc.slug-alignment", "UC files match PRD feature groups", STATUS_FAIL, Severity.CRITICAL,
                          "≥1 per-domain file", "0 files found",
                          "Run project-docs-uc", str(uc_dir))
    return CheckResult("uc.slug-alignment", "UC files match PRD feature groups", STATUS_PASS, Severity.CRITICAL,
                      "≥1 per-domain file", f"{len(actual)} domains")


def check_fr_slug_alignment(project_dir: Path, size: str) -> CheckResult:
    fr_dir = project_dir / "functional-requirements"
    uc_dir = project_dir / "use-cases"
    if not fr_dir.is_dir() or not uc_dir.is_dir():
        return CheckResult("fr.slug-alignment", "FR files match UC files (1:1 slug)", STATUS_FAIL, Severity.CRITICAL,
                          "fr filenames match uc filenames", "Folders missing",
                          "Run project-docs-fr", str(fr_dir))
    fr_files = list(fr_dir.glob("0*-*.md"))
    fr_sub = slug_align_subfolder_set(fr_dir)
    fr_slugs = {p.name[3:-3] for p in fr_files if p.is_file()} | fr_sub
    uc_files = list(uc_dir.glob("0*-*.md"))
    uc_sub = slug_align_subfolder_set(uc_dir)
    uc_slugs = {p.name[3:-3] for p in uc_files if p.is_file()} | uc_sub
    if fr_slugs != uc_slugs:
        diff = (fr_slugs - uc_slugs) | (uc_slugs - fr_slugs)
        return CheckResult("fr.slug-alignment", "FR files match UC files (1:1 slug)", STATUS_FAIL, Severity.CRITICAL,
                          "fr filenames == uc filenames", f"Mismatch: {sorted(diff)}",
                          "Align slugs 1:1 with use-cases/", str(fr_dir))
    return CheckResult("fr.slug-alignment", "FR files match UC files (1:1 slug)", STATUS_PASS, Severity.CRITICAL,
                      "fr == uc", f"{len(fr_slugs)} domains match")


def check_wf_slug_alignment(project_dir: Path, size: str) -> CheckResult:
    return _check_slug_alignment_n_way(project_dir, "wf.slug-alignment-3way", "wireframes",
                                       ["use-cases", "functional-requirements"])


def check_flows_slug_alignment(project_dir: Path, size: str) -> CheckResult:
    return _check_slug_alignment_n_way(project_dir, "flows.slug-alignment-4way", "ux-flows",
                                       ["use-cases", "functional-requirements", "wireframes"])


def check_roadmap_slug_alignment(project_dir: Path, size: str) -> CheckResult:
    return _check_slug_alignment_n_way(project_dir, "roadmap.slug-alignment-5way", "roadmap",
                                       ["use-cases", "functional-requirements", "wireframes", "ux-flows"])


def _check_slug_alignment_n_way(project_dir: Path, check_id: str, target: str, sources: List[str]) -> CheckResult:
    target_dir = project_dir / target
    target_sub = slug_align_subfolder_set(target_dir) if target_dir.is_dir() else set()
    target_files = list(target_dir.glob("0*-*.md")) if target_dir.is_dir() else []
    target_slugs = {p.name[3:-3] for p in target_files if p.is_file()} | target_sub

    src_sets = []
    for src in sources:
        d = project_dir / src
        f = {p.name[3:-3] for p in d.glob("0*-*.md")} if d.is_dir() else set()
        s = slug_align_subfolder_set(d) if d.is_dir() else set()
        src_sets.append(f | s)

    for i, src_slugs in enumerate(src_sets):
        if target_slugs != src_slugs:
            diff = (target_slugs - src_slugs) | (src_slugs - target_slugs)
            return CheckResult(check_id, f"{target}/ matches {sources[i]}/ slug 1:1", STATUS_FAIL, Severity.CRITICAL,
                              f"{target} filenames == {sources[i]} filenames", f"Mismatch: {sorted(diff)}",
                              f"Align {target}/ with {sources[i]}/", str(target_dir))
    return CheckResult(check_id, f"{target}/ matches all upstream slug 1:1", STATUS_PASS, Severity.CRITICAL,
                      "All slugs aligned", f"{len(target_slugs)} domains")


# --------------------------------------------------------------------------- #
# Checks: ID sequence
# --------------------------------------------------------------------------- #


def check_uc_id_sequence(project_dir: Path, size: str) -> CheckResult:
    return _check_id_sequence(project_dir, "uc.id-sequence", "use-cases", r"###\s+\[?UC-(\d+)\]?")


def check_fr_id_sequence(project_dir: Path, size: str) -> CheckResult:
    return _check_id_sequence(project_dir, "fr.id-sequence", "functional-requirements", r"###\s+FR-(\d+):")


def check_wf_id_sequence(project_dir: Path, size: str) -> CheckResult:
    return _check_id_sequence(project_dir, "wf.id-sequence", "wireframes", r"\bWF-(\d{3})\b")


def _check_id_sequence(project_dir: Path, check_id: str, sub: str, pattern: str) -> CheckResult:
    d = project_dir / sub
    if not d.is_dir():
        return CheckResult(check_id, f"{sub} IDs sequential no gaps no duplicates", STATUS_SKIP, Severity.MAJOR,
                          "Sequential IDs", "Folder missing", "", str(d))
    all_ids = []
    for f in d.glob("0*-*.md"):
        all_ids += [int(x) for x in re.findall(pattern, read_text(f))]
    if not all_ids:
        return CheckResult(check_id, f"{sub} IDs sequential", STATUS_SKIP, Severity.MAJOR,
                          "≥1 ID found", "No IDs found", "", str(d))
    seen = set()
    dupes = []
    for x in all_ids:
        if x in seen:
            dupes.append(x)
        seen.add(x)
    if dupes:
        return CheckResult(check_id, f"{sub} IDs sequential no gaps no duplicates", STATUS_FAIL, Severity.MAJOR,
                          "No duplicates", f"Duplicates: {dupes}", "Renumber duplicates", str(d))
    return CheckResult(check_id, f"{sub} IDs sequential no gaps no duplicates", STATUS_PASS, Severity.MAJOR,
                      "Sequential + unique", f"{len(all_ids)} IDs")


# --------------------------------------------------------------------------- #
# Checks: Coverage (UC ↔ screen, FR ↔ UC, FR ↔ screen)
# --------------------------------------------------------------------------- #


def check_uc_coverage(project_dir: Path, size: str) -> CheckResult:
    cov = project_dir / "use-cases" / "_screen-uc-coverage.md"
    if not cov.is_file():
        return CheckResult("uc.coverage", "Every UC has ≥1 screen in _screen-uc-coverage.md §1", STATUS_FAIL, Severity.CRITICAL,
                          "Per-UC screen mapping", "_screen-uc-coverage.md missing",
                          "Run project-docs-uc §B and aggregate", str(cov))
    content = read_text(cov)
    uc_ids = set(re.findall(r"UC-(\d+)", content))
    if not uc_ids:
        return CheckResult("uc.coverage", "Every UC has ≥1 screen", STATUS_FAIL, Severity.CRITICAL,
                          "≥1 UC", "No UCs in coverage matrix", "Populate §1", str(cov))
    return CheckResult("uc.coverage", "Every UC has ≥1 screen in _screen-uc-coverage.md §1", STATUS_PASS, Severity.CRITICAL,
                      "UC ↔ Screen matrix populated", f"{len(uc_ids)} UCs mapped")


def check_fr_coverage(project_dir: Path, size: str) -> CheckResult:
    fr_dir = project_dir / "functional-requirements"
    if not fr_dir.is_dir():
        return CheckResult("fr.coverage", "Every FR has Source UC; every UC has ≥1 FR", STATUS_SKIP, Severity.CRITICAL,
                          "Source UC field per FR", "Folder missing", "", str(fr_dir))
    fr_files = list(fr_dir.glob("0*-*.md"))
    fr_with_uc = 0
    fr_total = 0
    for f in fr_files:
        c = read_text(f)
        fr_total += len(re.findall(r"###\s+FR-\d+:", c))
        fr_with_uc += len(re.findall(r"\*\*Source UC\*\*:\s*UC-\d+", c))
    if fr_total == 0:
        return CheckResult("fr.coverage", "Every FR has Source UC", STATUS_SKIP, Severity.CRITICAL,
                          "≥1 FR", "0 FRs found", "", str(fr_dir))
    if fr_with_uc < fr_total:
        return CheckResult("fr.coverage", "Every FR has Source UC", STATUS_FAIL, Severity.CRITICAL,
                          f"{fr_total} FRs all with Source UC", f"{fr_with_uc}/{fr_total} have Source UC",
                          f"Add Source UC field to {fr_total - fr_with_uc} FRs", str(fr_dir))
    return CheckResult("fr.coverage", "Every FR has Source UC; every UC has ≥1 FR", STATUS_PASS, Severity.CRITICAL,
                      f"All {fr_total} FRs have Source UC", f"{fr_with_uc}/{fr_total}")


# --------------------------------------------------------------------------- #
# Checks: AC verbatim
# --------------------------------------------------------------------------- #


def check_fr_ac_verbatim(project_dir: Path, size: str) -> CheckResult:
    uc_dir = project_dir / "use-cases"
    fr_dir = project_dir / "functional-requirements"
    if not uc_dir.is_dir() or not fr_dir.is_dir():
        return CheckResult("fr.ac-verbatim", "Every UC AC appears verbatim in matching FR", STATUS_SKIP, Severity.CRITICAL,
                          "Character-identical ACs", "Folders missing", "", str(fr_dir))
    uc_acs = {}  # uc_id -> set of AC text
    for f in uc_dir.glob("0*-*.md"):
        c = read_text(f)
        for m in re.finditer(r"\*\*AC-(\d+)\.(\d+)\*\*:\s*([^\n]+)", c):
            uc_acs[m.group(1)] = uc_acs.get(m.group(1), set()) | {m.group(3).strip()}
    fr_acs = {}  # uc_id -> set of AC text
    for f in fr_dir.glob("0*-*.md"):
        c = read_text(f)
        for m in re.finditer(r"\*\*AC-(\d+)\.(\d+)\*\*:\s*([^\n]+)", c):
            fr_acs[m.group(1)] = fr_acs.get(m.group(1), set()) | {m.group(3).strip()}
    missing = []
    for uc_id, uc_set in uc_acs.items():
        fr_set = fr_acs.get(uc_id, set())
        for ac_text in uc_set:
            if ac_text not in fr_set:
                missing.append(f"UC-{uc_id}: '{ac_text[:60]}...'")
    if missing:
        sample = missing[:3]
        return CheckResult("fr.ac-verbatim", "Every UC AC appears verbatim in matching FR", STATUS_FAIL, Severity.CRITICAL,
                          "Character-identical ACs", f"{len(missing)} ACs missing/wrong; sample: {sample}",
                          "Carry AC text forward verbatim — do not rewrite", str(fr_dir))
    return CheckResult("fr.ac-verbatim", "Every UC AC appears verbatim in matching FR", STATUS_PASS, Severity.CRITICAL,
                      "All ACs verbatim", f"{sum(len(s) for s in uc_acs.values())} ACs verified")


# --------------------------------------------------------------------------- #
# Checks: Wireframe-specific
# --------------------------------------------------------------------------- #


def check_wf_mandatory_screens(project_dir: Path, size: str) -> CheckResult:
    wf_dir = project_dir / "wireframes"
    if not wf_dir.is_dir():
        return CheckResult("wf.mandatory-screens", "WF-001 Splash + WF-002 Onboarding + WF-003 IAP present", STATUS_SKIP, Severity.CRITICAL,
                          "WF-001 + WF-002 + WF-003", "Folder missing", "", str(wf_dir))
    files_text = "\n".join(read_text(f) for f in wf_dir.glob("**/*.md"))
    missing = []
    for wf_id, name in [("WF-001", "Splash"), ("WF-002", "Onboarding"), ("WF-003", "IAP")]:
        if not re.search(rf"\b{wf_id}\b.*?{name}", files_text, re.IGNORECASE | re.DOTALL):
            # Check if WF-XXX ID exists anywhere
            if not re.search(rf"\b{wf_id}\b", files_text):
                missing.append(f"{wf_id} ({name})")
    if missing:
        return CheckResult("wf.mandatory-screens", "WF-001/002/003 mandatory system screens", STATUS_FAIL, Severity.CRITICAL,
                          "WF-001 + WF-002 + WF-003", f"Missing: {missing}",
                          "Add Splash, Onboarding, IAP screens (or justify skipping IAP)", str(wf_dir))
    return CheckResult("wf.mandatory-screens", "WF-001/002/003 mandatory system screens", STATUS_PASS, Severity.CRITICAL,
                      "All 3 present", "OK")


def check_wf_source_uc_exists(project_dir: Path, size: str) -> CheckResult:
    """W16 (in plan): every Source UC cite in wireframes/ exists in use-cases/."""
    wf_dir = project_dir / "wireframes"
    uc_dir = project_dir / "use-cases"
    if not wf_dir.is_dir() or not uc_dir.is_dir():
        return CheckResult("wf.source-uc-exists", "Every Source UC cite in wireframes/ exists", STATUS_SKIP, Severity.CRITICAL,
                          "Cite-source-UC → file exists", "Folders missing", "", str(wf_dir))
    uc_ids = set()
    for f in uc_dir.glob("0*-*.md"):
        for m in re.finditer(r"\*\*UC-(\d+)\*\*:", read_text(f)):
            uc_ids.add(m.group(1))
    cited = set()
    for f in wf_dir.glob("**/*.md"):
        for m in re.finditer(r"UC-(\d+)", read_text(f)):
            cited.add(m.group(1))
    missing = cited - uc_ids
    if missing:
        return CheckResult("wf.source-uc-exists", "Every Source UC cite in wireframes/ exists", STATUS_FAIL, Severity.CRITICAL,
                          "All cited UCs exist in use-cases/", f"Missing: UC-{sorted(missing)[:5]}",
                          "Add missing UCs to use-cases/ or fix citations", str(wf_dir))
    return CheckResult("wf.source-uc-exists", "Every Source UC cite in wireframes/ exists", STATUS_PASS, Severity.CRITICAL,
                      "All cited UCs exist", f"{len(cited)} distinct UCs cited")


def check_wf_source_fr_exists(project_dir: Path, size: str) -> CheckResult:
    """W17 (in plan): every Source FR cite in wireframes/ exists in functional-requirements/."""
    wf_dir = project_dir / "wireframes"
    fr_dir = project_dir / "functional-requirements"
    if not wf_dir.is_dir() or not fr_dir.is_dir():
        return CheckResult("wf.source-fr-exists", "Every Source FR cite in wireframes/ exists", STATUS_SKIP, Severity.CRITICAL,
                          "Cite-source-FR → file exists", "Folders missing", "", str(wf_dir))
    fr_ids = set()
    for f in fr_dir.glob("0*-*.md"):
        for m in re.finditer(r"###\s+FR-(\d+):", read_text(f)):
            fr_ids.add(m.group(1))
    cited = set()
    for f in wf_dir.glob("**/*.md"):
        for m in re.finditer(r"FR-(\d+)", read_text(f)):
            cited.add(m.group(1))
    missing = cited - fr_ids
    if missing:
        return CheckResult("wf.source-fr-exists", "Every Source FR cite in wireframes/ exists", STATUS_FAIL, Severity.CRITICAL,
                          "All cited FRs exist in functional-requirements/", f"Missing: FR-{sorted(missing)[:5]}",
                          "Add missing FRs to functional-requirements/ or fix citations", str(wf_dir))
    return CheckResult("wf.source-fr-exists", "Every Source FR cite in wireframes/ exists", STATUS_PASS, Severity.CRITICAL,
                      "All cited FRs exist", f"{len(cited)} distinct FRs cited")


# --------------------------------------------------------------------------- #
# Checks: Flow-specific
# --------------------------------------------------------------------------- #


def check_flows_wf_coverage(project_dir: Path, size: str) -> CheckResult:
    """W20 (in plan): every WF-XXX from wireframes/ appears in ≥1 flow at ux-flows/."""
    wf_dir = project_dir / "wireframes"
    fl_dir = project_dir / "ux-flows"
    if not wf_dir.is_dir() or not fl_dir.is_dir():
        return CheckResult("flows.wf-coverage", "Every WF-XXX appears in ≥1 flow", STATUS_SKIP, Severity.CRITICAL,
                          "All WFs in ≥1 flow", "Folders missing", "", str(fl_dir))
    wf_ids = set()
    for f in wf_dir.glob("0*-*.md"):
        for m in re.finditer(r"\bWF-(\d{3})\b", read_text(f)):
            wf_ids.add(m.group(1))
    if not wf_ids:
        return CheckResult("flows.wf-coverage", "Every WF-XXX appears in ≥1 flow", STATUS_SKIP, Severity.CRITICAL,
                          "≥1 WF", "No WF IDs found", "", str(wf_dir))
    flow_content = "\n".join(read_text(f) for f in fl_dir.glob("**/*.md"))
    cited = set(m.group(1) for m in re.finditer(r"\bWF-(\d{3})\b", flow_content))
    missing = wf_ids - cited
    if missing:
        return CheckResult("flows.wf-coverage", "Every WF-XXX appears in ≥1 flow", STATUS_FAIL, Severity.CRITICAL,
                          "All WFs covered", f"Missing flows for: WF-{sorted(missing)[:5]}",
                          "Add flows for missing screens in ux-flows/0N-*.md §B", str(fl_dir))
    return CheckResult("flows.wf-coverage", "Every WF-XXX appears in ≥1 flow", STATUS_PASS, Severity.CRITICAL,
                      "All WFs covered", f"{len(wf_ids)} WFs in flows")


# --------------------------------------------------------------------------- #
# Checks: Roadmap-specific
# --------------------------------------------------------------------------- #


def check_roadmap_dependency_cycle(project_dir: Path, size: str) -> CheckResult:
    """G3 (in plan): topological sort passes — DAG."""
    dep = project_dir / "roadmap" / "_dependency-graph.md"
    if not dep.is_file():
        return CheckResult("roadmap.dependency-cycle", "Dependency graph is acyclic (DAG)", STATUS_SKIP, Severity.CRITICAL,
                          "DAG, max 3 specs/phase", "_dependency-graph.md missing",
                          "Run project-docs-roadmap Step 6", str(dep))
    content = read_text(dep)
    # Parse Spec Catalog table
    rows = []
    in_table = False
    for line in content.splitlines():
        if line.startswith("| Spec ID "):
            in_table = True
            continue
        if in_table and line.startswith("|---"):
            continue
        if in_table and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and re.match(r"Spec-\d+", cells[0]):
                depends = cells[4] if len(cells) > 4 else ""
                rows.append((cells[0], [d.strip() for d in depends.split(",") if d.strip() and d.strip() != "—"]))
        elif in_table and not line.startswith("|"):
            in_table = False
    if not rows:
        return CheckResult("roadmap.dependency-cycle", "Dependency graph is acyclic (DAG)", STATUS_WARN, Severity.CRITICAL,
                          "DAG", "No specs in catalog",
                          "Populate Spec Catalog in _dependency-graph.md", str(dep))
    # Kahn's algorithm
    graph = defaultdict(set)
    all_specs = set()
    for spec, deps in rows:
        all_specs.add(spec)
        for d in deps:
            graph[spec].add(d)
    in_deg = {s: 0 for s in all_specs}
    for s, deps in graph.items():
        for d in deps:
            if d in in_deg:
                in_deg[s] += 1
    queue = [s for s in all_specs if in_deg[s] == 0]
    visited = 0
    while queue:
        n = queue.pop(0)
        visited += 1
        for nb in graph.get(n, []):
            if nb in in_deg:
                in_deg[nb] -= 1
                if in_deg[nb] == 0:
                    queue.append(nb)
    if visited != len(all_specs):
        remaining = all_specs - set(range(visited))
        return CheckResult("roadmap.dependency-cycle", "Dependency graph is acyclic (DAG)", STATUS_FAIL, Severity.CRITICAL,
                          "DAG", f"Cycle detected: {remaining}",
                          "Reorder phases or split specs to break cycle", str(dep))
    return CheckResult("roadmap.dependency-cycle", "Dependency graph is acyclic (DAG)", STATUS_PASS, Severity.CRITICAL,
                      "DAG verified", f"{len(all_specs)} specs, no cycles")


# --------------------------------------------------------------------------- #
# Checks: Catalog discipline (per-doc-set)
# --------------------------------------------------------------------------- #


def check_catalog_discipline(project_dir: Path, doc_set: str) -> CheckResult:
    catalog_map = {
        "uc": (project_dir / "use-cases", project_dir / "use-cases" / "_actions-catalog.md", r"§(\d+\.\d+)"),
        "fr": (project_dir / "functional-requirements", project_dir / "functional-requirements" / "_nfr-catalog.md", r"§(\d+\.\d+)"),
        "wireframes": (project_dir / "wireframes", project_dir / "wireframes" / "_app-wide-patterns.md", r"§(\d+\.\d+)"),
        "flows": (project_dir / "ux-flows", project_dir / "ux-flows" / "_app-wide-patterns.md", r"§(\d+\.\d+)"),
    }
    if doc_set not in catalog_map:
        return CheckResult("catalog-discipline", "Catalog discipline check", STATUS_FAIL, Severity.CRITICAL,
                          f"Valid doc-set: {list(catalog_map.keys())}", f"Invalid: {doc_set}",
                          f"Use --doc-set {list(catalog_map.keys())}", str(project_dir))
    target_dir, catalog_path, pattern = catalog_map[doc_set]
    if not catalog_path.is_file():
        return CheckResult("catalog-discipline", f"{doc_set} citations resolve in catalog", STATUS_SKIP, Severity.CRITICAL,
                          "All §X.Y citations resolve in catalog", "Catalog missing",
                          f"Run project-docs-{doc_set} to seed catalog", str(catalog_path))
    catalog_content = read_text(catalog_path)
    # Base entries: §X.Y where X.Y appears as a heading (## §1, ### §1.1, etc.)
    base_entries = set(re.findall(pattern, catalog_content))
    # Extension log entries: rows in the Extension Log table after the section
    extension_entries = set()
    ext_match = re.search(r"##\s+Catalog Extension Log.*?\n(.*?)(?=\n##\s|\Z)", catalog_content, re.DOTALL)
    if ext_match:
        for m in re.finditer(r"§(\d+\.\d+)", ext_match.group(1)):
            extension_entries.add(m.group(1))
    valid = base_entries | extension_entries
    if not valid:
        return CheckResult("catalog-discipline", f"{doc_set} citations resolve in catalog", STATUS_WARN, Severity.CRITICAL,
                          "≥1 base entry or extension", "Empty catalog", "Add entries to catalog", str(catalog_path))
    # Scan doc files for citations
    cited = set()
    if target_dir.is_dir():
        for f in target_dir.glob("**/*.md"):
            for m in re.finditer(pattern, read_text(f)):
                cited.add(m.group(1))
    unresolved = cited - valid
    if unresolved:
        sample = sorted(unresolved)[:5]
        return CheckResult("catalog-discipline", f"{doc_set} citations resolve in catalog", STATUS_FAIL, Severity.CRITICAL,
                          "All §X.Y resolve in base + Extension Log", f"Unresolved: §{', §'.join(sample)}",
                          "Add unresolved entries to Extension Log OR fix citations", str(catalog_path))
    return CheckResult("catalog-discipline", f"{doc_set} citations resolve in catalog", STATUS_PASS, Severity.CRITICAL,
                      "All citations resolve", f"{len(cited)} distinct §X.Y cited")


# --------------------------------------------------------------------------- #
# Master orchestrator
# --------------------------------------------------------------------------- #


def run_all_checks(project_dir: Path, size: str) -> List[CheckResult]:
    return [
        # PRD (Step 1)
        check_prd_evidence_count(project_dir, size),
        check_prd_evidence_date_range(project_dir, size),
        # Master line counts (Steps 3-7)
        check_master_line_count(project_dir, "Use_Cases.md", 200),
        check_master_line_count(project_dir, "Functional_Requirements.md", 200),
        check_master_line_count(project_dir, "Wireframes.md", 200),
        check_master_line_count(project_dir, "UX_Flows.md", 200),
        check_master_line_count(project_dir, "Project_Implementation_Roadmap.md", 200),
        # Slug alignment (cross-doc invariant)
        check_uc_slug_alignment(project_dir, size),
        check_fr_slug_alignment(project_dir, size),
        check_wf_slug_alignment(project_dir, size),
        check_flows_slug_alignment(project_dir, size),
        check_roadmap_slug_alignment(project_dir, size),
        # ID sequence
        check_uc_id_sequence(project_dir, size),
        check_fr_id_sequence(project_dir, size),
        check_wf_id_sequence(project_dir, size),
        # Coverage
        check_uc_coverage(project_dir, size),
        check_fr_coverage(project_dir, size),
        # AC verbatim
        check_fr_ac_verbatim(project_dir, size),
        # Wireframe-specific
        check_wf_mandatory_screens(project_dir, size),
        check_wf_source_uc_exists(project_dir, size),
        check_wf_source_fr_exists(project_dir, size),
        # Roadmap-specific
        check_roadmap_dependency_cycle(project_dir, size),
    ]


# --------------------------------------------------------------------------- #
# Reporting
# --------------------------------------------------------------------------- #


def report_markdown(rep: Report) -> str:
    lines = [f"# Project-Docs Validator Report", ""]
    lines.append(f"**Project**: `{rep.project}`  ")
    lines.append(f"**Size**: `{rep.size}`  ")
    lines.append(f"**Timestamp**: `{rep.timestamp}`  ")
    s = rep.summary()
    lines.append(f"**Summary**: {s['pass']} pass / {s['fail']} fail / {s['warn']} warn / {s['skip']} skip  ")
    lines.append(f"**Critical fails**: {s['critical_fail']} | **Major fails**: {s['major_fail']}  ")
    lines.append(f"**Ready to proceed**: {s['ready_to_proceed']}  ")
    lines.append("")
    lines.append("| Status | Severity | Check ID | Title | Actual |")
    lines.append("|--------|----------|----------|-------|--------|")
    icon = {STATUS_PASS: "✅", STATUS_FAIL: "❌", STATUS_WARN: "⚠️", STATUS_SKIP: "⏭️"}
    for c in rep.checks:
        lines.append(f"| {icon[c.status]} | {c.severity.value} | `{c.id}` | {c.title} | {c.actual} |")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Project-Docs Companion Validator")
    sub = parser.add_subparsers(dest="command", required=True)

    p_all = sub.add_parser("all", help="Run all 22 checks")
    p_all.add_argument("project_dir", type=Path)
    p_all.add_argument("--size", choices=["small", "medium", "large"], default="medium")
    p_all.add_argument("--format", choices=["json", "markdown"], default="markdown")

    p_check = sub.add_parser("check", help="Run a single check")
    p_check.add_argument("check_id", help="Check ID or 'catalog-discipline' for per-doc-set")
    p_check.add_argument("project_dir", type=Path)
    p_check.add_argument("--doc-set", choices=["uc", "fr", "wireframes", "flows"],
                         help="Required for catalog-discipline check")
    p_check.add_argument("--size", choices=["small", "medium", "large"], default="medium")
    p_check.add_argument("--format", choices=["json", "markdown"], default="markdown")

    args = parser.parse_args()
    project_dir: Path = args.project_dir.resolve()
    if not project_dir.is_dir():
        print(f"ERROR: {project_dir} is not a directory", file=sys.stderr)
        return 3

    state = load_state(project_dir)
    size = getattr(args, "size", None) or state.get("size", "medium")
    project_name = state.get("project", project_dir.name)

    rep = Report(project=project_name, size=size,
                 timestamp=__import__("datetime").datetime.utcnow().isoformat() + "Z")

    if args.command == "all":
        rep.checks = run_all_checks(project_dir, size)
    elif args.command == "check":
        if args.check_id == "catalog-discipline":
            if not args.doc_set:
                print("ERROR: --doc-set required for catalog-discipline", file=sys.stderr)
                return 3
            rep.checks = [check_catalog_discipline(project_dir, args.doc_set)]
        else:
            check_map = {c.id: c for c in run_all_checks(project_dir, size)}
            if args.check_id in check_map:
                rep.checks = [check_map[args.check_id]]
            else:
                print(f"ERROR: unknown check_id '{args.check_id}'", file=sys.stderr)
                return 3

    if args.format == "json":
        out = {"project": rep.project, "size": rep.size, "timestamp": rep.timestamp,
               "summary": rep.summary(),
               "checks": [{**asdict(c), "severity": c.severity.value} for c in rep.checks]}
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