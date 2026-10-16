"""Bootstrap + record-provenance contract for the five machine gates.

Pins `project-docs-workflow` §State writes: the first gate run on a set with
no recorded pass reports `gate-not-recorded` (expected hinge, not content);
a well-formed pass entry (stage + script + result pass, non-empty
engine + run-id) silences the record failure; anything stage-matching but
not well-formed fails `record-incomplete` — hand-written records without
provenance never count as a pass.
"""

import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content" / "scripts"

sys.path.insert(0, str(SCRIPTS))
from _gate_state import issued_run_id, record_failures  # noqa: E402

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

    def test_unknown_state_shape_fails_closed(self):
        """The state file's own shape is checked before content/provenance: a
        version this gate does not know, a non-object, unparseable JSON, or a
        `validator_runs` that is not a list of records refuses the whole set
        with one clear code instead of crashing."""
        for stage, script in GATES:
            for payload in ('{"$schema_version": "project-docs-state-v4", '
                            '"validator_runs": []}',
                            '[]',
                            'not json'):
                with self.subTest(gate=script, payload=payload[:24]), \
                        tempfile.TemporaryDirectory(prefix="bootstrap-") as tmp:
                    spec = Path(tmp)
                    prime(spec, script)
                    (spec / ".project-docs-state.json").write_text(
                        payload, encoding="utf-8")
                    code, out = run_gate(script, spec)
                    self.assertEqual(code, 1)
                    self.assertIn("state-schema-unknown", out)

    def test_non_list_validator_runs_fails_by_shape(self):
        """A `validator_runs` that is not a list of records is refused by name
        (`state-schema-unknown` with the offending kind), never by a
        traceback — `{"validator_runs": {"oops": 1}}` used to crash the gate."""
        cases = (
            ('{"validator_runs": {"oops": 1}}', "dict"),
            ('{"validator_runs": "oops"}', "str"),
            ('{"validator_runs": [1]}', "non-object entries"),
        )
        for stage, script in GATES:
            for payload, kind in cases:
                with self.subTest(gate=script, kind=kind), \
                        tempfile.TemporaryDirectory(prefix="bootstrap-") as tmp:
                    spec = Path(tmp)
                    prime(spec, script)
                    (spec / ".project-docs-state.json").write_text(
                        payload, encoding="utf-8")
                    code, out = run_gate(script, spec)
                    self.assertEqual(code, 1)
                    self.assertIn("state-schema-unknown", out)
                    self.assertIn(kind, out)

    def test_state_without_schema_version_still_gates(self):
        """Backward compat: a pre-v5 spec carries no `$schema_version` and
        keeps gating — migrating it is opt-in, not a prerequisite."""
        for stage, script in GATES:
            with self.subTest(gate=script), \
                    tempfile.TemporaryDirectory(prefix="bootstrap-") as tmp:
                spec = Path(tmp)
                prime(spec, script)
                write_runs(spec, [good_record(stage, script, script + "-t1")])
                _, out = run_gate(script, spec)
                self.assertNotIn("state-schema-unknown", out)
                self.assertNotIn("record-incomplete", out)

    def test_fabricated_run_id_fails_incomplete(self):
        """R2 — provenance cannot be invented: a pass whose run-id is not one
        this gate issued (hash-shaped but unverifiable, or carrying a wrong
        hash) fails `record-incomplete` instead of counting."""
        for stage, script in GATES:
            fabricated = [
                {"result": "pass", "engine": "test",
                 "run-id": script + "-000000000000"},               # no `at`
                {"result": "pass", "engine": "test",
                 "at": "2026-01-01T00:00:00Z",
                 "run-id": script + "-000000000000"},               # wrong hash
            ]
            for i, extra in enumerate(fabricated):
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

    def test_clean_run_prints_the_run_id_it_accepts(self):
        """R2 — the gate's own stdout is the only source of the run-id: a
        content-clean run prints it, and the value printed is the one the gate
        accepts back. A dirty run issues nothing."""
        def issued(spec, content_clean):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                record_failures(spec, 6, "validate_fr.py", content_clean)
            return buf.getvalue()

        with tempfile.TemporaryDirectory(prefix="bootstrap-") as tmp:
            spec = Path(tmp)
            prime(spec, "validate_fr.py")
            write_runs(spec, [])

            self.assertNotIn("run-id:", issued(spec, content_clean=False))

            out = issued(spec, content_clean=True)
            run_id = re.search(r"^run-id: (\S+)$", out, re.M).group(1)
            at = re.search(r"^at: (\S+)$", out, re.M).group(1)
            self.assertEqual(run_id, issued_run_id("validate_fr.py", spec, at))

            write_runs(spec, [{"stage": 6, "script": "validate_fr.py",
                               "result": "pass", "engine": "test",
                               "at": at, "run-id": run_id}])
            _, gate_out = run_gate("validate_fr.py", spec)
            self.assertNotIn("record-incomplete", gate_out)
            self.assertNotIn("gate-not-recorded", gate_out)

    def test_only_the_issued_run_id_counts(self):
        """R2 — the run-id the gate prints on a clean run is accepted for that
        content, and stops counting once the content moves (the pass cannot be
        carried over to a set it never ran on)."""
        at = "2026-01-01T00:00:00Z"
        for stage, script in GATES:
            with self.subTest(gate=script), \
                    tempfile.TemporaryDirectory(prefix="bootstrap-") as tmp:
                spec = Path(tmp)
                prime(spec, script)
                record = good_record(stage, script,
                                     issued_run_id(script, spec, at))
                record["at"] = at
                write_runs(spec, [record])
                _, out = run_gate(script, spec)
                self.assertNotIn("record-incomplete", out)
                self.assertNotIn("gate-not-recorded", out)

                # Same record, content changed since the run: stale, not a pass.
                (spec / "later-addition.md").write_text("# added\n", encoding="utf-8")
                code, out = run_gate(script, spec)
                self.assertEqual(code, 1)
                self.assertIn("record-incomplete", out)


if __name__ == "__main__":
    unittest.main()
