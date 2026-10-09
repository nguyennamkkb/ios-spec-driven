"""Stage-5 wireframe gate contract.

`validate_wireframe.py` must exist, ship with installs, be invoked by the
wireframe workflow, and catch every failure mode it lists: uncovered FS
screens, WF rows pointing at no FS screen, duplicated/gapped WF numbering,
missing or dangling Source UC / Source EI / Owner F-XXX cites, premature
FR cites in the back-fill column, and a missing stage-5 gate record.
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
GATE = CONTENT / "scripts" / "validate_wireframe.py"

sys.path.insert(0, str(ROOT / "src"))
from ios_spec_driven_installer.installer import Installer  # noqa: E402


def read(relative_path: str) -> str:
    return (CONTENT / relative_path).read_text(encoding="utf-8")


def run_gate(spec: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(GATE), str(spec), *extra],
        capture_output=True,
        text=True,
        timeout=30,
    )


WF_ROWS = """\
| WF-001 | Splash | Consumption | Light | (system) | — | — | — | — |
| WF-002 | Login | Action | Medium | 01-demo | UC-001 | EI-001 | F-001 | {fr_cell} |
"""

MASTER = """\
# Demo — Wireframes

## §3. Screen Inventory Summary

| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |
|------------------|-------------|-----------|---------|--------|----------|----------|-------------|----------------|
{rows}
"""


def minimal_spec(tmp: Path, *, broken: str = "") -> Path:
    """Build a tiny spec dir. `broken` selects one failure to inject."""
    (tmp / "wireframes").mkdir(parents=True)
    (tmp / "feature-screens").mkdir(parents=True)
    (tmp / "wireframes" / "01-demo.md").write_text(
        "# 01 — Demo\n", encoding="utf-8"
    )
    (tmp / "feature-screens" / "FS-001-splash.md").write_text(
        "# FS-001 Splash\n", encoding="utf-8"
    )
    (tmp / "feature-screens" / "FS-002-login.md").write_text(
        "# FS-002 Login\n", encoding="utf-8"
    )
    (tmp / "feature-screens" / "_function-map.md").write_text(
        "| F-ID | Name | UCs | Screen |\n"
        "| F-001 | Log in | UC-001 | FS-002 |\n",
        encoding="utf-8",
    )
    (tmp / "PRD.md").write_text(
        "## 5. Product Truth\n| G1 | UC-001 | GF-001 | FR |\n",
        encoding="utf-8",
    )
    (tmp / "Design_Direction.md").write_text(
        "# Design Direction\n`EI-001` realizes calm under `VD-001`.\n",
        encoding="utf-8",
    )
    rows = WF_ROWS.format(fr_cell="(deferred to Stage 6)")
    if broken == "uncovered":
        (tmp / "feature-screens" / "FS-003-orphan.md").write_text(
            "# FS-003 Orphan\n", encoding="utf-8"
        )
    elif broken == "not-in-fs":
        rows += ("| WF-003 | Ghost | Action | Medium | 01-demo "
                 "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |\n")
    elif broken == "duplicate":
        rows += ("| WF-002 | Login | Action | Medium | 01-demo "
                 "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |\n")
    elif broken == "gap":
        rows = rows.replace("| WF-002 |", "| WF-003 |")
    elif broken == "no-source-uc":
        rows = rows.replace("| UC-001 | EI-001 |", "| — | EI-001 |")
    elif broken == "no-source-ei":
        rows = rows.replace("| UC-001 | EI-001 |", "| UC-001 | — |")
    elif broken == "no-owner-f":
        rows = rows.replace("| EI-001 | F-001 |", "| EI-001 | — |")
    elif broken == "unresolvable-uc":
        rows = rows.replace("UC-001 | EI-001", "UC-999 | EI-001")
    elif broken == "unresolvable-ei":
        rows = rows.replace("UC-001 | EI-001", "UC-001 | EI-999")
    elif broken == "unresolvable-f":
        rows = rows.replace("EI-001 | F-001", "EI-001 | F-999")
    elif broken == "forward":
        rows = rows.replace("(deferred to Stage 6)", "FR-001")
    (tmp / "Wireframes.md").write_text(
        MASTER.format(rows=rows), encoding="utf-8"
    )
    return tmp


class WireframeGateContractTests(unittest.TestCase):
    def test_gate_script_exists_and_executable(self):
        self.assertTrue(GATE.is_file())
        self.assertTrue(bool(GATE.stat().st_mode & 0o111))

    def test_gate_ships_with_install(self):
        with tempfile.TemporaryDirectory(prefix="installer-") as tmp:
            target = Path(tmp)
            Installer(target, ide="agents", backup=False).install()
            self.assertTrue(
                (target / ".agents/scripts/validate_wireframe.py").is_file()
            )

    def test_gate_is_wired_into_the_workflow(self):
        self.assertIn(
            "validate_wireframe.py", read("skills/ios-project-docs/SKILL.md")
        )
        self.assertIn(
            "validate_wireframe.py",
            read("skills/project-docs-workflow/SKILL.md"),
        )
        self.assertIn(
            "validate_wireframe.py",
            read("skills/project-docs-wireframes/SKILL.md"),
        )
        self.assertIn(
            "validate_wireframe.py", read("skills/project-docs-fr/SKILL.md")
        )

    def test_clean_spec_passes(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            proc = run_gate(minimal_spec(Path(tmp)))
            self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)

    def test_uncovered_fs_screen_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            proc = run_gate(minimal_spec(Path(tmp), broken="uncovered"))
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("fs-screen-uncovered", out)
            self.assertIn("FS-003", out)

    def test_wf_not_in_feature_screen_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            proc = run_gate(minimal_spec(Path(tmp), broken="not-in-fs"))
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("wf-not-in-feature-screen", out)
            self.assertIn("WF-003", out)

    def test_duplicate_wf_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            proc = run_gate(minimal_spec(Path(tmp), broken="duplicate"))
            self.assertEqual(proc.returncode, 1)
            self.assertIn("wf-duplicate", proc.stdout + proc.stderr)

    def test_numbering_gap_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            proc = run_gate(minimal_spec(Path(tmp), broken="gap"))
            self.assertEqual(proc.returncode, 1)
            self.assertIn("wf-numbering-gap", proc.stdout + proc.stderr)

    def test_missing_cites_fail(self):
        for broken, needle in (
            ("no-source-uc", "no-source-uc"),
            ("no-source-ei", "no-source-ei"),
            ("no-owner-f", "no-owner-f"),
        ):
            with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
                proc = run_gate(minimal_spec(Path(tmp), broken=broken))
                self.assertEqual(proc.returncode, 1, msg=broken)
                out = proc.stdout + proc.stderr
                self.assertIn(needle, out)
                self.assertIn("WF-002", out)

    def test_system_rows_may_leave_cites_blank(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            proc = run_gate(minimal_spec(Path(tmp)))
            self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)

    def test_unresolvable_cites_fail(self):
        for broken, needle in (
            ("unresolvable-uc", "unresolvable-uc-cite UC-999"),
            ("unresolvable-ei", "unresolvable-ei-cite EI-999"),
            ("unresolvable-f", "unresolvable-f-cite F-999"),
        ):
            with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
                proc = run_gate(minimal_spec(Path(tmp), broken=broken))
                self.assertEqual(proc.returncode, 1, msg=broken)
                self.assertIn(needle, proc.stdout + proc.stderr)

    def test_forward_read_fails_unless_backfill_allowed(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp), broken="forward")
            bare = run_gate(spec)
            self.assertEqual(bare.returncode, 1)
            out = bare.stdout + bare.stderr
            self.assertIn("forward-read FR-001", out)
            allowed = run_gate(spec, "--allow-backfill")
            self.assertEqual(
                allowed.returncode, 0, msg=allowed.stdout + allowed.stderr
            )

    def test_no_domain_files_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            for f in (spec / "wireframes").glob("*.md"):
                f.unlink()
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            self.assertIn("no-domain-files", proc.stdout + proc.stderr)

    def test_no_inventory_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / "Wireframes.md").write_text(
                "# Demo — Wireframes\n", encoding="utf-8"
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            self.assertIn("no-inventory", proc.stdout + proc.stderr)

    def test_stage4_only_record_fails_and_stage5_passes(self):
        import json

        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / ".project-docs-state.json").write_text(
                json.dumps({"validator_runs": [
                    {"stage": 4, "script": "validate_handoff.py",
                     "result": "pass"},
                ]}),
                encoding="utf-8",
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("gate-not-recorded", out)
            self.assertIn("stage-5", out)
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / ".project-docs-state.json").write_text(
                json.dumps({"validator_runs": [
                    {"stage": 5, "script": "validate_wireframe.py",
                     "result": "pass"},
                ]}),
                encoding="utf-8",
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 0,
                             msg=proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
