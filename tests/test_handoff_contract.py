"""Stage 3 -> Stage 4 handoff gate — behaviour + doctrine.

The gate exists because a real run (momo) shipped 63 screens that never cited the
approved visual direction, overrode PRD §7.2's navigation model silently, and
inflated `IMMEDIATE` until it meant nothing. Each test below either proves the
gate fires, or proves the template rule that stops the defect from coming back.
"""

import subprocess
import sys
import tempfile
import unittest
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"

# Vietnamese diacritics. These never occur in English text, so their presence in a
# shipped skeleton is unambiguous: the skeleton itself would seed a Vietnamese doc.
VIET = re.compile(r"[ăâđêôơư]|[áàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]", re.I)
GATE = CONTENT / "scripts" / "validate_handoff.py"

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
   - touch target: ≥44pt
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
| The answer | `IMMEDIATE` | it answers the screen's question |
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

# The fixture's checklist is the template's checklist: a fixture that can pass
# with a checklist the template does not define is testing the wrong thing.
TEMPLATE_FS = (CONTENT / "skills" / "project-docs-feature-screens"
               / "references" / "Feature_Screen.md").read_text(encoding="utf-8")

# Doc templates now ship inside their owning skill's references/ folder.
TPLS = {
    "PRD.md": "skills/project-docs-prd/references/PRD.md",
    "Feature_Screen.md": "skills/project-docs-feature-screens/references/Feature_Screen.md",
    "Design_Direction.md": "skills/project-docs-design-direction/references/Design_Direction.md",
}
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

# The master index carries a §6 naming the 6 canonical FS states (WP1) — the
# clean fixtures must include it or fs-state-vocab fires on the clean spec.
INDEX_VOCAB = """\

## §6. Screen States

loading | content | empty | error | offline | permission-denied
"""


def run_gate(spec: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(GATE), str(spec), *extra],
        capture_output=True,
        text=True,
        timeout=30,
    )

def add_batch(root: Path) -> None:
    """Stage-3 visual hook output: every gate spec carries one batch."""
    batch = root / "references" / "visual-research" / "b1-demo"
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


class HandoffGateTests(unittest.TestCase):
    """The gate must pass a clean spec and fire on each defect class."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="handoff-test-"))
        (self.tmp / "feature-screens").mkdir()
        (self.tmp / "Feature_Screen.md").write_text(
            "| FS | Screen |\n|---|---|\n| FS-001 | demo |\n" + INDEX_VOCAB,
            encoding="utf-8")
        (self.tmp / "PRD.md").write_text(
            "### 7.2 Architecture\n- **Navigation**: TabView at root\n", encoding="utf-8"
        )
        (self.tmp / "Design_Direction.md").write_text(
            "## §2. Identity Statement\n\n"
            "### EI Annex\n\n"
            "| EI | Perceptual thesis | Source UC | Realized under VD |\n"
            "|----|-------------------|-----------|-------------------|\n"
            "| `EI-001` | the answer dominates | `UC-001` | `VD-001` |\n",
            encoding="utf-8",
        )
        (self.tmp / "feature-screens" / "01-demo.md").write_text(FS_OK, encoding="utf-8")
        (self.tmp / "feature-screens" / "_function-map.md").write_text(
            FUNCTION_MAP_OK, encoding="utf-8")
        (self.tmp / ".project-docs-state.json").write_text(
            '{"validator_runs": [{"stage": 4, "script": "validate_handoff.py", '
            '"result": "pass", "engine": "test", "run-id": "validate_handoff.py-t1"}]}',
            encoding="utf-8")
        add_batch(self.tmp)

    def tearDown(self):
        import shutil

        shutil.rmtree(self.tmp, ignore_errors=True)

    def write_fs(self, text: str) -> None:
        (self.tmp / "feature-screens" / "01-demo.md").write_text(text, encoding="utf-8")

    def test_clean_spec_passes(self):
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("0 failure(s)", out.stdout)

    def test_stripped_checklist_with_p4_marker_passes(self):
        """P4 strip on approval: the marker line certifies the checklist ran
        clean, so an approved FS file without its §10 block is not a
        dropped-item failure."""
        text = (self.tmp / "feature-screens" / "01-demo.md").read_text(
            encoding="utf-8")
        start = next(i for i, line in enumerate(text.splitlines(keepends=True))
                     if line.startswith("## §10"))
        self.write_fs("".join(text.splitlines(keepends=True)[:start])
                      + "Verified: 2026-10-16 — self-checklist passed, "
                        "stripped on approval\n")
        out = run_gate(self.tmp)
        self.assertNotIn("checklist-item-missing", out.stdout)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)

    def test_stripped_checklist_without_marker_still_fails(self):
        """No marker, no credit: a file that dropped its §10 block is failed
        as before (only the P4 approval marker opens the exemption)."""
        text = (self.tmp / "feature-screens" / "01-demo.md").read_text(
            encoding="utf-8")
        start = next(i for i, line in enumerate(text.splitlines(keepends=True))
                     if line.startswith("## §10"))
        self.write_fs("".join(text.splitlines(keepends=True)[:start]))
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("checklist-item-missing", out.stdout)

    def test_fs_index_missing_offline_fails_vocab(self):
        """WP1 acceptance 4: an index §6 without `offline` fails fs-state-vocab."""
        (self.tmp / "Feature_Screen.md").write_text(
            "| FS | Screen |\n|---|---|\n| FS-001 | demo |\n"
            "\n## §6. Screen States\n\nloading | content | empty | error | "
            "permission-denied\n",
            encoding="utf-8")
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("fs-state-vocab offline", out.stdout)

    def test_fs_vocab_names_the_split_and_the_crosswalk(self):
        """The failure must teach the FS-6/WF-7 split, not just name a word."""
        (self.tmp / "Feature_Screen.md").write_text(
            "| FS | Screen |\n|---|---|\n| FS-001 | demo |\n",
            encoding="utf-8")
        out = run_gate(self.tmp)
        self.assertIn("§6.1", out.stdout)

    def test_latency_budget_is_not_a_motion_token(self):
        """`success state in <500ms` is a performance number in an acceptance
        criterion, not a motion curve. The gate once failed all 16 screens of a
        clean run over this line."""
        self.write_fs(FS_OK.replace(
            "1. Given a, When b, Then c",
            "1. Given a, When b, Then c in <500ms for local ops",
        ))
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 0, out.stdout)
        self.assertNotIn("token-leak", out.stdout)

    def test_real_motion_param_still_fails(self):
        self.write_fs(FS_OK.replace("1. Given a, When b, Then c",
                                    "1. Given a, When b, Then c, spring stiffness 300"))
        self.assertIn("token-leak motion-param (stiffness)", run_gate(self.tmp).stdout)
        self.write_fs(FS_OK.replace("1. Given a, When b, Then c",
                                    "1. Given a, When b, Then c, transition duration 350ms"))
        self.assertIn("token-leak motion-param (350ms)", run_gate(self.tmp).stdout)

    def test_missing_counter_hypothesis_fails(self):
        self.write_fs(re.sub(r"\*\*Counter Hypothesis\*\*.*?(?=\n## §9)", "", FS_OK, flags=re.S))
        self.assertIn("no-counter-hypothesis", run_gate(self.tmp).stdout)

    def test_fabricated_contrast_ratio_fails(self):
        """A ratio stated beside both its hex and its surface can be recomputed —
        so it must be. A real run shipped six of them, all invented."""
        (self.tmp / "Design_Direction.md").write_text(
            (self.tmp / "Design_Direction.md").read_text(encoding="utf-8")
            + "\n| Token | Light | Dark | Measured ratio |\n"
            "|-------|-------|------|----------------|\n"
            "| `ink` | `#1C1B1A` | `#F2EFE9` | `15.9:1` on `#FFFFFF` |\n",
            encoding="utf-8",
        )
        out = run_gate(self.tmp)
        self.assertIn("contrast-claim 15.9:1 on #FFFFFF", out.stdout)
        self.assertIn("17.20", out.stdout)  # the recomputed truth

    def test_correct_contrast_ratio_passes(self):
        (self.tmp / "Design_Direction.md").write_text(
            (self.tmp / "Design_Direction.md").read_text(encoding="utf-8")
            + "\n| Token | Light | Dark | Measured ratio |\n"
            "|-------|-------|------|----------------|\n"
            "| `ink` | `#1C1B1A` | `#F2EFE9` | `17.2:1` on `#FFFFFF` |\n",
            encoding="utf-8",
        )
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 0, out.stdout)

    def test_nontext_contrast_below_floor_fails(self):
        """SC 1.4.11 (U3): a row labelled as a UI component that claims
        under 3:1 fails, even when the claim recomputes honestly."""
        (self.tmp / "Design_Direction.md").write_text(
            (self.tmp / "Design_Direction.md").read_text(encoding="utf-8")
            + "\n| Token | Light | Dark | Measured ratio |\n"
            "|-------|-------|------|----------------|\n"
            "| `icon-border` | `#A0A0A0` | `#A0A0A0` | `2.6:1` on `#FFFFFF` |\n",
            encoding="utf-8",
        )
        out = run_gate(self.tmp)
        self.assertIn("nontext-contrast 2.6:1", out.stdout)

    def test_nontext_contrast_at_floor_passes(self):
        (self.tmp / "Design_Direction.md").write_text(
            (self.tmp / "Design_Direction.md").read_text(encoding="utf-8")
            + "\n| Token | Light | Dark | Measured ratio |\n"
            "|-------|-------|------|----------------|\n"
            "| `icon-border` | `#8A8A8A` | `#8A8A8A` | `3.4:1` on `#FFFFFF` |\n",
            encoding="utf-8",
        )
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 0, out.stdout)
        self.assertNotIn("nontext-contrast", out.stdout)

    def test_unreachable_product_truth_uc_fails(self):
        """A UC dropped at Stage 4 is invisible otherwise: the index that claims
        full coverage is written by hand."""
        (self.tmp / "PRD.md").write_text(
            "## 5. Features\n\n| Group | UC |\n|---|---|\n| Mood | UC-001 to UC-009 |\n"
            "\n## 6. Flows\n\nnothing\n",
            encoding="utf-8",
        )
        self.assertIn("PRD §5 UC-009 unreachable", run_gate(self.tmp).stdout)

    def test_section_copied_across_screens_fails(self):
        """A splash and a paywall cannot share their fields. Identical across
        screens is boilerplate by construction, and it is measurable."""
        (self.tmp / "feature-screens" / "01-demo.md").unlink()
        body = FS_OK
        for i in (1, 2, 3):
            (self.tmp / "feature-screens" / f"0{i}-s.md").write_text(
                body.replace("FS-001", f"FS-00{i}"), encoding="utf-8")
        (self.tmp / "Feature_Screen.md").write_text(
            "| FS | Screen |\n|---|---|\n" + "".join(
                f"| FS-00{i} | s |\n" for i in (1, 2, 3)), encoding="utf-8")
        out = run_gate(self.tmp)
        self.assertIn("spec-wide §4 identical across 3 screens", out.stdout)

    def test_packed_visibility_row_fails(self):
        """One row packing every class into the element cell is not a matrix —
        and it used to slip through, because the gate counted `| IMMEDIATE |`
        cells and found none, so "at most one" was satisfied by zero."""
        packed = ("| Element | Visibility | Rationale |\n"
                  "|---------|------------|-----------|\n"
                  "| IMMEDIATE: a; CONTEXTUAL: b; SECONDARY: c | — | one row |\n")
        self.write_fs(re.sub(r"\| Element \|.*?(?=\n\*\*Counter Hypothesis)", packed,
                             FS_OK, flags=re.S))
        out = run_gate(self.tmp)
        self.assertIn("visibility-matrix-x1", out.stdout)
        self.assertNotIn("immediate-x", out.stdout)  # counted as zero, not as one

    def _four_screens(self, body=None):
        """Four screens + an index that lists them, so only one check can fire."""
        (self.tmp / "feature-screens" / "01-demo.md").unlink()
        for i in (1, 2, 3, 4):
            (self.tmp / "feature-screens" / f"0{i}-s.md").write_text(
                (body or FS_OK).replace("FS-001", f"FS-00{i}"), encoding="utf-8")
        (self.tmp / "Feature_Screen.md").write_text(
            "| FS |\n|---|\n" + "".join(f"| FS-00{i} |\n" for i in (1, 2, 3, 4)),
            encoding="utf-8")

    def test_prd_uc_range_fails(self):
        """A range states IDs exist without naming them: no stage can trace to the
        middle ones, and UC-008 / UC-019 were dropped this way."""
        (self.tmp / "PRD.md").write_text(
            "## 5. Features\n\n| Group | UC |\n|---|---|\n| Mood | UC-001 to UC-009 |\n"
            "\n## 6. Flows\n\nx\n", encoding="utf-8")
        self.assertIn("prd-uc-range 'UC-001 to UC-009'", run_gate(self.tmp).stdout)

    def test_section3_incomplete_fails(self):
        self.write_fs(FS_OK.replace("\n   - safe-area notes: home-indicator clear", ""))
        self.assertIn("section3-incomplete", run_gate(self.tmp).stdout)

    def test_ei_overloaded_fails(self):
        """An EI cited by half the screens is a category, not an anchor."""
        self._four_screens()
        self.assertIn("ei-overloaded EI-001 cited by 4/4 screens", run_gate(self.tmp).stdout)

    def test_inventory_screen_neither_built_nor_deferred_fails(self):
        """Two P0 screens once vanished between PRD §8 and Stage 4."""
        (self.tmp / "PRD.md").write_text(
            "## 8. Screens\n\n| # | Screen |\n|---|---|\n| 1 | Demo |\n| 2 | Widget setup |\n"
            "\n## 9. Business\n\nx\n", encoding="utf-8")
        out = run_gate(self.tmp)
        self.assertIn("PRD §8 #2 has no FS-002 and is not recorded deferred", out.stdout)
        self.assertNotIn("PRD §8 #1", out.stdout)  # FS-001 exists
        (self.tmp / "Feature_Screen.md").write_text(
            "| FS | Screen |\n|---|---|\n| FS-001 | Demo |\n| FS-002 | Widget setup | deferred: P2 |\n",
            encoding="utf-8")
        self.assertNotIn("PRD §8 #2", run_gate(self.tmp).stdout)

    def test_ratio_against_a_named_token_is_still_checked(self):
        """Naming the surface as a token instead of a hex must not dodge the check.
        A run stated seven ratios against `paper-bg` and none were verified."""
        (self.tmp / "Design_Direction.md").write_text(
            "| Token | Light | Dark | Measured ratio |\n"
            "|-------|-------|------|----------------|\n"
            "| `background` (`paper-bg`) | #FFFCF5 | #171512 | — |\n"
            "| `ink` | #1F1B16 | #F5EFE4 | `15.2:1` on `paper-bg` light |\n",
            encoding="utf-8")
        out = run_gate(self.tmp)
        self.assertIn("contrast-claim 15.2:1 on #FFFCF5", out.stdout)
        self.assertIn("16.71", out.stdout)  # the recomputed truth

    def test_monolithic_report_still_carries_direction_findings(self):
        """The layout failure returns early; it must not swallow what was already
        found, which is how seven fabricated ratios stayed invisible."""
        (self.tmp / "feature-screens" / "01-demo.md").unlink()
        (self.tmp / "Feature_Screen.md").write_text("# x\n\n" + FS_OK, encoding="utf-8")
        (self.tmp / "Design_Direction.md").write_text(
            (self.tmp / "Design_Direction.md").read_text(encoding="utf-8")
            + "\n| Token | Light | Dark | Measured ratio |\n|---|---|---|---|\n"
            "| `ink` | `#1C1B1A` | `#F2EFE9` | `15.9:1` on `#FFFFFF` |\n", encoding="utf-8")
        out = run_gate(self.tmp)
        self.assertIn("monolithic Feature_Screen.md", out.stdout)
        self.assertIn("contrast-claim", out.stdout)

    def test_monolithic_feature_screen_fails(self):
        """One file holding every screen inline is a monolithic document: no stage
        can address one screen, and nothing else in the doctrine said so."""
        (self.tmp / "feature-screens" / "01-demo.md").unlink()
        (self.tmp / "Feature_Screen.md").write_text(
            "# MoodTracker — Feature Screens (Step 4)\n\n" + FS_OK, encoding="utf-8")
        out = run_gate(self.tmp)
        self.assertIn("monolithic Feature_Screen.md", out.stdout)

    def test_missing_master_index_fails(self):
        """Stage 5 locates the index by name; a missing one breaks it silently."""
        (self.tmp / "Feature_Screen.md").unlink()
        self.assertIn("no-master-index", run_gate(self.tmp).stdout)

    def test_index_missing_a_screen_fails(self):
        (self.tmp / "Feature_Screen.md").write_text("| FS |\n|---|\n| FS-999 |\n", encoding="utf-8")
        self.assertIn("index-missing-rows FS-001", run_gate(self.tmp).stdout)

    def test_dropped_checklist_item_fails(self):
        """A run deleted the template's gate item from all 26 checklists and
        nothing noticed, because nothing compared them."""
        self.write_fs(FS_OK.replace("The machine handoff gate ran clean", "Gate noted"))
        self.assertIn("checklist-item-missing 'The machine handoff gate ran clean:'",
                      run_gate(self.tmp).stdout)

    def test_unrecorded_gate_run_fails(self):
        (self.tmp / ".project-docs-state.json").write_text(
            '{"validator_runs": null}', encoding="utf-8")
        self.assertIn("gate-not-recorded", run_gate(self.tmp).stdout)
        # Tightened contract: stage-only records no longer count — the gate
        # demands its own script name (plus provenance below).
        (self.tmp / ".project-docs-state.json").write_text(
            '{"validator_runs": [{"stage": 4, "result": "pass"}]}', encoding="utf-8")
        self.assertIn("gate-not-recorded", run_gate(self.tmp).stdout)

    def test_record_without_provenance_fails_incomplete(self):
        """`engine` + `run-id` are mandatory: a hand-written pass without
        provenance fails `record-incomplete`, never counts as a pass."""
        (self.tmp / ".project-docs-state.json").write_text(
            '{"validator_runs": [{"stage": 4, "script": "validate_handoff.py", '
            '"result": "pass"}]}', encoding="utf-8")
        out = run_gate(self.tmp)
        self.assertIn("record-incomplete", out.stdout)
        self.assertEqual(out.returncode, 1)
        (self.tmp / ".project-docs-state.json").write_text(
            '{"validator_runs": [{"stage": 4, "script": "validate_handoff.py", '
            '"result": "pass", "engine": "", "run-id": "x"}]}', encoding="utf-8")
        self.assertIn("record-incomplete", run_gate(self.tmp).stdout)

    def test_missing_state_file_fails_closed(self):
        """No state file means no record: the gate fails closed instead of
        silently skipping gate-not-recorded."""
        (self.tmp / ".project-docs-state.json").unlink()
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("no-state", out.stdout)

    def test_checklist_mention_of_pdr_does_not_satisfy_the_nav_check(self):
        """The template's checklist names `PDR-`, so a whole-body search let every
        screen pass the one check meant to catch a silent navigation override."""
        (self.tmp / "Design_Direction.md").write_text(
            (self.tmp / "Design_Direction.md").read_text(encoding="utf-8")
            + "\n**No tab bar** — rejected.\n", encoding="utf-8")
        self.write_fs(FS_OK.replace("one control", "one control; không có tab bar"))
        self.assertIn("nav-override-without-PDR", run_gate(self.tmp).stdout)

    def test_run_style_screen_file_is_read_not_silently_skipped(self):
        """The gate must read what a run actually writes. It once printed
        "0 failure(s)" because it only matched `# FS-001` + `## §8` +
        `| `IMMEDIATE` |` while the run emitted `# Feature Screen — FS-001`,
        `## 8.` and `| IMMEDIATE |`. A gate blind to its own template's output
        reports a pass that means nothing."""
        run_style = (
            FS_OK.replace("SECONDARY", "IMMEDIATE")
            .replace("§", "")
            .replace("`IMMEDIATE`", "IMMEDIATE")
            .replace("`UC-001` + `EI-001`", "`UC-001`")
        )
        self.write_fs(run_style)
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1, out.stdout)
        self.assertIn("no-EI-trace", out.stdout)
        self.assertIn("immediate-x2", out.stdout)

    def test_no_screen_files_is_a_failure_not_a_pass(self):
        """An empty set is not evidence — a spec the gate cannot read must not pass."""
        self.write_fs("")
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("refusing to report a pass", out.stdout)

    def test_missing_ei_trace_fails(self):
        self.write_fs(FS_OK.replace("`UC-001` + `EI-001`", "`UC-001`"))
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("no-EI-trace", out.stdout)

    def test_ei_not_in_annex_fails(self):
        self.write_fs(FS_OK.replace("EI-001", "EI-007"))
        self.assertIn("EI-undefined EI-007", run_gate(self.tmp).stdout)

    def test_two_immediate_fails(self):
        self.write_fs(FS_OK.replace("| Secondary link | `SECONDARY` |", "| B | `IMMEDIATE` |"))
        self.assertIn("immediate-x2", run_gate(self.tmp).stdout)

    def test_token_leak_fails(self):
        self.write_fs(FS_OK.replace("one control", "one control, `#5B4BD6`"))
        self.assertIn("token-leak hex-colour", run_gate(self.tmp).stdout)

    def test_forward_read_fails_unless_backfill_allowed(self):
        self.write_fs(FS_OK.replace("`UC-001` + `EI-001`", "`UC-001` + `EI-001`, see WF-013"))
        self.assertIn("forward-read WF-013", run_gate(self.tmp).stdout)
        self.assertNotIn("forward-read", run_gate(self.tmp, "--allow-backfill").stdout)

    def test_forward_read_failure_names_the_backfill_flag(self):
        """Post-Step-5 re-runs hit legal back-filled WF cites. The failure must
        teach `--allow-backfill` at the point of failure, or agents conclude
        the docs are broken and start deleting legal trace."""
        self.write_fs(FS_OK.replace("`UC-001` + `EI-001`", "`UC-001` + `EI-001`, see WF-013"))
        out = run_gate(self.tmp).stdout
        self.assertIn("forward-read WF-013", out)
        self.assertIn("--allow-backfill", out)

    def test_fr_forward_read_still_banned_at_stage4(self):
        """Wireframes moved to Stage 5 but FR (now Stage 6) is still future at
        Stage 4: an FR cite must fail the bare gate, proving the reorder did
        not loosen the forward-read ban into a no-op."""
        self.write_fs(FS_OK.replace("`UC-001` + `EI-001`", "`UC-001` + `EI-001`, see FR-031"))
        self.assertIn("forward-read FR-031", run_gate(self.tmp).stdout)

    def test_nav_override_without_pdr_fails(self):
        (self.tmp / "Design_Direction.md").write_text(
            (self.tmp / "Design_Direction.md").read_text(encoding="utf-8")
            + "\n**No tab bar** — the tab-bar pattern is rejected.\n",
            encoding="utf-8",
        )
        self.write_fs(FS_OK.replace("one control", "one control; không có tab bar"))
        self.assertIn("nav-override-without-PDR", run_gate(self.tmp).stdout)
        self.write_fs(FS_OK.replace("one control", "one control; không có tab bar (PDR-01)"))
        self.assertEqual(run_gate(self.tmp).returncode, 0)

    def test_acceptance_out_of_bound_fails(self):
        self.write_fs(
            FS_OK.replace(
                "## §10. Checklist",
                "4. Given a, When b, Then c\n5. Given a, When b, Then c\n"
                "6. Given a, When b, Then c\n7. Given a, When b, Then c\n\n## §10. Checklist",
            )
        )
        self.assertIn("acceptance-x7", run_gate(self.tmp).stdout)

    def test_screen_inflation_fails(self):
        """U4: one action + push-only entry from another screen + an overlay
        kind declared in the entry = an overlay/state, not a screen."""
        self.write_fs(FS_OK.replace(
            "**Entry points**: tab Demo",
            "**Entry points**: pushed as bottom-sheet from FS-002 (sheetId 7)",
        ))
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("screen-inflation", out.stdout)
        self.assertIn("FS-002", out.stdout)

    def test_legitimate_detail_screen_passes(self):
        """U4 negative control: a read-only detail screen with one action
        pushed from its parent is a screen — no overlay kind, no fail."""
        self.write_fs(FS_OK.replace(
            "**Entry points**: tab Demo",
            "**Entry points**: pushed from FS-002 on Share tap",
        ))
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertNotIn("screen-inflation", out.stdout)

    def test_independent_screen_passes(self):
        """U4: two independent actions = a screen, whatever the entry says."""
        self.write_fs(FS_OK.replace(
            "| Save | tap | mood picked | spinner | toast | err_mood → retry | `F-001` |",
            "| Save | tap | mood picked | spinner | toast | err_mood → retry | `F-001` |\n"
            "| Delete | tap | mood picked | confirm | spinner | toast | `F-001` |",
        ))
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertNotIn("screen-inflation", out.stdout)

    def test_thin_rationale_fails(self):
        """§8 Rationale must name value, never taste: under five words with
        no value word is a bare assertion, not evidence."""
        self.write_fs(FS_OK.replace(
            "stays quiet so the decision stays clear",
            "looks clean",
        ))
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("rationale-thin", out.stdout)

    def test_commodity_gate_may_use_single_section(self):
        """A sub-second auto-advance entry gate is a route table, not a CRUD
        screen: one §3 section without safe-area notes still passes."""
        slim = FS_OK.replace("- **Necessity**: focus-task", "- **Necessity**: entry-point")
        slim = slim.replace(
            "## §3. Sections + Components\n\n1. **Main** — one control.\n"
            "   - touch target: ≥44pt\n"
            "   - safe-area notes: home-indicator clear\n",
            "## §3. Sections + Components\n\n1. **Gate** — status only.\n"
            "   - touch target: exception — auto-advance, no control\n",
        )
        slim = slim.replace(
            "| Save | tap | mood picked | spinner | toast | err_mood → retry | `F-001` |",
            "| Pass gate | process start completes | always | check runs | arrival | err → retry | `F-001` |",
        )
        self.write_fs(slim)
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)

    def test_narrative_without_proof_fails(self):
        """Entry-point + no inputs + user-advance means the screen persuades:
        no value-proof row is decoration, not a screen."""
        narrative = FS_OK.replace("- **Necessity**: focus-task", "- **Necessity**: entry-point")
        narrative = narrative.replace(
            "## §4. Fields (typed)\n\n| Field | Type | Required? | Validation | Error key |\n"
            "|-------|------|-----------|------------|-----------|\n"
            "| mood | enum | yes | 1-5 | err_mood |",
            "## §4. Fields (typed)\n\nn/a — this screen captures no input.",
        )
        narrative = narrative.replace(
            "| Save | tap | mood picked | spinner | toast | err_mood → retry | `F-001` |",
            "| Continue | tap | always | instant | arrival | none | `F-001` |",
        )
        self.write_fs(narrative)
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("narrative-without-proof", out.stdout)

    def test_onboarding_inputs_without_defaults_fail(self):
        """Onboarding §4 rows must state Required? + default; §5/§9 must
        state skip behavior. Scoped to onboarding files only."""
        (self.tmp / "feature-screens" / "01-demo.md").unlink()
        (self.tmp / "Feature_Screen.md").write_text(
            "| FS | Screen |\n|---|---|\n| FS-002 | onboarding demo |\n" + INDEX_VOCAB,
            encoding="utf-8")
        (self.tmp / "feature-screens" / "02-onboarding-demo.md").write_text(
            FS_OK.replace("FS-001", "FS-002"), encoding="utf-8")
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("personalization-without-default", out.stdout)



class HandoffFunctionMapTests(unittest.TestCase):
    """Step-4 functions: every §5 action cites one F, every F has a screen."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="handoff-function-test-"))
        (self.tmp / "feature-screens").mkdir()
        (self.tmp / "Feature_Screen.md").write_text(
            "| FS | Screen |\n|---|---|\n| FS-001 | demo |\n" + INDEX_VOCAB,
            encoding="utf-8")
        (self.tmp / "PRD.md").write_text(
            "### 7.2 Architecture\n- **Navigation**: TabView at root\n", encoding="utf-8"
        )
        (self.tmp / "Design_Direction.md").write_text(
            "## §2. Identity Statement\n\n"
            "### EI Annex\n\n"
            "| EI | Perceptual thesis | Source UC | Realized under VD |\n"
            "|----|-------------------|-----------|-------------------|\n"
            "| `EI-001` | the answer dominates | `UC-001` | `VD-001` |\n",
            encoding="utf-8",
        )
        (self.tmp / "feature-screens" / "01-demo.md").write_text(FS_OK, encoding="utf-8")
        (self.tmp / "feature-screens" / "_function-map.md").write_text(
            FUNCTION_MAP_OK, encoding="utf-8")
        (self.tmp / ".project-docs-state.json").write_text(
            '{"validator_runs": [{"stage": 4, "script": "validate_handoff.py", '
            '"result": "pass", "engine": "test", "run-id": "validate_handoff.py-t2"}]}',
            encoding="utf-8")
        add_batch(self.tmp)

    def tearDown(self):
        import shutil

        shutil.rmtree(self.tmp, ignore_errors=True)

    def write_fs(self, text: str) -> None:
        (self.tmp / "feature-screens" / "01-demo.md").write_text(text, encoding="utf-8")

    def test_valid_function_map_passes_with_legacy_checks(self):
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("0 failure(s)", out.stdout)

    def test_action_without_function_cite_fails(self):
        self.write_fs(FS_OK.replace(" | `F-001` |", " | - |"))
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("unmapped-function-action", out.stdout)

    def test_orphan_function_fails(self):
        (self.tmp / "feature-screens" / "_function-map.md").write_text(
            FUNCTION_MAP_OK.replace("| FS-001 |", "|  |"), encoding="utf-8")
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("orphan-function F-001", out.stdout)

    def test_missing_necessity_fails(self):
        self.write_fs(FS_OK.replace("- **Necessity**: focus-task\n", ""))
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("missing-necessity", out.stdout)

    def test_missing_function_map_fails(self):
        (self.tmp / "feature-screens" / "_function-map.md").unlink()
        out = run_gate(self.tmp)
        self.assertEqual(out.returncode, 1)
        self.assertIn("no-function-map", out.stdout)


class HandoffContractTests(unittest.TestCase):
    """The shipped rules the gate depends on must stay in the templates."""

    def read(self, rel: str) -> str:
        return (CONTENT / rel).read_text(encoding="utf-8")

    def test_doc_templates_are_english(self):
        """The skeleton must be English or the produced doc inherits Vietnamese —
        the shared boilerplate line shipped inside 17 templates did exactly that.
        Doc templates now live in `skills/project-docs-*/references/` (the four
        execution templates stay under `doc-templates/`)."""
        roots = [CONTENT / "doc-templates"]
        roots += sorted((CONTENT / "skills").glob("project-docs-*/references"))
        # Doc templates are the files copied into a project. Skill how-to docs
        # that also live under references/ (e.g. concept-sprint.md) are not
        # copied and are excluded.
        files = [f for root in roots for f in root.rglob("*.md")
                 if f.name != "concept-sprint.md"]
        for f in sorted(files):
            bad = [
                f"{f.name}:{i} {line.strip()[:60]}"
                for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1)
                if VIET.search(line)
            ]
            self.assertEqual([], bad, f"Vietnamese left in a doc template: {bad}")

    def test_contract_requires_english_artifacts(self):
        contract = self.read("skills/project-docs-contract/SKILL.md")
        self.assertIn("**English only**", contract)
        self.assertIn("quoted user-facing copy", contract)  # the UI-copy carve-out
        self.assertIn("English only", self.read("skills/ios-project-docs/SKILL.md"))
        for tpl in ("PRD.md", "Feature_Screen.md"):
            self.assertIn("Written in English", self.read(TPLS[tpl]))

    def test_placeholder_family_is_banned_not_just_tbd(self):
        """Templates are written in `[..]`; the checklist only banned TBD/TODO, so a
        run replaced `[..]` with boilerplate and ticked "no placeholders" anyway."""
        self.assertIn("bracket-placeholder family", self.read("skills/project-docs-contract/SKILL.md"))
        for tpl in ("Feature_Screen.md", "Design_Direction.md"):
            self.assertIn("still a placeholder", self.read(TPLS[tpl]))

    def test_exact_file_names_are_a_rule(self):
        contract = self.read("skills/project-docs-contract/SKILL.md")
        self.assertIn("**Exact file names**", contract)
        self.assertIn("`Feature_Screen.md`", contract)

    def test_gate_is_wired_into_the_workflow_step_table(self):
        """The gate only existed in the wireframes skill; the per-step validation
        table the driver reads did not name it, so it might never run."""
        self.assertIn("validate_handoff.py", self.read("skills/project-docs-workflow/SKILL.md"))
        self.assertIn("validate_handoff.py", self.read("skills/project-docs-feature-screens/references/Feature_Screen.md"))

    def test_feature_screen_teaches_per_screen_specificity(self):
        """The four sections a run copies are the four that must differ."""
        fs = self.read("skills/project-docs-feature-screens/references/Feature_Screen.md")
        self.assertIn("Per-screen specificity", fs)
        self.assertIn("one row per element", fs)
        self.assertIn("Fields are THIS screen's inputs", fs)
        self.assertIn("Per-screen specificity is the whole point",
                      self.read("skills/ios-project-docs/SKILL.md"))

    def test_fs_is_a_first_class_id(self):
        """FS-XXX was used everywhere and defined nowhere: no row in the scheme, no
        place in the chain, nobody said who allocates it."""
        c = self.read("skills/project-docs-contract/SKILL.md")
        self.assertIn("| **FS-** | **Feature Screen**", c)
        self.assertIn("FS-005  (feature-screens/)", c)          # in the chain diagram
        self.assertIn("numbered in PRD §8 inventory order", c)
        self.assertIn("Cardinality (the bridge rules)", c)

    def test_feature_screens_is_not_part_of_the_slug_alignment(self):
        """Stage 4 is per-screen, Stages 5-8 are per-domain — they cannot align 1:1,
        and listing feature-screens there made the rule self-contradictory."""
        c = self.read("skills/project-docs-contract/SKILL.md")
        self.assertIn("`feature-screens/` is **per screen**", c)
        self.assertIn("deliberately not part of this alignment", c)
        rule = next(l for l in c.splitlines() if l.startswith("10. **Slug 1:1 alignment**"))
        self.assertNotIn("feature-screens/", rule)

    def test_ei_thesis_must_be_screen_agnostic(self):
        self.assertIn("An EI thesis must be screen-agnostic",
                      self.read("skills/project-docs-contract/SKILL.md"))
        self.assertIn("The thesis is a perceptual rule, not a screen description",
                      self.read("skills/project-docs-design-direction/references/Design_Direction.md"))

    def test_fs_names_its_prd_feature_group(self):
        fs = self.read("skills/project-docs-feature-screens/references/Feature_Screen.md")
        self.assertIn("**PRD feature group**", fs)
        self.assertIn("names the PRD §5 feature group this screen belongs to", fs)

    def test_stage4_layout_is_taught_everywhere_it_is_enforced(self):
        """The gate required `feature-screens/` and no doctrine file named it, so a
        run wrote one monolithic Feature_Screen.md — a fair reading of the docs."""
        self.assertIn("feature-screens/FS-NNN-[slug].md",
                      self.read("skills/project-docs-contract/SKILL.md"))
        self.assertIn("feature-screens/FS-NNN-[slug].md",
                      self.read("skills/ios-project-docs/SKILL.md"))
        self.assertIn("feature-screens/FS-NNN-[slug].md",
                      self.read("skills/project-docs-feature-screens/references/Feature_Screen.md"))
        self.assertIn("master index", self.read("skills/ios-project-docs/SKILL.md"))

    def test_stage4_teaches_ei_must_match_its_thesis(self):
        fs = self.read("skills/project-docs-feature-screens/references/Feature_Screen.md")
        self.assertIn("Cite the EI whose thesis describes THIS screen", fs)
        self.assertIn("Every §3 section carries both `touch target` and `safe-area notes`", fs)

    def test_product_truth_must_list_u_cs_not_a_range(self):
        """A range hides ten IDs behind two: no stage can trace to the middle ones,
        and the gate can only check the endpoints."""
        prd = self.read("skills/project-docs-prd/references/PRD.md")
        self.assertIn("never a range", prd)
        self.assertNotIn("[UC-XXX range]", prd)

    def test_feature_screen_requires_counter_hypothesis(self):
        fs = self.read("skills/project-docs-feature-screens/references/Feature_Screen.md")
        self.assertIn("**Counter Hypothesis**", fs)
        self.assertIn("Non-Negotiable Rule 16", fs)

    def test_feature_screen_owns_the_visibility_matrix(self):
        fs = self.read("skills/project-docs-feature-screens/references/Feature_Screen.md")
        self.assertIn("**Stage 4 owns this matrix**", fs)
        self.assertIn("at most one `IMMEDIATE`", fs)
        self.assertNotIn("inherited from `wireframes/", fs)  # no forward read

    def test_feature_screen_cites_ei_and_owns_its_numbers_honestly(self):
        fs = self.read("skills/project-docs-feature-screens/references/Feature_Screen.md")
        self.assertIn("`EI-XXX`", fs)
        # The baseline ergonomics numbers stay (the command-skill QC owns them) —
        # what must not survive is attributing them to Stage 3.
        self.assertIn("baseline numbers are owned by", fs)
        self.assertIn("never re-attribute them to `Design_Direction.md`", fs)
        for needle in ("≥44pt", "thumb zone", "390pt"):
            self.assertIn(needle, fs)

    def test_feature_screen_blocks_a_silent_navigation_override(self):
        fs = self.read("skills/project-docs-feature-screens/references/Feature_Screen.md")
        self.assertIn("No silent override of PRD §7", fs)

    def test_design_direction_allocates_ei(self):
        dd = self.read("skills/project-docs-design-direction/references/Design_Direction.md")
        self.assertIn("EI Annex", dd)
        self.assertIn("only place `EI-XXX` is allocated", dd)

    def test_design_direction_has_no_per_wf_forward_read(self):
        dd = self.read("skills/project-docs-design-direction/references/Design_Direction.md")
        self.assertNotIn("linked per-WF specs", dd)
        self.assertIn("single container of record", dd)

    def test_contract_declares_ei_a_real_allocated_id(self):
        contract = self.read("skills/project-docs-contract/SKILL.md")
        self.assertIn("is a real allocated ID, produced at Stage 3", contract)
        self.assertIn("No stage other than Stage 3 allocates `EI-XXX`", contract)
        self.assertNotIn("no gate allocates EI IDs", contract)
        self.assertIn("PRD §7 model   >  creative hypothesis", contract)

    def test_command_skill_agrees_ei_is_allocated(self):
        command = self.read("skills/ios-project-docs/SKILL.md")
        self.assertIn("EI-XXX: only `project-docs-design-direction`", command)
        self.assertNotIn("EI is vocabulary-only", command)

    def test_prd_template_fixes_the_navigation_model(self):
        prd = self.read("skills/project-docs-prd/references/PRD.md")
        self.assertNotIn("[NavigationStack/TabView]", prd)

    def test_design_direction_skill_citation_rule_and_nav_loopback(self):
        skill = self.read("skills/project-docs-design-direction/SKILL.md")
        self.assertIn("never by relative path", skill)
        self.assertIn("allocate `EI-XXX`", skill)
        self.assertIn("navigation model", skill)

    def test_feature_screens_skill_runs_the_gate(self):
        fs = self.read("skills/project-docs-feature-screens/SKILL.md")
        self.assertIn("validate_handoff.py", fs)
        self.assertIn("validator_runs", fs)
        wf = self.read("skills/project-docs-wireframes/SKILL.md")
        self.assertNotIn("validate_handoff.py", wf)

    def test_handoff_gate_template_ships_in_the_skill(self):
        """The gate reads Feature_Screen.md by path at runtime and is fail-closed
        if it is missing — pin its new home so a template move can never silently
        disable the checklist-item check."""
        template = (CONTENT / "skills" / "project-docs-feature-screens"
                    / "references" / "Feature_Screen.md")
        self.assertTrue(template.exists())
        gate = (CONTENT / "scripts" / "validate_handoff.py").read_text(encoding="utf-8")
        self.assertIn("project-docs-feature-screens", gate)
        self.assertIn("template-not-found", gate)


if __name__ == "__main__":
    unittest.main()


class ShippedReferenceIntegrityTests(unittest.TestCase):
    """Every path a shipped skill or template names must actually exist.

    AGENTS.md: "anything unused must not be mentioned (no dead references to
    skills/files/commands)". A dead reference is invisible until a run reaches
    it — which is how `ui-design/_visual-direction-contract.md` survived after
    the contract moved into `Design_Direction.md` §5, and how `addendum §7`
    survived with no addendum file anywhere.
    """

    PATHS = re.compile(r"`(?:\{\{IDE_CONFIG_DIR\}\})?((?:skills|doc-templates|scripts|guides|shared|hooks)/[A-Za-z0-9_./-]+\.md)`")

    def test_every_named_shipped_path_exists(self):
        missing = []
        for f in sorted(CONTENT.rglob("*.md")):
            for rel in self.PATHS.findall(f.read_text(encoding="utf-8")):
                if not (CONTENT / rel).exists():
                    missing.append(f"{f.relative_to(CONTENT)} → {rel}")
        self.assertEqual([], missing, "dead reference(s) to a file that is not shipped")

    def test_visual_direction_contract_lives_in_design_direction(self):
        dd = (CONTENT / "skills/project-docs-design-direction/references/Design_Direction.md").read_text(encoding="utf-8")
        self.assertIn("all 12 sections", dd)
        for section in ("Shape", "Surface", "Imagery", "Iconography",
                        "Component registry", "First Glance Preservation"):
            self.assertIn(section, dd, f"§5 lost the {section} block")
        self.assertFalse((CONTENT / "doc-templates/ui-design").exists())
