"""Stage-3 design-direction gate contract.

`validate_design_direction.py` must exist, ship with installs, be invoked
by the design-direction workflow, and catch every failure mode it lists:
a missing concept archive, fewer than three directions, a missing Identity
Statement, §5 EI cites that resolve nowhere, EI theses that name concrete
screens, and a missing stage-3 gate record (fail-closed when the state
file itself is absent).
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
GATE = CONTENT / "scripts" / "validate_design_direction.py"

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


ANNEX_ROW = (
    "| `EI-001` | The primary daily action dominates its surface "
    "| UC-001 | `VD-001` |\n"
)

FIRST_GLANCE_ROW = "| `EI-001` | anchor | realization | ok |\n"


def minimal_dd(tmp: Path, *, broken: str = "") -> Path:
    """Build a tiny spec dir. `broken` selects one failure to inject."""
    (tmp / "Design_Direction.md").write_text(
        "# Demo — Design Direction\n"
        "\n"
        "## §1. Concept Directions (stage 3 concept collection)\n"
        "\n"
        "### Concept-A: Calm\n"
        "### Concept-B: Dense\n"
        "### Concept-C: Playful\n"
        "\n"
        "**Selected direction**: Concept-A\n"
        "\n"
        "## §2. Identity Statement\n"
        "\n"
        "Calm confidence against three noisy rivals.\n"
        "\n"
        "## §2A. Functional orientation\n"
        "\n"
        "### EI Annex — Experience Intents allocated at this stage\n"
        "\n"
        "| EI | Perceptual thesis | Source UC | Realized under VD |\n"
        "|----|---|---|---|\n"
        + ANNEX_ROW +
        "\n"
        "## §3. Rejected-Directions Archive\n"
        "\n"
        "| Direction | Reason rejected | Why winner wins |\n"
        "|---|---|---|\n"
        "| Concept-D | too weird | A wins |\n"
        "\n"
        "## §5. VD Annex\n"
        "\n"
        "| EI | First Glance anchor (§2) | UI realization | Verification |\n"
        "|----|---|---|---|\n"
        + FIRST_GLANCE_ROW,
        encoding="utf-8",
    )
    (tmp / "PRD.md").write_text(
        "## 5. Product Truth\n| G1 | UC-001 | GF-001 | FR |\n"
        "\n"
        "## 8. Screen Inventory\n"
        "\n"
        "| # | Screen Name | Description | Priority | Dependencies |\n"
        "|---|---|---|---|---|\n"
        "| 1 | Home | Main screen | P0 | None |\n",
        encoding="utf-8",
    )
    dd = tmp / "Design_Direction.md"
    text = dd.read_text(encoding="utf-8")
    if broken == "no-archive":
        text = text.split("## §3. Rejected-Directions Archive")[0]
    elif broken == "concept-count":
        text = text.replace("### Concept-C: Playful\n", "")
        text = text.replace("| Concept-D | too weird | A wins |\n", "")
    elif broken == "no-identity":
        head, _, tail = text.partition("## §2. Identity Statement")
        _, _, rest = tail.partition("## §2A. Functional orientation")
        text = head + "## §2A. Functional orientation" + rest
    elif broken == "ei-unresolved":
        text = text.replace("`EI-001` | anchor", "`EI-999` | anchor")
    elif broken == "ei-names-screen":
        text = text.replace("dominates its surface", "dominates Home")
    dd.write_text(text, encoding="utf-8")
    if broken != "no-state":
        (tmp / ".project-docs-state.json").write_text(
            json.dumps({"validator_runs": [
                {"stage": 3, "script": "validate_design_direction.py",
                 "result": "pass", "engine": "test",
                 "run-id": "validate_design_direction.py-t1"},
            ]}),
            encoding="utf-8",
        )
    batch = tmp / "references" / "visual-research" / "b1-demo"
    (batch / "images").mkdir(parents=True, exist_ok=True)
    (batch / "SELECTION.md").write_text(
        "# Selection\n\ntrigger: demo fixture\n\n"
        "| file | pin_url | collected | informs | verdict |\n"
        "|------|---------|-----------|---------|---------|\n"
        "| images/m01_keep.jpg | https://www.pinterest.com/pin/1/ | "
        "2026-10-14 | b1-direction-A | KEEP |\n",
        encoding="utf-8")
    (batch / "ANALYSIS.md").write_text(
        "## KEEP 01 \u2014 images/m01_keep.jpg \u2014 https://www.pinterest.com/pin/1/ \u2014 collected 2026-10-14\n"
        "Archetype: feed\n"
        "Layout: header / hero-ratio balanced / list over grid / CTA below hero / tab nav\n"
        "Hierarchy: H1-scale large / steady title rhythm / high CTA contrast / balanced density\n"
        "DNA: warm neutrals / 17-13-11 type scale / rounded-xl shapes / soft surface depth / outline icons / tight imagery crop / still motion feel\n"
        "ValueCarrier: streak proof row + CTA copy observed\n"
        "Steal (<=3, structural): hero-ratio; section order; CTA placement\n"
        "Avoid (<=2, incl. dark-pattern / container-debt): streak-anxiety copy; nested-card debt\n"
        "Informs: b1-direction-A\n"
        "\n## GROUPING \u2014 2-4 groups\n"
        '- Group A "calm ledger": members 01 \u2014 thesis reads calm at a glance \u2014 fits Concept-A because quiet hero hierarchy\n'
        '- Group B "warm coach": members 01 \u2014 thesis reads encouraging \u2014 fits Concept-B because proof-led carrier\n'
        "Verdict: Group A chosen, carries hero-ratio + CTA placement; Group B archived \u2014 encouraging tone fights calm thesis\n",
        encoding="utf-8")
    (batch / "images" / "m01_keep.jpg").write_text("x", encoding="utf-8")
    return tmp


class DesignDirectionGateContractTests(unittest.TestCase):
    def test_gate_script_exists_and_executable(self):
        self.assertTrue(GATE.is_file())
        self.assertTrue(bool(GATE.stat().st_mode & 0o111))

    def test_gate_ships_with_install(self):
        with tempfile.TemporaryDirectory(prefix="installer-") as tmp:
            target = Path(tmp)
            Installer(target, ide="agents", backup=False).install()
            self.assertTrue(
                (target / ".agents/scripts/validate_design_direction.py")
                .is_file()
            )

    def test_gate_is_wired_into_the_workflow(self):
        command = read("skills/ios-project-docs/SKILL.md")
        self.assertIn("validate_design_direction.py", command)
        workflow = read("skills/project-docs-workflow/SKILL.md")
        self.assertIn("validate_design_direction.py", workflow)

    def test_clean_spec_passes(self):
        with tempfile.TemporaryDirectory(prefix="dd-gate-") as tmp:
            code, out = run_gate(minimal_dd(Path(tmp)))
            self.assertEqual(0, code, msg=out)

    def test_missing_archive_fails(self):
        with tempfile.TemporaryDirectory(prefix="dd-gate-") as tmp:
            code, out = run_gate(minimal_dd(Path(tmp), broken="no-archive"))
            self.assertEqual(1, code)
            self.assertIn("no-concept-archive", out)

    def test_concept_count_fails(self):
        with tempfile.TemporaryDirectory(prefix="dd-gate-") as tmp:
            code, out = run_gate(minimal_dd(Path(tmp), broken="concept-count"))
            self.assertEqual(1, code)
            self.assertIn("concept-count", out)

    def test_pruned_archive_counts_toward_concepts(self):
        """Post-selection pruning keeps the winner in §1 and moves losers
        to §3 rows — the count must hold across both, not fail a pruned file."""
        with tempfile.TemporaryDirectory(prefix="dd-gate-") as tmp:
            spec = minimal_dd(Path(tmp))
            dd = spec / "Design_Direction.md"
            text = dd.read_text(encoding="utf-8")
            text = text.replace("### Concept-B: Dense\n", "")
            text = text.replace("### Concept-C: Playful\n", "")
            text = text.replace(
                "| Concept-D | too weird | A wins |",
                "| Concept-D | too weird | A wins |\n"
                "| Concept-B | too dense | A wins |\n"
                "| Concept-C | too playful | A wins |",
            )
            dd.write_text(text, encoding="utf-8")
            code, out = run_gate(spec)
            self.assertEqual(0, code, msg=out)

    def test_missing_identity_fails(self):
        with tempfile.TemporaryDirectory(prefix="dd-gate-") as tmp:
            code, out = run_gate(minimal_dd(Path(tmp), broken="no-identity"))
            self.assertEqual(1, code)
            self.assertIn("no-identity", out)

    def test_unresolved_ei_fails(self):
        with tempfile.TemporaryDirectory(prefix="dd-gate-") as tmp:
            code, out = run_gate(minimal_dd(Path(tmp), broken="ei-unresolved"))
            self.assertEqual(1, code)
            self.assertIn("ei-unresolved EI-999", out)

    def test_ei_naming_screen_fails(self):
        with tempfile.TemporaryDirectory(prefix="dd-gate-") as tmp:
            code, out = run_gate(
                minimal_dd(Path(tmp), broken="ei-names-screen"))
            self.assertEqual(1, code)
            out2 = out
            self.assertIn("ei-names-screen", out2)
            self.assertIn("EI-001", out2)

    def test_missing_state_file_fails_closed(self):
        with tempfile.TemporaryDirectory(prefix="dd-gate-") as tmp:
            code, out = run_gate(minimal_dd(Path(tmp), broken="no-state"))
            self.assertEqual(1, code)
            self.assertIn("no-state", out)

    def test_stale_record_fails_and_fresh_passes(self):
        with tempfile.TemporaryDirectory(prefix="dd-gate-") as tmp:
            spec = minimal_dd(Path(tmp))
            (spec / ".project-docs-state.json").write_text(
                json.dumps({"validator_runs": [
                    {"stage": 2, "script": "validate_design_direction.py",
                     "result": "pass"},
                ]}),
                encoding="utf-8",
            )
            code, out = run_gate(spec)
            self.assertEqual(1, code)
            self.assertIn("gate-not-recorded", out)
            self.assertIn("stage-3", out)


class DesignDirectionProseContractTests(unittest.TestCase):
    """Stage-3 prose upgrades (U3/U6/U7/U10) pinned so they cannot regress."""

    def test_nontext_contrast_in_skill(self):
        skill = read("skills/project-docs-design-direction/SKILL.md")
        self.assertIn("SC 1.4.11", skill)
        self.assertIn("non-text contrast", skill)

    def test_anti_goal_in_skill_and_template(self):
        skill = read("skills/project-docs-design-direction/SKILL.md")
        self.assertIn("anti-goal", skill)
        template = read("skills/project-docs-design-direction/references/Design_Direction.md")
        self.assertIn("Anti-goal", template)

    def test_state_matrix_in_skill_and_template(self):
        skill = read("skills/project-docs-design-direction/SKILL.md")
        self.assertIn("Focus-Visible", skill)
        template = read("skills/project-docs-design-direction/references/Design_Direction.md")
        self.assertIn("Focus-Visible", template)

    def test_fixed_fluid_in_skill_and_template(self):
        skill = read("skills/project-docs-design-direction/SKILL.md")
        self.assertIn("fluid", skill)
        template = read("skills/project-docs-design-direction/references/Design_Direction.md")
        self.assertIn("fluid", template)


if __name__ == "__main__":
    unittest.main()
