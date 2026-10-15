"""Per-domain wireframe template contract (task 039, WP4).

`skills/project-docs-wireframes/references/_domain-template.md` packages the Wave-1 §G
canonical block for authors. Two things must hold: the 15 labels stay
character-identical to the skill's §5.4 list (or files written from the
template fail the gate), and the `_` prefix keeps the template itself out
of the gate's `[0-9]*-*.md` domain glob.
"""

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
TEMPLATE = CONTENT / "skills" / "project-docs-wireframes" / "references" / "_domain-template.md"
SKILL = CONTENT / "skills" / "project-docs-wireframes" / "SKILL.md"
GATE = CONTENT / "scripts" / "validate_wireframe.py"
STATE5 = (
    '{"validator_runs":[{"stage":5,"script":"validate_wireframe.py",'
    '"result":"pass","engine":"test","run-id":"validate_wireframe.py-t1"}]}'
)


def run_gate(spec: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(GATE), str(spec), *extra],
        capture_output=True,
        text=True,
        timeout=30,
    )


def backtick_labels(lines: list[str]) -> list[str]:
    return [m.group(1) for line in lines
            if (m := re.search(r"`([^`]+:)`", line))]


class DomainTemplateTests(unittest.TestCase):
    def test_g_labels_match_skill_canonically(self):
        """The template's §G labels must equal the skill §5.4 list label by
        label — a one-character drift fails files written from it."""
        skill = SKILL.read_text(encoding="utf-8")
        s54 = skill.split("#### 5.4", 1)[1].split("#### 5.5", 1)[0]
        skill_labels = backtick_labels(s54.splitlines())
        g_body = TEMPLATE.read_text(encoding="utf-8").split(
            "## §G. Approved Wireframes", 1)[1]
        template_labels = backtick_labels(g_body.splitlines())
        self.assertEqual(15, len(skill_labels))
        self.assertEqual(skill_labels, template_labels)

    def test_filled_copy_passes_wireframe_gate(self):
        """Copy the template, fill the slots with real IDs, run the gate."""
        tmp = Path(tempfile.mkdtemp(prefix="domain-template-test-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        (tmp / "wireframes").mkdir(parents=True)
        (tmp / "feature-screens").mkdir(parents=True)
        filled = (TEMPLATE.read_text(encoding="utf-8")
                  .replace("<domain-slug>", "demo")
                  .replace("WF-XXX", "WF-001")
                  .replace("UC-XXX", "UC-001")
                  .replace("EI-XXX", "EI-001")
                  .replace("FS-XXX", "FS-001")
                  .replace("[token-name from `Design_Direction.md` §5 VD Annex]",
                           "demo-tokens")
                  .replace("[..]", "filled"))
        (tmp / "wireframes" / "01-demo.md").write_text(
            filled, encoding="utf-8")
        (tmp / "Wireframes.md").write_text(
            "# Demo — Wireframes\n\n## §3. Screen Inventory Summary\n\n"
            "| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain "
            "| Owner FS-XXX | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |\n"
            "|------------------|-------------|-----------|---------|--------|----------|"
            "----------|----------|-------------|----------------|\n"
            "| WF-001 | Login | Action | Medium | 01-demo | FS-001 | UC-001 "
            "| EI-001 | F-001 | (deferred to Stage 6) |\n",
            encoding="utf-8",
        )
        (tmp / "feature-screens" / "FS-001-login.md").write_text(
            "# FS-001 Login\n\n## §1. Identity + Trace\n\n"
            "- **Trace**: `UC-001` + `EI-001`. WF-001.\n\n## §2. Entry / Exit\n",
            encoding="utf-8",
        )
        (tmp / "feature-screens" / "_function-map.md").write_text(
            "| F-ID | Name | UCs | Screen |\n"
            "| F-001 | Log in | UC-001 | FS-001 |\n",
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
        (tmp / ".project-docs-state.json").write_text(STATE5, encoding="utf-8")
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
        proc = run_gate(tmp)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_template_alone_is_not_a_domain_file(self):
        """`wireframes/` holding only `_domain-template.md` still reports
        `no-domain-files` — the `_` prefix is not a domain file."""
        tmp = Path(tempfile.mkdtemp(prefix="domain-template-test-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        (tmp / "wireframes").mkdir(parents=True)
        (tmp / "feature-screens").mkdir(parents=True)
        shutil.copy(TEMPLATE, tmp / "wireframes" / "_domain-template.md")
        (tmp / "Wireframes.md").write_text(
            "# Demo — Wireframes\n\n## §3. Screen Inventory Summary\n\n"
            "| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain "
            "| Owner FS-XXX | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |\n"
            "|------------------|-------------|-----------|---------|--------|----------|"
            "----------|----------|-------------|----------------|\n"
            "| WF-001 | Login | Action | Medium | 01-demo | FS-001 | UC-001 "
            "| EI-001 | F-001 | (deferred to Stage 6) |\n",
            encoding="utf-8",
        )
        (tmp / ".project-docs-state.json").write_text(STATE5, encoding="utf-8")
        proc = run_gate(tmp)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("no-domain-files", proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
