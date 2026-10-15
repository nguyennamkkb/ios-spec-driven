"""Bootstrap + record-provenance contract for the five machine gates.

Pins `project-docs-workflow` §State writes: the first gate run on a set with
no recorded pass reports `gate-not-recorded` (expected hinge, not content);
a well-formed pass entry (stage + script + result pass, non-empty
engine + run-id) silences the record failure; anything stage-matching but
not well-formed fails `record-incomplete` — hand-written records without
provenance never count as a pass.
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content" / "scripts"

GATES = [
    (3, "validate_design_direction.py"),
    (4, "validate_handoff.py"),
    (5, "validate_wireframe.py"),
    (6, "validate_fr.py"),
    (8, "validate_roadmap.py"),
]


def run_gate(script, spec):
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / script), str(spec)],
        capture_output=True, text=True, timeout=120,
    )
    return proc.returncode, proc.stdout + proc.stderr


def write_runs(spec, runs):
    (spec / ".project-docs-state.json").write_text(
        json.dumps({"validator_runs": runs}), encoding="utf-8")


def good_record(stage, script, run_id):
    return {"stage": stage, "script": script, "result": "pass",
            "engine": "test", "run-id": run_id}


def prime(spec: Path, script: str) -> None:
    """Plant the minimal artifact each gate needs to reach its record check.
    Early `refusing to report a pass` returns (missing DD / screens /
    inventory / domain files) fire before the record check by design —
    priming only gets the gate far enough to exercise the record hinge;
    content failures that follow are irrelevant here."""
    if script == "validate_design_direction.py":
        (spec / "Design_Direction.md").write_text(
            "## §1. Concept Directions\n\n"
            "### Concept-A: Calm\n### Concept-B: Dense\n### Concept-C: Playful\n\n"
            "## §2. Identity Statement\n\nprimed\n\n"
            "## §3. Rejected-Directions Archive\n\n| Dropped | Reason |\n",
            encoding="utf-8")
    elif script == "validate_handoff.py":
        (spec / "feature-screens").mkdir(exist_ok=True)
        (spec / "feature-screens" / "01-primed.md").write_text(
            "# FS-001\n", encoding="utf-8")
    elif script == "validate_wireframe.py":
        (spec / "Wireframes.md").write_text(
            "## §3. Screen Inventory Summary\n\n"
            "| WF-XXX | Screen Name | Domain | Owner FS-XXX | Owner UC | Owner EI | Owner F | FR |\n"
            "|--------|-------------|--------|--------------|----------|----------|---------|----|\n"
            "| WF-001 | Primed | 01-primed | FS-001 | UC-001 | EI-001 | F-001 | |\n",
            encoding="utf-8")
        (spec / "wireframes").mkdir(exist_ok=True)
        (spec / "wireframes" / "01-primed.md").write_text(
            "# primed\n", encoding="utf-8")
    elif script == "validate_fr.py":
        (spec / "functional-requirements").mkdir(exist_ok=True)
        (spec / "functional-requirements" / "01-primed.md").write_text(
            "# FR-001\n", encoding="utf-8")
    # validate_roadmap.py reaches its record check on a bare dir.


class GateBootstrapTests(unittest.TestCase):
    def test_empty_runs_reports_gate_not_recorded(self):
        """First run on a set with no recorded pass: the record hinge fires."""
        for stage, script in GATES:
            with self.subTest(gate=script), \
                    tempfile.TemporaryDirectory(prefix="bootstrap-") as tmp:
                spec = Path(tmp)
                prime(spec, script)
                write_runs(spec, [])
                code, out = run_gate(script, spec)
                self.assertNotEqual(code, 0)
                self.assertIn("gate-not-recorded", out)

    def test_well_formed_pass_silences_record_failure(self):
        """Bootstrap step 3→4: after the agent appends a well-formed pass,
        the record hinge is silent (content failures, if any, remain)."""
        for stage, script in GATES:
            with self.subTest(gate=script), \
                    tempfile.TemporaryDirectory(prefix="bootstrap-") as tmp:
                spec = Path(tmp)
                prime(spec, script)
                write_runs(spec, [good_record(stage, script, script + "-t1")])
                _, out = run_gate(script, spec)
                self.assertNotIn("gate-not-recorded", out)
                self.assertNotIn("record-incomplete", out)
                self.assertNotIn("no-state", out)

    def test_missing_engine_or_run_id_is_record_incomplete(self):
        """Provenance is mandatory: pass records without non-empty
        engine + run-id fail loudly instead of counting."""
        variants = [
            {"result": "pass", "run-id": "x-t1"},                       # no engine
            {"result": "pass", "engine": "", "run-id": "x-t1"},          # empty engine
            {"result": "pass", "engine": "test"},                        # no run-id
            {"result": "pass", "engine": "test", "run-id": "  "},        # blank run-id
            {"result": "fail", "engine": "test", "run-id": "x-t1"},      # fail result
        ]
        for stage, script in GATES:
            for i, extra in enumerate(variants):
                with self.subTest(gate=script, variant=i), \
                        tempfile.TemporaryDirectory(prefix="bootstrap-") as tmp:
                    spec = Path(tmp)
                    prime(spec, script)
                    record = {"stage": stage, "script": script}
                    record.update(extra)
                    write_runs(spec, [record])
                    code, out = run_gate(script, spec)
                    self.assertEqual(code, 1)
                    self.assertIn("record-incomplete", out)

    def test_wrong_script_is_gate_not_recorded(self):
        """A pass recorded under another gate's script name does not satisfy
        this gate — no stage+script match means nothing was recorded here."""
        for stage, script in GATES:
            with self.subTest(gate=script), \
                    tempfile.TemporaryDirectory(prefix="bootstrap-") as tmp:
                spec = Path(tmp)
                prime(spec, script)
                write_runs(spec, [dict(good_record(stage, "other_gate.py",
                                                   "other-t1"))])
                code, out = run_gate(script, spec)
                self.assertEqual(code, 1)
                self.assertIn("gate-not-recorded", out)

    def test_missing_state_file_fails_closed(self):
        """Fail-closed is preserved: no state file, no pass, for all gates."""
        for stage, script in GATES:
            with self.subTest(gate=script), \
                tempfile.TemporaryDirectory(prefix="bootstrap-") as tmp:
                prime(Path(tmp), script)
                code, out = run_gate(script, Path(tmp))
                self.assertEqual(code, 1)
                self.assertIn("no-state", out)


if __name__ == "__main__":
    unittest.main()
