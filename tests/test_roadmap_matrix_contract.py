"""Roadmap ID-linkage matrix gate — behaviour contract for validate_roadmap.py.

Mirrors tests/test_handoff_contract.py style: subprocess + tmp dir + unittest.
The gate reads <spec-dir>/roadmap/_id-matrix.md (§1 node inventory, §2 edge
table) plus per-domain roadmap files (§F), prints a LINKAGE REPORT, and exits
0 on pass / 1 on failure with `FAIL <file>:<line> <rule>` lines.
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
GATE = CONTENT / "scripts" / "validate_roadmap.py"


def run_gate(spec: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(GATE), str(spec), *extra],
        capture_output=True,
        text=True,
        timeout=30,
    )


BASE_NODES = [
    ("Spec-001", "Spec", "Login", "roadmap/01-demo.md", "Planned"),
    ("Spec-002", "Spec", "Signup", "roadmap/01-demo.md", "Planned"),
    ("UC-001", "UC", "Log in", "PRD.md §5", "approved"),
    ("EI-001", "EI", "Calm confidence", "Design_Direction.md §2", "approved"),
    ("FR-001", "FR", "Email login", "functional-requirements/01-demo.md §B", "approved"),
    ("WF-001", "WF", "Login screen", "wireframes/01-demo.md §B", "approved"),
    ("Flow-001", "Flow", "Login flow", "ux-flows/01-demo.md §B", "approved"),
    ("Phase-1", "Phase", "Foundations", "roadmap/_phase-summary.md", "Planned"),
]

BASE_EDGES = [
    ("UC-001", "derives", "FR-001", "functional-requirements/01-demo.md §B"),
    ("WF-001", "traces", "UC-001", "wireframes/01-demo.md §B"),
    ("WF-001", "realizes", "EI-001", "wireframes/01-demo.md §B"),
    ("Spec-001", "covers", "FR-001", "roadmap/01-demo.md §C"),
    ("Spec-001", "covers", "UC-001", "roadmap/01-demo.md §C"),
    ("Spec-001", "covers", "WF-001", "roadmap/01-demo.md §D"),
    ("Flow-001", "visits", "WF-001", "ux-flows/01-demo.md §B"),
    ("Spec-002", "depends-on", "Spec-001", "roadmap/01-demo.md §F"),
    ("Spec-001", "lands-in", "Phase-1", "roadmap/01-demo.md §E"),
    ("Spec-002", "lands-in", "Phase-1", "roadmap/01-demo.md §E"),
]

DOMAIN_WITH_DEP = """\
# 01 — Demo

## B. Feature Spec Registry

### B.1 Spec-002: Signup

**Phase**: Phase-1
**Depends on**: Spec-001
**Status**: Planned

## F. Cross-Domain Dependencies

**This domain depends on** (other domains whose specs must complete first):

| Depends on | Spec | Reason |
|-----------|------|--------|
| `00-shared` | Spec-001 | signup needs the login session |
"""


def matrix_doc(nodes, edges) -> str:
    lines = [
        "# ID Linkage Matrix",
        "",
        "## §1 Node inventory",
        "",
        "| ID | Type | Name | Home | Status |",
        "|----|------|------|------|--------|",
    ]
    for nid, ntype, name, home, status in nodes:
        lines.append(f"| {nid} | {ntype} | {name} | {home} | {status} |")
    lines += [
        "",
        "## §2 Edge table",
        "",
        "| From | Rel | To | Evidence |",
        "|------|-----|----|----------|",
    ]
    for frm, rel, to, ev in edges:
        lines.append(f"| {frm} | {rel} | {to} | {ev} |")
    lines += [
        "",
        "## §3 Coverage snapshot",
        "",
        "(filled by validate_roadmap.py)",
        "",
        "## Vocabulary",
        "",
        "Closed vocabulary: groups, derives, inspires, serves, realizes, traces, "
        "covers, visits, depends-on, lands-in, constrained-by. blocks is derived, "
        "never stored.",
        "",
    ]
    return "\n".join(lines)


class RoadmapMatrixTests(unittest.TestCase):
    """The gate must pass a clean matrix and fire on each defect class."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="roadmap-matrix-test-"))
        (self.tmp / "roadmap").mkdir()
        (self.tmp / ".project-docs-state.json").write_text(
            '{"validator_runs": [{"stage": 8, '
            '"script": "validate_roadmap.py", "result": "pass", '
            '"engine": "test", "run-id": "validate_roadmap.py-t1"}]}',
            encoding="utf-8")

    def write_matrix(self, nodes=BASE_NODES, edges=BASE_EDGES):
        (self.tmp / "roadmap" / "_id-matrix.md").write_text(
            matrix_doc(nodes, edges), encoding="utf-8")

    def output(self, proc: subprocess.CompletedProcess) -> str:
        return proc.stdout + proc.stderr

    def test_phantom_edge_fails(self):
        self.write_matrix(edges=BASE_EDGES + [
            ("Spec-001", "covers", "FR-999", "roadmap/01-demo.md §C"),
        ])
        proc = run_gate(self.tmp)
        self.assertEqual(proc.returncode, 1)
        out = self.output(proc)
        self.assertIn("FAIL", out)
        self.assertIn("FR-999", out)

    def test_depends_on_cycle_fails(self):
        self.write_matrix(edges=BASE_EDGES + [
            ("Spec-001", "depends-on", "Spec-002", "roadmap/01-demo.md §F"),
        ])
        proc = run_gate(self.tmp)
        self.assertEqual(proc.returncode, 1)
        out = self.output(proc)
        self.assertIn("FAIL", out)
        self.assertIn("Spec-001", out)
        self.assertIn("Spec-002", out)

    def test_wf_orphan_fails(self):
        edges = [e for e in BASE_EDGES
                 if not (e[0] == "Spec-001" and e[1] == "covers" and e[2] == "WF-001")]
        self.write_matrix(edges=edges)
        proc = run_gate(self.tmp)
        self.assertEqual(proc.returncode, 1)
        out = self.output(proc)
        self.assertIn("FAIL", out)
        self.assertIn("WF-001", out)

    def test_banned_wf_to_fr_edge_fails(self):
        self.write_matrix(edges=BASE_EDGES + [
            ("WF-001", "covers", "FR-001", "roadmap/01-demo.md §D"),
        ])
        proc = run_gate(self.tmp)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("FAIL", self.output(proc))

    def test_banned_fr_to_wf_derives_fails(self):
        self.write_matrix(edges=BASE_EDGES + [
            ("FR-001", "derives", "WF-001", "functional-requirements/01-demo.md §B"),
        ])
        proc = run_gate(self.tmp)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("fr-to-wf-derives", self.output(proc))

    def test_fr_traces_wf_evidence_passes(self):
        """FR may cite WF as design evidence (traces/covers) — only the
        derives direction is banned, so this matrix stays clean."""
        self.write_matrix(edges=BASE_EDGES + [
            ("FR-001", "traces", "WF-001", "functional-requirements/01-demo.md §B"),
        ])
        proc = run_gate(self.tmp)
        out = self.output(proc)
        self.assertEqual(proc.returncode, 0, msg=out)
        self.assertNotIn("fr-to-wf-derives", out)

    def test_fr_covers_wf_evidence_passes(self):
        """The `covers` direction is equally legal design evidence — only
        `derives` from WF is banned, so this matrix stays clean."""
        self.write_matrix(edges=BASE_EDGES + [
            ("FR-001", "covers", "WF-001", "functional-requirements/01-demo.md §B"),
        ])
        proc = run_gate(self.tmp)
        out = self.output(proc)
        self.assertEqual(proc.returncode, 0, msg=out)
        self.assertNotIn("fr-to-wf-derives", out)

    def test_wireframe_before_function_matrix_passes(self):
        """WF no longer needs FR to exist: a matrix with zero FR nodes still
        passes every WF/UC/Flow/Spec gap check."""
        nodes = [n for n in BASE_NODES if n[0] != "FR-001"]
        edges = [e for e in BASE_EDGES
                 if "FR-001" not in (e[0], e[2])]
        self.write_matrix(nodes=nodes, edges=edges)
        proc = run_gate(self.tmp)
        out = self.output(proc)
        self.assertEqual(proc.returncode, 0, msg=out)
        self.assertIn("LINKAGE REPORT", out)

    def test_section_f_matrix_mismatch_fails(self):
        edges = [e for e in BASE_EDGES if e[1] != "depends-on"]
        self.write_matrix(edges=edges)
        (self.tmp / "roadmap" / "00-shared.md").write_text(
            "# 00 — Shared\n\n### B.1 Spec-001: Login\n", encoding="utf-8")
        (self.tmp / "roadmap" / "01-demo.md").write_text(
            DOMAIN_WITH_DEP, encoding="utf-8")
        proc = run_gate(self.tmp)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("FAIL", self.output(proc))

    def test_minimal_valid_matrix_passes(self):
        self.write_matrix()
        proc = run_gate(self.tmp)
        out = self.output(proc)
        self.assertEqual(proc.returncode, 0, msg=out)
        self.assertIn("LINKAGE REPORT", out)
        self.assertIn("100", out)

    def test_flow_ids_accepted(self):
        self.write_matrix()
        proc = run_gate(self.tmp)
        out = self.output(proc)
        self.assertEqual(proc.returncode, 0, msg=out)
        bad = [line for line in out.splitlines()
               if "FAIL" in line and "Flow-001" in line]
        self.assertEqual(bad, [])


    def test_missing_state_file_fails_closed(self):
        """No `.project-docs-state.json` → `no-state`, exit 1 (fail-closed)."""
        self.write_matrix()
        (self.tmp / ".project-docs-state.json").unlink()
        proc = run_gate(self.tmp)
        out = self.output(proc)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("no-state", out)

    def test_stage8_pass_record_passes(self):
        """A stage-8 `validate_roadmap.py` pass on record → exit 0."""
        self.write_matrix()
        proc = run_gate(self.tmp)
        out = self.output(proc)
        self.assertEqual(proc.returncode, 0, msg=out)
        self.assertIn("linkage score:", out)

    def test_wrong_stage_record_fails(self):
        """A record for another stage is not this gate's homework."""
        self.write_matrix()
        (self.tmp / ".project-docs-state.json").write_text(
            '{"validator_runs": [{"stage": 5, '
            '"script": "validate_wireframe.py", "result": "pass"}]}',
            encoding="utf-8")
        proc = run_gate(self.tmp)
        out = self.output(proc)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("gate-not-recorded", out)
        self.assertIn("validate_roadmap.py stage-8 pass", out)

if __name__ == "__main__":
    unittest.main()
