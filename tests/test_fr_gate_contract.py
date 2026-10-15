"""Stage-6 FR gate contract.

`validate_fr.py` must exist, ship with installs, be invoked by the FR skill,
and catch the four failure modes found in the wild (empty traceability cells,
missing §2/§6, false verbatim claims, unresolvable catalog cites, doubled
boilerplate verbs).
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
GATE = CONTENT / "scripts" / "validate_fr.py"

sys.path.insert(0, str(ROOT / "src"))
from ios_spec_driven_installer.installer import Installer  # noqa: E402


def read(relative_path: str) -> str:
    return (CONTENT / relative_path).read_text(encoding="utf-8")


def run_gate(spec_dir: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(GATE), str(spec_dir)],
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def minimal_spec(tmp: Path, *, broken: str = "") -> Path:
    """Build a tiny spec dir. `broken` selects one failure to inject."""
    (tmp / "functional-requirements").mkdir(parents=True)
    (tmp / "use-cases").mkdir(parents=True)
    (tmp / "PRD.md").write_text(
        "## 5. Product Truth\n| G1 | UC-001 | GF-001 | FR |\n", encoding="utf-8"
    )
    desc = "System shall render home in under 1s."
    if broken == "doubled-verb":
        desc = "System shall system shall render home."
    (tmp / "functional-requirements" / "01-test.md").write_text(
        "### FR-001: Open home\n**Source UC**: UC-001\n"
        f"**Description**: {desc}\n"
        "**Error Handling**:\n- **ERR-001.1**: Fail → retry [Retry §3.5]\n"
        "**NFRs Satisfied**: [NFR §1.1]\n",
        encoding="utf-8",
    )
    trace = (
        "## §1 UC → FR Coverage\n"
        "| UC ID | UC Name | Domain (UC) | FRs Produced | Domain (FR) | Coverage |\n"
        "| UC-001 | Open | PRD.md §5 | FR-001 | functional-requirements/01-test.md | ✓ |\n"
        "## §2 FR → UC Trace\n"
        "| FR-001 | Open | UC-001 | 01-test.md | High | Planned |\n"
        "## §6 AC Carry-Forward Verification\n"
        "| UC-001 | AC-001.1 | WHEN opens THEN shows | FR-001 | WHEN opens THEN shows | ✓ |\n"
    )
    if broken == "missing-section-6":
        trace = trace.split("## §6")[0]
    if broken == "empty-cell":
        trace = trace.replace(
            "FR-001 | functional-requirements/01-test.md",
            "MISSING | —",
        )
    (tmp / "functional-requirements" / "_fr-uc-traceability.md").write_text(
        trace, encoding="utf-8"
    )
    (tmp / "functional-requirements" / "_nfr-catalog.md").write_text(
        "# NFR\n", encoding="utf-8"
    )
    if broken != "missing-catalog":
        (tmp / "use-cases" / "_actions-catalog.md").write_text(
            (CONTENT / "skills" / "project-docs-contract" / "references"
             / "_actions-catalog.md").read_text(
                encoding="utf-8"
            ),
            encoding="utf-8",
        )
    (tmp / ".project-docs-state.json").write_text(
        '{"validator_runs": [{"stage": 6, "script": "validate_fr.py", '
        '"result": "pass", "engine": "test", "run-id": "validate_fr.py-t1"}]}',
        encoding="utf-8",
    )
    return tmp


class FrGateContractTests(unittest.TestCase):
    def test_gate_script_exists_and_executable(self):
        self.assertTrue(GATE.is_file())
        self.assertTrue(bool(GATE.stat().st_mode & 0o111))

    def test_fr_skill_invokes_gate_before_checklist(self):
        skill = read("skills/project-docs-fr/SKILL.md")
        self.assertIn("validate_fr.py", skill)
        self.assertIn("P7 MUST NOT run until P6", skill)

    def test_gate_ships_with_install(self):
        with tempfile.TemporaryDirectory(prefix="installer-") as tmp:
            target = Path(tmp)
            Installer(target, ide="agents", backup=False).install()
            self.assertTrue((target / ".agents/scripts/validate_fr.py").is_file())

    def test_clean_spec_passes(self):
        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            code, _ = run_gate(minimal_spec(Path(tmp)))
            self.assertEqual(0, code)

    def test_doubled_verb_fails(self):
        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            code, out = run_gate(minimal_spec(Path(tmp), broken="doubled-verb"))
            self.assertEqual(1, code)
            self.assertIn("doubled-verb", out)

    def test_missing_section_6_fails(self):
        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            code, out = run_gate(
                minimal_spec(Path(tmp), broken="missing-section-6")
            )
            self.assertEqual(1, code)
            self.assertIn("empty-section-6", out)

    def test_empty_trace_cell_fails(self):
        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            code, out = run_gate(minimal_spec(Path(tmp), broken="empty-cell"))
            self.assertEqual(1, code)
            self.assertIn("empty-trace-cell", out)

    def test_missing_catalog_fails(self):
        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            code, out = run_gate(
                minimal_spec(Path(tmp), broken="missing-catalog")
            )
            self.assertEqual(1, code)
            self.assertIn("unresolvable-reaction-cite", out)

    def test_missing_state_file_fails_closed(self):
        """No state file means no record: the gate fails closed instead of
        silently skipping gate-not-recorded."""
        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / ".project-docs-state.json").unlink()
            code, out = run_gate(spec)
            self.assertEqual(1, code)
            self.assertIn("no-state", out)


    def test_stage5_only_record_fails_and_stage6_passes(self):
        """The gate record moved with FR to Stage 6: a stale stage-5-only
        pass must fail gate-not-recorded; a stage-6 pass is clean."""
        import json

        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / ".project-docs-state.json").write_text(
                json.dumps({"validator_runs": [
                    {"stage": 5, "script": "validate_fr.py", "result": "pass"},
                ]}),
                encoding="utf-8",
            )
            code, out = run_gate(spec)
            self.assertEqual(1, code)
            self.assertIn("gate-not-recorded", out)
            self.assertIn("stage-6", out)
        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / ".project-docs-state.json").write_text(
                json.dumps({"validator_runs": [
                    {"stage": 6, "script": "validate_fr.py", "result": "pass",
                     "engine": "test", "run-id": "validate_fr.py-t2"},
                ]}),
                encoding="utf-8",
            )
            code, out = run_gate(spec)
            self.assertEqual(0, code)

    def test_unresolvable_wf_cite_fails_and_resolvable_passes(self):
        """FR may cite WF as design evidence, but the cited WF must exist
        under wireframes/ — a dangling cite fails deterministically."""
        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            domain = spec / "functional-requirements" / "01-test.md"
            domain.write_text(
                domain.read_text(encoding="utf-8") + "\nSee WF-999.\n",
                encoding="utf-8",
            )
            code, out = run_gate(spec)
            self.assertEqual(1, code)
            self.assertIn("unresolvable-wf-cite WF-999", out)
        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            domain = spec / "functional-requirements" / "01-test.md"
            domain.write_text(
                domain.read_text(encoding="utf-8") + "\nSee WF-001.\n",
                encoding="utf-8",
            )
            wf_dir = spec / "wireframes"
            wf_dir.mkdir()
            (wf_dir / "01-demo.md").write_text(
                "# 01 — Demo\n\n### WF-001: Login screen\n", encoding="utf-8"
            )
            code, out = run_gate(spec)
            self.assertEqual(0, code, msg=out)

    def test_fr_without_wf_evidence_is_note_not_failure(self):
        """WF evidence is optional (behavior source is PRD/FS): a clean FR
        set citing no WF prints the informational notice and still exits 0."""
        with tempfile.TemporaryDirectory(prefix="fr-gate-") as tmp:
            code, out = run_gate(minimal_spec(Path(tmp)))
            self.assertEqual(0, code)
            self.assertIn("fr-without-wf-evidence", out)

    def test_negative_tests_in_template(self):
        trace = read(
            "skills/project-docs-fr/references/_fr-uc-traceability.md"
        )
        self.assertIn("Negative test", trace)
        self.assertIn("MUST NOT be rewritten", trace)


if __name__ == "__main__":
    unittest.main()
