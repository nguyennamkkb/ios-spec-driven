"""Visual-research contract — `references/_visual-research.md`, three gates.

Presence-conditional: bodies without `visual-research/` cites skip both
checks. With cites: the batch SELECTION.md must exist
(`visual-ref-no-manifest`) and every cited keep file must exist on disk
(`visual-ref-dangling`). No new gate script — the checks live in the
stage 3/4/5 gates.
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
HGATE = CONTENT / "scripts" / "validate_handoff.py"
WGATE = CONTENT / "scripts" / "validate_wireframe.py"
DGATE = CONTENT / "scripts" / "validate_design_direction.py"

sys.path.insert(0, str(ROOT / "src"))
from ios_spec_driven_installer.installer import Installer  # noqa: E402


def read(relative_path: str) -> str:
    return (CONTENT / relative_path).read_text(encoding="utf-8")


def run_gate(gate: Path, spec: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(gate), str(spec), *extra],
        capture_output=True,
        text=True,
        timeout=30,
    )

CITE = "`visual-research/b1-ob/images/m01_keep.jpg`"
STATE4 = ('{"validator_runs": [{"stage": 4, "script": "validate_handoff.py", '
          '"result": "pass", "engine": "test", "run-id": "validate_handoff.py-t1"}]}')
STATE5 = ('{"validator_runs": [{"stage": 5, "script": "validate_wireframe.py", '
          '"result": "pass", "engine": "test", "run-id": "validate_wireframe.py-t1"}]}')
STATE3 = ('{"validator_runs": [{"stage": 3, '
          '"script": "validate_design_direction.py", "result": "pass", '
          '"engine": "test", "run-id": "validate_design_direction.py-t1"}]}')


PIN_URL = "https://www.pinterest.com/pin/1/"
KEEP_FILE = "images/m01_keep.jpg"


def selection_md(*, informs: str) -> str:
    """SELECTION.md new shape: every KEEP/MAYBE row carries `informs:`."""
    return (
        "# Selection\n\ntrigger: onboarding hero study\n\n"
        "| file | pin_url | collected | informs | verdict |\n"
        "|------|---------|-----------|---------|---------|\n"
        f"| {KEEP_FILE} | {PIN_URL} | 2026-10-14 | {informs} | KEEP |\n"
    )


def analysis_md(*, informs: str, with_cards: bool = True,
                with_grouping: bool = True) -> str:
    """ANALYSIS.md new shape: one STYLE-CARD per keep + GROUPING + Verdict."""
    card = (
        f"## KEEP 01 \u2014 {KEEP_FILE} \u2014 {PIN_URL} \u2014 collected 2026-10-14\n"
        "Archetype: feed\n"
        "Layout: header / hero-ratio balanced / list over grid / CTA below hero / tab nav\n"
        "Hierarchy: H1-scale large / steady title rhythm / high CTA contrast / balanced density\n"
        "DNA: warm neutrals / 17-13-11 type scale / rounded-xl shapes / soft surface depth / outline icons / tight imagery crop / still motion feel\n"
        "ValueCarrier: streak proof row + CTA copy observed\n"
        "Steal (<=3, structural): hero-ratio; section order; CTA placement\n"
        "Avoid (<=2, incl. dark-pattern / container-debt): streak-anxiety copy; nested-card debt\n"
        f"Informs: {informs}\n"
    )
    grouping = (
        "## GROUPING \u2014 2-4 groups\n"
        '- Group A "calm ledger": members 01 \u2014 thesis reads calm at a glance \u2014 fits Concept-A because quiet hero hierarchy\n'
        '- Group B "warm coach": members 01 \u2014 thesis reads encouraging \u2014 fits Concept-B because proof-led carrier\n'
        "Verdict: Group A chosen, carries hero-ratio + CTA placement; Group B archived \u2014 encouraging tone fights calm thesis\n"
    )
    parts = []
    if with_cards:
        parts.append(card)
    if with_grouping:
        parts.append(grouping)
    return "\n".join(parts)


def write_batch(batch: Path, *, informs: str, trigger: str = "onboarding hero study",
                with_file: bool = True, with_cards: bool = True,
                with_grouping: bool = True) -> None:
    """Write one new-shape batch dir (SELECTION + ANALYSIS + keep file)."""
    shutil.rmtree(batch, ignore_errors=True)
    (batch / "images").mkdir(parents=True, exist_ok=True)
    (batch / "SELECTION.md").write_text(
        selection_md(informs=informs).replace(
            "trigger: onboarding hero study", f"trigger: {trigger}"),
        encoding="utf-8")
    (batch / "ANALYSIS.md").write_text(
        analysis_md(informs=informs, with_cards=with_cards,
                    with_grouping=with_grouping),
        encoding="utf-8")
    if with_file:
        (batch / KEEP_FILE).write_text("fake-bytes", encoding="utf-8")


def three_batches(tmp: Path) -> Path:
    """b1/b2/b3 batches in full new shape (plan \u00a73.5 pass fixture)."""
    base = tmp / "references" / "visual-research"
    write_batch(base / "b1-concept-demo", informs="b1-direction-A",
                trigger="stage-3 concept anchors")
    write_batch(base / "b2-onboarding-value-demo", informs="b2-\u00a78-tier+hero",
                trigger="stage-4 value carriers")
    write_batch(base / "b3-functional-pattern-demo", informs="b3-grouping",
                trigger="stage-4 composition grammar")
    return tmp


def manifest(tmp: Path, *, with_file: bool = True) -> Path:
    """Write the batch manifest, optionally with the cited keep file."""
    write_batch(tmp / "references" / "visual-research" / "b1-ob",
                informs="stage 4 / OB-1 hero", with_file=with_file)
    return tmp


TEMPLATE_FS = (CONTENT / "skills" / "project-docs-feature-screens"
               / "references" / "Feature_Screen.md").read_text(encoding="utf-8")

FS_OK = """\
# Feature Screen — FS-001 Demo screen

## §1. Identity + Trace

- **ID**: `FS-001`
- **Trace**: `UC-001` + `EI-001`
- **Necessity**: focus-task

## §2. Entry / Exit

- **Entry points**: tab Demo

## §3. Sections + Components

1. **Main** — one control.
   - touch target: at least 44pt
   - safe-area notes: home-indicator clear

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| mood | enum | yes | 1-5 | err_mood |

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping | Function |
|--------|---------|-------------------|---------|---------|-----------------|----------|
| Save | tap | mood picked | spinner | toast | err_mood → retry | `F-001` |

## §6. Screen States

- **loading**: skeleton
- **content**: ready
- **empty**: N/A — the control is always present
- **error**: message + retry
- **offline**: cached
- **permission-denied**: N/A — no system permission

## §7. Error Mapping

| Failure (function failure) | User message | Recovery |
|----------------------------|--------------|----------|
| err_mood | pick one | retry |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility | Rationale |
|---------|------------|-----------|
| The answer | `IMMEDIATE` | it answers the screen value question with evidence |
| Secondary link | `SECONDARY` | stays quiet so the decision stays clear |

**Counter Hypothesis** — the alternative anchor considered.

| | |
|---|---|
| Counter hypothesis | a stats-first header |
| Why it loses | it answers a different question than the screen's |
| Chosen anchor | The answer |

## §9. Acceptance (3–6 Given/When/Then)

1. Given a, When b, Then c
2. Given a, When b, Then c
3. Given a, When b, Then c

## §10. Checklist

__CHECKLIST__
"""

FS_OK = FS_OK.replace("__CHECKLIST__", "\n".join(
    line.replace("- [ ]", "- [x]")
    for line in TEMPLATE_FS.splitlines()
    if line.startswith("- [ ] **[REQUIRED]**")
))

FUNCTION_MAP_OK = """\
| F-ID | Name (verb + object) | UCs | Type | GoalCrit | UserVal | Freq | Aha | DepUnlock | Biz | Friction | Priority | Evidence | Depends on | Screen |
|------|----------------------|-----|------|----------|---------|------|-----|-----------|-----|----------|----------|----------|------------|--------|
| F-001 | Record mood entry | UC-001 | Input | 4 | 4 | 5 | 3 | 2 | 3 | 2 | P0 | PRD | - | FS-001 |
"""

INDEX_VOCAB = """\

## §6. Screen States

loading | content | empty | error | offline | permission-denied
"""


def handoff_spec(tmp: Path, *, cite: bool = False, bare: bool = False) -> Path:
    (tmp / "feature-screens").mkdir(parents=True, exist_ok=True)
    body = FS_OK
    if cite:
        body = body.replace("- **Necessity**: focus-task",
                            "- **Necessity**: focus-task\n- **Study**: see " + CITE)
    (tmp / "feature-screens" / "FS-001-demo.md").write_text(body, encoding="utf-8")
    (tmp / "Feature_Screen.md").write_text(
        "| FS | Screen |\n|---|---|\n| FS-001 | demo |\n" + INDEX_VOCAB,
        encoding="utf-8")
    (tmp / "feature-screens" / "_function-map.md").write_text(
        FUNCTION_MAP_OK, encoding="utf-8")
    (tmp / "PRD.md").write_text(
        "## 5. Product Truth\n| G1 | UC-001 | GF-001 | FR |\n"
        "\n## 6. Scope\n\nDemo.\n"
        "\n## 8. Screen Inventory\n| 1 | Demo | Demo | Demo |\n"
        "\n## 9. Timeline\n\nSoon.\n",
        encoding="utf-8")
    (tmp / "Design_Direction.md").write_text(
        "## §2. Identity Statement\n\n### EI Annex\n\n"
        "| EI | Perceptual thesis | Source UC | Realized under VD |\n"
        "|----|-------------------|-----------|-------------------|\n"
        "| `EI-001` | the answer dominates | `UC-001` | `VD-001` |\n",
        encoding="utf-8")
    (tmp / ".project-docs-state.json").write_text(STATE4, encoding="utf-8")
    if not bare:
        manifest(tmp, with_file=True)
    return tmp


G_BLOCK = """\
Screen value sentence: demo returns users to their work.
Primary meaning and action: see and save.
Minimum evidence visible now: one control.
Supporting and deferred information: history deferred.
Dominant information carrier: the control.
Grouping map and relationship type: single group, sequential relationship.
Container inventory with justification: one card, it bounds the control.
Open-space role: breathing room around the card.
Overload / long-content strategy: single moment per screen.
Empty-state value and next action: first run shows hints.
Visual Hierarchy #1 → #4 (eye-priority order): title, control, CTA, help.
Content Zones Map (A/B/C/D): A title, B control, C help, D legal.
ASCII layout with component references: [Component:btnPrimary §3.1] under the control.
Component list citing _common-components.md §3.1: inputs and buttons.
Layout variants (≥1 for Medium/Dense): stacked narrow variant.
"""


def wireframe_spec(tmp: Path, *, cite: bool = False, bare: bool = False) -> Path:
    (tmp / "wireframes").mkdir(parents=True, exist_ok=True)
    (tmp / "feature-screens").mkdir(parents=True, exist_ok=True)
    extra = f"\ninformed-by: {CITE} structural precedent\n" if cite else ""
    (tmp / "wireframes" / "01-demo.md").write_text(
        "# 01 — Demo\n\nTouch targets sized per ladder.\n\n"
        "## §A. Domain + Sources\nDemo entry.\n\n"
        "## §B. Divergent Composition Concepts\nConcepts A and B." + extra + "\n"
        "## §C. Low-Fi Structural Evidence\nChecked.\n\n"
        "## §D. Functional Prototype Sprint\nState sequences with touch targets.\n\n"
        "## §E. State Matrix\nFirst Visit, Returning, Error, Loading, Empty, "
        "Success, Disabled.\n\n"
        "## §F. UX Direction Gate\nApproved.\n\n"
        "## §G. Approved Wireframes\n" + G_BLOCK + "WF-001, WF-002.\n",
        encoding="utf-8")
    (tmp / "feature-screens" / "FS-001-splash.md").write_text(
        "# FS-001 Splash\n\n## §1. Identity + Trace\n\nWF-001.\n", encoding="utf-8")
    (tmp / "feature-screens" / "FS-002-demo.md").write_text(
        "# FS-002 Demo\n\n## §1. Identity + Trace\n\nWF-002.\n", encoding="utf-8")
    (tmp / "feature-screens" / "_function-map.md").write_text(
        "| F-ID | Name | UCs | Screen |\n"
        "| F-001 | Save demo | UC-001 | FS-002 |\n",
        encoding="utf-8")
    (tmp / "Wireframes.md").write_text(
        "# Demo — Wireframes\n\n## §3. Screen Inventory Summary\n\n"
        "| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner FS-XXX | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |\n"
        "|------------------|-------------|-----------|---------|--------|----------|----------|----------|-------------|----------------|\n"
        "| WF-001 | Splash | Consumption | Light | (system) | FS-001 | — | — | — | — |\n"
        "| WF-002 | Demo | Action | Medium | 01-demo | FS-002 | UC-001 | EI-001 | F-001 | (deferred to Stage 6) |\n",
        encoding="utf-8")
    (tmp / "PRD.md").write_text(
        "## 5. Product Truth\n| G1 | UC-001 | GF-001 | FR |\n", encoding="utf-8")
    (tmp / "Design_Direction.md").write_text(
        "# Design Direction\n`EI-001` realizes calm under `VD-001`.\n",
        encoding="utf-8")
    (tmp / ".project-docs-state.json").write_text(STATE5, encoding="utf-8")
    if not bare:
        manifest(tmp, with_file=True)
    return tmp


def dd_spec(tmp: Path, *, cite: bool = False, bare: bool = False) -> Path:
    extra = f"\ninformed-by: {CITE} mood anchor\n" if cite else ""
    (tmp / "Design_Direction.md").write_text(
        "# Demo — Design Direction\n\n## §1. Concept Directions\n\n"
        "### Concept-A\nCalm ledger metaphor." + extra + "\n"
        "### Concept-B\nWarm coach metaphor.\n\n"
        "### Concept-C\nQuiet instrument metaphor.\n\n"
        "## §2. Identity Statement\n\nCalm capable friend.\n\n"
        "### EI Annex\n\n| EI | Thesis | Source UC | VD |\n"
        "|----|--------|-----------|----|\n"
        "## §3. Rejected-Directions Archive\n\n"
        "- Concept-D rejected: noisy arcade, fights calm thesis.\n\n"
        "## §5. VD Annex\n\nVD-001 adopt record.\n",
        encoding="utf-8")
    (tmp / ".project-docs-state.json").write_text(STATE3, encoding="utf-8")
    if not bare:
        manifest(tmp, with_file=True)
    return tmp


class VisualHandoffTests(unittest.TestCase):
    def test_clean_spec_without_cites_passes(self):
        with tempfile.TemporaryDirectory(prefix="vr-handoff-") as t:
            out = run_gate(HGATE, handoff_spec(Path(t)))
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
    def test_missing_batch_fails(self):
        with tempfile.TemporaryDirectory(prefix="vr-handoff-") as t:
            out = run_gate(HGATE, handoff_spec(Path(t), bare=True))
            self.assertEqual(out.returncode, 1)
            self.assertIn("visual-research-missing", out.stdout)

    def test_cite_without_manifest_fails(self):
        with tempfile.TemporaryDirectory(prefix="vr-handoff-") as t:
            out = run_gate(HGATE, handoff_spec(Path(t), cite=True, bare=True))
            self.assertEqual(out.returncode, 1)
            self.assertIn("visual-ref-no-manifest", out.stdout)

    def test_cite_with_manifest_missing_file_fails(self):
        with tempfile.TemporaryDirectory(prefix="vr-handoff-") as t:
            spec = handoff_spec(Path(t), cite=True)
            manifest(spec, with_file=False)
            out = run_gate(HGATE, spec)
            self.assertEqual(out.returncode, 1)
            self.assertIn("visual-ref-dangling", out.stdout)

    def test_cite_with_manifest_and_file_passes(self):
        with tempfile.TemporaryDirectory(prefix="vr-handoff-") as t:
            spec = handoff_spec(Path(t), cite=True)
            manifest(spec, with_file=True)
            out = run_gate(HGATE, spec)
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)


class VisualWireframeTests(unittest.TestCase):
    def test_clean_spec_without_cites_passes(self):
        with tempfile.TemporaryDirectory(prefix="vr-wf-") as t:
            out = run_gate(WGATE, wireframe_spec(Path(t)))
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
    def test_missing_batch_fails(self):
        with tempfile.TemporaryDirectory(prefix="vr-wf-") as t:
            out = run_gate(WGATE, wireframe_spec(Path(t), bare=True))
            self.assertEqual(out.returncode, 1)
            self.assertIn("visual-research-missing", out.stdout)

    def test_cite_without_manifest_fails(self):
        with tempfile.TemporaryDirectory(prefix="vr-wf-") as t:
            out = run_gate(WGATE, wireframe_spec(Path(t), cite=True, bare=True))
            self.assertEqual(out.returncode, 1)
            self.assertIn("visual-ref-no-manifest", out.stdout)

    def test_cite_with_manifest_and_file_passes(self):
        with tempfile.TemporaryDirectory(prefix="vr-wf-") as t:
            spec = wireframe_spec(Path(t), cite=True)
            manifest(spec, with_file=True)
            out = run_gate(WGATE, spec)
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)


class VisualDesignDirectionTests(unittest.TestCase):
    def test_clean_direction_without_cites_passes(self):
        with tempfile.TemporaryDirectory(prefix="vr-dd-") as t:
            out = run_gate(DGATE, dd_spec(Path(t)))
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
    def test_missing_batch_fails(self):
        with tempfile.TemporaryDirectory(prefix="vr-dd-") as t:
            out = run_gate(DGATE, dd_spec(Path(t), bare=True))
            self.assertEqual(out.returncode, 1)
            self.assertIn("visual-research-missing", out.stdout)

    def test_cite_without_manifest_fails(self):
        with tempfile.TemporaryDirectory(prefix="vr-dd-") as t:
            out = run_gate(DGATE, dd_spec(Path(t), cite=True, bare=True))
            self.assertEqual(out.returncode, 1)
            self.assertIn("visual-ref-no-manifest", out.stdout)

    def test_cite_with_manifest_and_file_passes(self):
        with tempfile.TemporaryDirectory(prefix="vr-dd-") as t:
            spec = dd_spec(Path(t), cite=True)
            manifest(spec, with_file=True)
            out = run_gate(DGATE, spec)
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)


# Builders × gates: every structural test below runs all three stage gates.
SPEC_GATES = (
    (handoff_spec, HGATE, "vr-handoff-"),
    (wireframe_spec, WGATE, "vr-wf-"),
    (dd_spec, DGATE, "vr-dd-"),
)


class VisualStructureTests(unittest.TestCase):
    """Plan §3.5: STYLE-CARD + GROUPING + `informs:` structural gates."""

    def test_analysis_missing_fails_gate(self):
        for build, gate, prefix in SPEC_GATES:
            with tempfile.TemporaryDirectory(prefix=prefix) as t:
                spec = build(Path(t))
                batch = next(
                    b for b in (spec / "references" / "visual-research").glob("b*")
                    if (b / "SELECTION.md").is_file())
                (batch / "ANALYSIS.md").write_text(
                    analysis_md(informs="stage 4 / OB-1 hero",
                                with_cards=False, with_grouping=True),
                    encoding="utf-8")
                out = run_gate(gate, spec)
                self.assertEqual(out.returncode, 1, out.stdout + out.stderr)
                self.assertIn("visual-analysis-missing", out.stdout)
                self.assertNotIn("visual-grouping-missing", out.stdout)
                self.assertNotIn("visual-informs-missing", out.stdout)

    def test_grouping_missing_fails_gate(self):
        for build, gate, prefix in SPEC_GATES:
            with tempfile.TemporaryDirectory(prefix=prefix) as t:
                spec = build(Path(t))
                batch = next(
                    b for b in (spec / "references" / "visual-research").glob("b*")
                    if (b / "SELECTION.md").is_file())
                (batch / "ANALYSIS.md").write_text(
                    analysis_md(informs="stage 4 / OB-1 hero",
                                with_cards=True, with_grouping=False),
                    encoding="utf-8")
                out = run_gate(gate, spec)
                self.assertEqual(out.returncode, 1, out.stdout + out.stderr)
                self.assertIn("visual-grouping-missing", out.stdout)
                self.assertNotIn("visual-analysis-missing", out.stdout)
                self.assertNotIn("visual-informs-missing", out.stdout)

    def test_informs_missing_fails_gate(self):
        for build, gate, prefix in SPEC_GATES:
            with tempfile.TemporaryDirectory(prefix=prefix) as t:
                spec = build(Path(t))
                batch = next(
                    b for b in (spec / "references" / "visual-research").glob("b*")
                    if (b / "SELECTION.md").is_file())
                (batch / "SELECTION.md").write_text(
                    selection_md(informs=""), encoding="utf-8")
                out = run_gate(gate, spec)
                self.assertEqual(out.returncode, 1, out.stdout + out.stderr)
                self.assertIn("visual-informs-missing", out.stdout)
                self.assertNotIn("visual-analysis-missing", out.stdout)
                self.assertNotIn("visual-grouping-missing", out.stdout)

    def test_three_batch_shapes_pass(self):
        for build, gate, prefix in SPEC_GATES:
            with tempfile.TemporaryDirectory(prefix=prefix) as t:
                spec = three_batches(build(Path(t)))
                out = run_gate(gate, spec)
                self.assertEqual(out.returncode, 0, out.stdout + out.stderr)

    def test_contract_names_new_fail_strings(self):
        ref = (CONTENT / "skills" / "project-docs-contract" / "references"
               / "_visual-research.md").read_text(encoding="utf-8")
        for fail in ("visual-analysis-missing", "visual-grouping-missing",
                     "visual-informs-missing"):
            self.assertIn(fail, ref)


class VisualWiringTests(unittest.TestCase):
    def test_reference_ships_and_is_wired(self):
        ref = CONTENT / "skills" / "project-docs-contract" / "references" / "_visual-research.md"
        self.assertTrue(ref.is_file())
        self.assertIn("visual-ref-dangling", ref.read_text(encoding="utf-8"))
        for rel in ("skills/project-docs-design-direction/SKILL.md",
                    "skills/project-docs-feature-screens/SKILL.md",
                    "skills/project-docs-wireframes/SKILL.md"):
            self.assertIn("_visual-research.md", read(rel))

    def test_reference_ships_with_install(self):
        with tempfile.TemporaryDirectory(prefix="installer-") as t:
            Installer(Path(t), ide="agents", backup=False).install()
            self.assertTrue((
                Path(t) / ".agents" / "skills" / "project-docs-contract"
                / "references" / "_visual-research.md"
            ).is_file())


if __name__ == "__main__":
    unittest.main()
