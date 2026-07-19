#!/usr/bin/env python3
"""
validate_dependency_graph.py — Dependency Graph Validator for Step 7 (Roadmap).

Implements 10 graph-structure checks:
- G1:  Spec catalog table format valid
- G2:  Every Depends-on edge resolves to existing Spec ID
- G3:  No cycle (topological sort passes — DAG)
- G4:  Max 3 specs per phase
- G5:  Phase ordering: edges point from later to earlier phase
- G6:  Every FR covered by ≥1 Spec (Covers FR field)
- G7:  Every WF-XXX owned by exactly 1 Spec
- G8:  No code blocks in roadmap files
- G9:  Sub-spec folder depth ≤ 2 levels
- G10: Phase count matches project size scaling

Usage:
  validate_dependency_graph.py all <project-dir> --size medium
  validate_dependency_graph.py check <check-id> <project-dir>

Exit codes: 0=pass, 1=critical, 2=major, 3=error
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
from typing import List, Optional, Dict, Set, Tuple


class Severity(Enum):
    CRITICAL = "critical"
    MAJOR = "major"
    MINOR = "minor"


STATUS_PASS = "pass"
STATUS_FAIL = "fail"
STATUS_WARN = "warn"
STATUS_SKIP = "skip"


@dataclass
class GraphResult:
    id: str
    title: str
    status: str
    severity: Severity
    expected: str
    actual: str
    fix_suggestion: str = ""
    file_path: Optional[str] = None


@dataclass
class GraphReport:
    project: str
    size: str
    timestamp: str
    results: List[GraphResult] = field(default_factory=list)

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


SIZE_PHASES = {"small": (1, 2), "medium": (2, 4), "large": (4, 99)}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def parse_spec_catalog(content: str) -> List[Dict]:
    """Parse Spec Catalog table from _dependency-graph.md.

    Expected columns: Spec ID | Name | Domain | Phase | Depends on | Blocks | Status
    """
    rows = []
    in_table = False
    for line in content.splitlines():
        if line.startswith("| Spec ID ") or "| Spec " in line and "Domain" in line:
            in_table = True
            continue
        if in_table and line.startswith("|---"):
            continue
        if in_table and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and re.match(r"Spec-\d+", cells[0]):
                depends = cells[4] if len(cells) > 4 else ""
                rows.append({
                    "spec_id": cells[0],
                    "name": cells[1] if len(cells) > 1 else "",
                    "domain": cells[2] if len(cells) > 2 else "",
                    "phase": cells[3] if len(cells) > 3 else "",
                    "depends_on": [d.strip() for d in depends.split(",") if d.strip() and d.strip() != "—"],
                })
        elif in_table and not line.startswith("|"):
            in_table = False
    return rows


def phase_number(phase_str: str) -> int:
    m = re.search(r"Phase[-\s]?(\d+)", phase_str, re.IGNORECASE)
    return int(m.group(1)) if m else 999


# --------------------------------------------------------------------------- #
# G1: Spec catalog format
# --------------------------------------------------------------------------- #


def check_spec_catalog_valid(project_dir: Path, size: str) -> GraphResult:
    dep = project_dir / "roadmap" / "_dependency-graph.md"
    if not dep.is_file():
        return GraphResult("roadmap.spec-catalog-valid", "Spec Catalog table present and parseable",
                          STATUS_SKIP, Severity.MAJOR,
                          "Spec Catalog with required columns", "_dependency-graph.md missing",
                          "Run project-docs-roadmap Step 6", str(dep))
    rows = parse_spec_catalog(read_text(dep))
    if not rows:
        return GraphResult("roadmap.spec-catalog-valid", "Spec Catalog table present and parseable",
                          STATUS_FAIL, Severity.MAJOR,
                          "≥1 spec row", "0 specs parsed",
                          "Populate Spec Catalog table in _dependency-graph.md", str(dep))
    return GraphResult("roadmap.spec-catalog-valid", "Spec Catalog table present and parseable",
                      STATUS_PASS, Severity.MAJOR,
                      "Parseable", f"{len(rows)} specs")


# --------------------------------------------------------------------------- #
# G2: Depends-on resolves
# --------------------------------------------------------------------------- #


def check_depends_on_resolve(project_dir: Path, size: str) -> GraphResult:
    dep = project_dir / "roadmap" / "_dependency-graph.md"
    if not dep.is_file():
        return GraphResult("roadmap.depends-on-resolve", "Every Depends-on edge resolves to a known Spec",
                          STATUS_SKIP, Severity.CRITICAL,
                          "All edges valid", "Spec Catalog missing", "", str(dep))
    rows = parse_spec_catalog(read_text(dep))
    if not rows:
        return GraphResult("roadmap.depends-on-resolve", "Every Depends-on edge resolves", STATUS_SKIP, Severity.CRITICAL,
                          "All edges valid", "No specs", "", str(dep))
    known = {r["spec_id"] for r in rows}
    missing_edges = []
    for r in rows:
        for d in r["depends_on"]:
            if d not in known:
                missing_edges.append(f"{r['spec_id']} → {d}")
    if missing_edges:
        return GraphResult("roadmap.depends-on-resolve", "Every Depends-on edge resolves to known Spec",
                          STATUS_FAIL, Severity.CRITICAL,
                          "All edges valid",
                          f"{len(missing_edges)} unresolved: {missing_edges[:3]}",
                          "Fix Depends-on cells or add missing specs", str(dep))
    return GraphResult("roadmap.depends-on-resolve", "Every Depends-on edge resolves", STATUS_PASS, Severity.CRITICAL,
                      "All edges valid", f"{sum(len(r['depends_on']) for r in rows)} edges")


# --------------------------------------------------------------------------- #
# G3: No cycle (DAG)
# --------------------------------------------------------------------------- #


def check_no_cycle(project_dir: Path, size: str) -> GraphResult:
    dep = project_dir / "roadmap" / "_dependency-graph.md"
    if not dep.is_file():
        return GraphResult("roadmap.no-cycle", "Dependency graph is acyclic (DAG)",
                          STATUS_SKIP, Severity.CRITICAL,
                          "DAG, no cycles", "Spec Catalog missing", "", str(dep))
    rows = parse_spec_catalog(read_text(dep))
    if not rows:
        return GraphResult("roadmap.no-cycle", "Dependency graph is acyclic", STATUS_WARN, Severity.CRITICAL,
                          "DAG", "0 specs", "Populate Spec Catalog", str(dep))
    # Kahn's algorithm
    graph = defaultdict(set)
    all_specs = set()
    for r in rows:
        all_specs.add(r["spec_id"])
        for d in r["depends_on"]:
            graph[r["spec_id"]].add(d)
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
        remaining = set(all_specs) - {n for n in (queue + list(graph.keys()))}  # heuristic
        return GraphResult("roadmap.no-cycle", "Dependency graph is acyclic (DAG)",
                          STATUS_FAIL, Severity.CRITICAL,
                          "DAG", f"Cycle: {len(all_specs) - visited} specs unreachable",
                          "Reorder phases or split specs to break cycle", str(dep))
    return GraphResult("roadmap.no-cycle", "Dependency graph is acyclic (DAG)",
                      STATUS_PASS, Severity.CRITICAL,
                      "DAG verified", f"{len(all_specs)} specs")


# --------------------------------------------------------------------------- #
# G4: Max 3 specs per phase
# --------------------------------------------------------------------------- #


def check_max_specs_per_phase(project_dir: Path, size: str) -> GraphResult:
    dep = project_dir / "roadmap" / "_dependency-graph.md"
    if not dep.is_file():
        return GraphResult("roadmap.max-specs-per-phase", "Max 3 specs per phase",
                          STATUS_SKIP, Severity.CRITICAL, "≤3", "Spec Catalog missing", "", str(dep))
    rows = parse_spec_catalog(read_text(dep))
    if not rows:
        return GraphResult("roadmap.max-specs-per-phase", "Max 3 specs per phase", STATUS_SKIP, Severity.CRITICAL,
                          "≤3", "0 specs", "", str(dep))
    phases = defaultdict(list)
    for r in rows:
        phases[r["phase"]].append(r["spec_id"])
    violations = {p: sps for p, sps in phases.items() if len(sps) > 3}
    if violations:
        return GraphResult("roadmap.max-specs-per-phase", "Max 3 specs per phase",
                          STATUS_FAIL, Severity.CRITICAL,
                          "≤3", f"Violations: {dict(violations)}",
                          "Split specs into new phases or merge small ones", str(dep))
    return GraphResult("roadmap.max-specs-per-phase", "Max 3 specs per phase",
                      STATUS_PASS, Severity.CRITICAL,
                      "≤3", f"Max in any phase: {max(len(sps) for sps in phases.values())}")


# --------------------------------------------------------------------------- #
# G5: Phase ordering
# --------------------------------------------------------------------------- #


def check_phase_ordering(project_dir: Path, size: str) -> GraphResult:
    dep = project_dir / "roadmap" / "_dependency-graph.md"
    if not dep.is_file():
        return GraphResult("roadmap.phase-ordering", "Spec dependencies respect phase ordering",
                          STATUS_SKIP, Severity.CRITICAL,
                          "Earlier → later phases only", "Spec Catalog missing", "", str(dep))
    rows = parse_spec_catalog(read_text(dep))
    if not rows:
        return GraphResult("roadmap.phase-ordering", "Phase ordering valid", STATUS_SKIP, Severity.CRITICAL,
                          "Earlier → later", "0 specs", "", str(dep))
    spec_phase = {r["spec_id"]: phase_number(r["phase"]) for r in rows if r["phase"]}
    violations = []
    for r in rows:
        src_phase = spec_phase.get(r["spec_id"], 999)
        for d in r["depends_on"]:
            dst_phase = spec_phase.get(d, 999)
            if dst_phase > src_phase:
                violations.append(f"{r['spec_id']} (Phase-{src_phase}) → {d} (Phase-{dst_phase})")
    if violations:
        return GraphResult("roadmap.phase-ordering", "Spec dependencies respect phase ordering",
                          STATUS_FAIL, Severity.CRITICAL,
                          "Earlier → later phases only", f"Violations: {violations[:3]}",
                          "Reorder or split specs", str(dep))
    return GraphResult("roadmap.phase-ordering", "Spec dependencies respect phase ordering",
                      STATUS_PASS, Severity.CRITICAL,
                      "All dependencies point from later to earlier", "OK")


# --------------------------------------------------------------------------- #
# G6: Every FR covered by ≥1 Spec
# --------------------------------------------------------------------------- #


def check_fr_coverage(project_dir: Path, size: str) -> GraphResult:
    fr_dir = project_dir / "functional-requirements"
    rd_dir = project_dir / "roadmap"
    if not fr_dir.is_dir() or not rd_dir.is_dir():
        return GraphResult("roadmap.fr-coverage", "Every FR covered by ≥1 Spec",
                          STATUS_SKIP, Severity.CRITICAL,
                          "All FRs covered", "Folders missing", "", str(rd_dir))
    fr_ids = set()
    for f in fr_dir.glob("0*-*.md"):
        for m in re.finditer(r"###\s+FR-(\d+):", read_text(f)):
            fr_ids.add(m.group(1))
    covered = set()
    for f in rd_dir.glob("**/*.md"):
        c = read_text(f)
        for m in re.finditer(r"\bFR-(\d+)\b", c):
            covered.add(m.group(1))
    missing = fr_ids - covered
    if missing:
        return GraphResult("roadmap.fr-coverage", "Every FR covered by ≥1 Spec",
                          STATUS_FAIL, Severity.CRITICAL,
                          f"All {len(fr_ids)} FRs covered",
                          f"Missing: FR-{sorted(missing)[:5]}",
                          "Add FR coverage to per-domain roadmap files (§B Spec Registry or §C File Breakdown)",
                          str(rd_dir))
    return GraphResult("roadmap.fr-coverage", "Every FR covered by ≥1 Spec",
                      STATUS_PASS, Severity.CRITICAL,
                      f"All {len(fr_ids)} FRs covered", "OK")


# --------------------------------------------------------------------------- #
# G7: Every WF-XXX owned by exactly 1 Spec
# --------------------------------------------------------------------------- #


def check_wf_ownership(project_dir: Path, size: str) -> GraphResult:
    wf_dir = project_dir / "wireframes"
    rd_dir = project_dir / "roadmap"
    if not wf_dir.is_dir() or not rd_dir.is_dir():
        return GraphResult("roadmap.wf-ownership", "Every WF-XXX owned by exactly 1 Spec",
                          STATUS_SKIP, Severity.CRITICAL,
                          "Each WF → 1 Spec", "Folders missing", "", str(rd_dir))
    wf_ids = set()
    for f in wf_dir.glob("0*-*.md"):
        for m in re.finditer(r"\bWF-(\d{3})\b", read_text(f)):
            wf_ids.add(m.group(1))
    # Count occurrences per WF in roadmap
    wf_to_specs = defaultdict(set)
    for f in rd_dir.glob("**/*.md"):
        c = read_text(f)
        # Detect spec-id context (owning spec)
        # Heuristic: find spec-id preceding "Screens:" or in headings + WF XXX mentions
        for m in re.finditer(r"Spec-\d+.*?(?=###|\Z)", c, re.DOTALL):
            block = m.group(0)
            for wfm in re.finditer(r"\bWF-(\d{3})\b", block):
                wf_to_specs[wfm.group(1)].add(m.group(0).split("\n")[0][:20])
    duplicates = {wf: specs for wf, specs in wf_to_specs.items() if len(specs) > 1}
    if duplicates:
        return GraphResult("roadmap.wf-ownership", "Every WF-XXX owned by exactly 1 Spec",
                          STATUS_FAIL, Severity.CRITICAL,
                          "1 spec per WF",
                          f"WF-XXX with >1 spec: {dict(list(duplicates.items())[:3])}",
                          "Reassign WF to exactly 1 spec in per-domain roadmap files", str(rd_dir))
    missing = wf_ids - set(wf_to_specs.keys())
    if missing:
        return GraphResult("roadmap.wf-ownership", "Every WF-XXX owned by exactly 1 Spec",
                          STATUS_FAIL, Severity.CRITICAL,
                          f"All {len(wf_ids)} WFs in roadmap",
                          f"Missing: WF-{sorted(missing)[:5]}",
                          "Add WF coverage in roadmap files", str(rd_dir))
    return GraphResult("roadmap.wf-ownership", "Every WF-XXX owned by exactly 1 Spec",
                      STATUS_PASS, Severity.CRITICAL,
                      f"All {len(wf_ids)} WFs assigned uniquely", "OK")


# --------------------------------------------------------------------------- #
# G8: No code in roadmap
# --------------------------------------------------------------------------- #


def check_no_code(project_dir: Path, size: str) -> GraphResult:
    rd_dir = project_dir / "roadmap"
    if not rd_dir.is_dir():
        return GraphResult("roadmap.no-code", "Roadmap files contain no code blocks",
                          STATUS_SKIP, Severity.MAJOR, "No code", "Folder missing", "", str(rd_dir))
    violations = []
    for rd_file in rd_dir.glob("**/*.md"):
        if rd_file.name.startswith("_"):
            continue  # skip reference files (dependency-graph, phase-summary)
        c = read_text(rd_file)
        if re.search(r"```(swift|kotlin|java|python|javascript|typescript|go|cpp|cs)\b", c, re.IGNORECASE):
            violations.append(rd_file.name)
    if violations:
        return GraphResult("roadmap.no-code", "Roadmap files contain no code",
                          STATUS_FAIL, Severity.MAJOR,
                          "No code blocks", f"Code in: {violations}",
                          "Move code to feature spec files (specifications/) — roadmap = dir+file structure only",
                          str(rd_dir))
    return GraphResult("roadmap.no-code", "Roadmap files contain no code", STATUS_PASS, Severity.MAJOR,
                      "No code", "OK")


# --------------------------------------------------------------------------- #
# G9: Sub-spec depth ≤ 2
# --------------------------------------------------------------------------- #


def check_sub_spec_depth(project_dir: Path, size: str) -> GraphResult:
    rd_dir = project_dir / "roadmap"
    if not rd_dir.is_dir():
        return GraphResult("roadmap.sub-spec-depth", "Sub-spec folder depth ≤ 2 levels",
                          STATUS_SKIP, Severity.MAJOR, "≤2", "Folder missing", "", str(rd_dir))
    violations = []
    for f in rd_dir.glob("**/*.md"):
        rel = f.relative_to(rd_dir)
        depth = len(rel.parts) - 1
        if depth > 2:
            violations.append(str(rel))
    if violations:
        return GraphResult("roadmap.sub-spec-depth", "Sub-spec folder depth ≤ 2 levels",
                          STATUS_FAIL, Severity.MAJOR,
                          "≤2 levels", f"Violations: {violations[:3]}",
                          "Refactor domain boundaries or merge sub-spec back to parent", str(rd_dir))
    return GraphResult("roadmap.sub-spec-depth", "Sub-spec folder depth ≤ 2 levels",
                      STATUS_PASS, Severity.MAJOR,
                      "≤2 levels", "OK")


# --------------------------------------------------------------------------- #
# G10: Phase count scaling
# --------------------------------------------------------------------------- #


def check_phase_count_scaling(project_dir: Path, size: str) -> GraphResult:
    dep = project_dir / "roadmap" / "_dependency-graph.md"
    if not dep.is_file():
        return GraphResult("roadmap.phase-count-scaling", "Phase count matches project size",
                          STATUS_SKIP, Severity.MAJOR,
                          "Phase count per size", "Spec Catalog missing", "", str(dep))
    rows = parse_spec_catalog(read_text(dep))
    if not rows:
        return GraphResult("roadmap.phase-count-scaling", "Phase count matches project size",
                          STATUS_SKIP, Severity.MAJOR,
                          "Phase count per size", "0 specs", "", str(dep))
    phases = set(phase_number(r["phase"]) for r in rows if r["phase"])
    phase_count = len(phases)
    lo, hi = SIZE_PHASES.get(size, (2, 4))
    if not (lo <= phase_count <= hi):
        return GraphResult("roadmap.phase-count-scaling", "Phase count matches project size",
                          STATUS_FAIL, Severity.MAJOR,
                          f"{lo}-{hi} for {size}",
                          f"{phase_count} phases found",
                          f"Adjust phase count to {lo}-{hi} for {size} project", str(dep))
    return GraphResult("roadmap.phase-count-scaling", "Phase count matches project size",
                      STATUS_PASS, Severity.MAJOR,
                      f"{lo}-{hi} for {size}", f"{phase_count} phases")


# --------------------------------------------------------------------------- #
# Orchestrator
# --------------------------------------------------------------------------- #


def run_all_checks(project_dir: Path, size: str) -> List[GraphResult]:
    return [
        check_spec_catalog_valid(project_dir, size),
        check_depends_on_resolve(project_dir, size),
        check_no_cycle(project_dir, size),
        check_max_specs_per_phase(project_dir, size),
        check_phase_ordering(project_dir, size),
        check_fr_coverage(project_dir, size),
        check_wf_ownership(project_dir, size),
        check_no_code(project_dir, size),
        check_sub_spec_depth(project_dir, size),
        check_phase_count_scaling(project_dir, size),
    ]


def report_markdown(rep: GraphReport) -> str:
    lines = [f"# Dependency Graph Validator Report", ""]
    lines.append(f"**Project**: `{rep.project}`  ")
    lines.append(f"**Size**: `{rep.size}`  ")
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
    "roadmap.spec-catalog-valid": check_spec_catalog_valid,
    "roadmap.depends-on-resolve": check_depends_on_resolve,
    "roadmap.no-cycle": check_no_cycle,
    "roadmap.max-specs-per-phase": check_max_specs_per_phase,
    "roadmap.phase-ordering": check_phase_ordering,
    "roadmap.fr-coverage": check_fr_coverage,
    "roadmap.wf-ownership": check_wf_ownership,
    "roadmap.no-code": check_no_code,
    "roadmap.sub-spec-depth": check_sub_spec_depth,
    "roadmap.phase-count-scaling": check_phase_count_scaling,
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Dependency Graph Validator")
    sub = parser.add_subparsers(dest="command", required=True)

    p_all = sub.add_parser("all", help="Run all 10 graph checks")
    p_all.add_argument("project_dir", type=Path)
    p_all.add_argument("--size", choices=["small", "medium", "large"], default="medium")
    p_all.add_argument("--format", choices=["json", "markdown"], default="markdown")

    p_check = sub.add_parser("check", help="Run a single graph check")
    p_check.add_argument("check_id")
    p_check.add_argument("project_dir", type=Path)
    p_check.add_argument("--size", choices=["small", "medium", "large"], default="medium")
    p_check.add_argument("--format", choices=["json", "markdown"], default="markdown")

    args = parser.parse_args()
    project_dir: Path = args.project_dir.resolve()
    if not project_dir.is_dir():
        print(f"ERROR: {project_dir} not a directory", file=sys.stderr)
        return 3
    size = getattr(args, "size", None) or "medium"

    rep = GraphReport(project=project_dir.name, size=size,
                      timestamp=__import__("datetime").datetime.utcnow().isoformat() + "Z")

    if args.command == "all":
        rep.results = run_all_checks(project_dir, size)
    elif args.command == "check":
        if args.check_id not in CHECK_REGISTRY:
            print(f"ERROR: unknown check '{args.check_id}'", file=sys.stderr)
            return 3
        rep.results = [CHECK_REGISTRY[args.check_id](project_dir, size)]

    if args.format == "json":
        out = {"project": rep.project, "size": rep.size, "timestamp": rep.timestamp,
               "summary": rep.summary(),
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