"""Stage-5 wireframe gate contract (hardened, task 023).

`validate_wireframe.py` must exist, ship with installs, be invoked by the
wireframe workflow, and catch every failure mode it lists: uncovered FS
screens (minus deferred), WF rows pointing at no FS file, shared FS ids or
names, duplicated/gapped WF numbering, missing or dangling Source UC /
Source EI / Owner F-XXX / Owner FS-XXX cites, F cites bound to another
screen, premature FR cites (column and bodies), empty or heading-only
domain files, missing state coverage, a missing back-fill, a missing
state file, and a missing stage-5 gate record.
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
| WF-001 | Splash | Consumption | Light | (system) | FS-001 | — | — | — | — |
| WF-002 | Login | Action | Medium | 01-demo | FS-002 | UC-001 | EI-001 | F-001 | {fr_cell} |
"""

MASTER = """\
# Demo — Wireframes

## §3. Screen Inventory Summary

| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner FS-XXX | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |
|------------------|-------------|-----------|---------|--------|----------|----------|----------|-------------|----------------|
{rows}
"""

# The §G required-output block every domain fixture carries (WP2). Item 10's
# line is the ONLY line naming a state word ("Empty") — state-absence
# fixtures strip exactly that line so the absence under test is not masked.
G_BLOCK = """\
Screen value sentence: logging in returns users to their work.
Primary meaning and action: identify and authenticate.
Minimum evidence visible now: brand mark and one form.
Supporting and deferred information: SSO deferred to a second screen.
Dominant information carrier: the form.
Grouping map and relationship type: single group, sequential relationship.
Container inventory with justification: one card, it bounds the form.
Open-space role: breathing room around the card.
Overload / long-content strategy: scroll.
Empty-state value and next action: first run shows hints.
Visual Hierarchy #1 → #4 (eye-priority order): title, form, CTA, help.
Content Zones Map (A/B/C/D): A title, B form, C help, D legal.
ASCII layout with component references: [Component:btnPrimary §3.1] under the form.
Component list citing _common-components.md §3.1: inputs and buttons.
Layout variants (≥1 for Medium/Dense): stacked narrow variant.
"""

G_THIN = G_BLOCK.replace(
    "Empty-state value and next action: first run shows hints.\n", "")

DOMAIN = """\
# 01 — Demo

## §A. Domain + Sources
Source UC-001, EI-001, F-001.

## §B. Composition
The one composition for Login.

## §C. Composition Check
Checked.

## §D. Interaction Walkthrough
State sequences with touch targets.

## §E. State Matrix
First Visit, Returning, Error, Loading, Empty, Success, Disabled.

## §F. UX Direction Gate
Approved.
## §G. Approved Wireframes
""" + G_BLOCK + """WF-001, WF-002.
"""

# D4: a commodity screen keeps every required output (all §A–§G headings, the
# §G labels, the 7 states, its touch targets) at much less depth.
DOMAIN_COMMODITY = """\
# 01 — Demo

## §A. Domain + Sources
Tier: commodity. Demo scope. cite native: UIAlertController permission interstitial. Source UC-001, EI-001, F-001.

## §B. Composition
One system alert, two actions.

## §C. Composition Check & UX Direction Gate
Checked; Approve — Hick's law (two actions, one decision).

## §D. Interaction Walkthrough
Present → choose → dismiss; source picker beside the copy; touch targets 44pt.

## §E. Verification Notes
Remove 30%: the copy stays. Power User: no repeat path.

## §F. UX Direction Gate
Decision recorded in §C.

## §G. Approved Wireframes
""" + G_BLOCK + """States: First Visit / Returning / Error / Loading / Empty / Success / Disabled.
WF-001, WF-002.
"""

FS1 = """\
# FS-001 Splash

## §1. Identity + Trace

- **ID**: `FS-001`
- **Trace**: `UC-001` + `EI-001`. WF-001.

## §2. Entry / Exit
"""

FS2 = """\
# FS-002 Login

## §1. Identity + Trace

- **ID**: `FS-002`
- **Trace**: `UC-001` + `EI-001`. WF-002.

## §2. Entry / Exit
"""

STATE5 = (
    '{"validator_runs":[{"stage":5,"script":"validate_wireframe.py",'
    '"result":"pass","engine":"test","run-id":"validate_wireframe.py-t1"}]}'
)

# DD §5 Style lock block (D1): every asset prompt opens with this text verbatim.
STYLE_LOCK = (
    "Flat vector spot illustration, restrained duotone; warm paper #F5EFE4; "
    "muted clay #C4744E and sage #8AA08A fills; uniform flat solid fills, "
    "crisp vector edges, single flat plane"
)

DD_TEXT = (
    "# Design Direction\n"
    "`EI-001` realizes calm under `VD-001`.\n\n"
    "## §5. Visual Design\n"
    "Imagery type: illustration. Crop: aspect ∈ {3:4, 4:3, 16:9, 9:16, 1:1}, "
    "focal point centred, safe area 8%. App background tone #F5EFE4.\n\n"
    "**Style lock block**\n\n"
    "```text\n" + STYLE_LOCK + "\n```\n"
)


def minimal_spec(tmp: Path, *, broken: str = "") -> Path:
    """Build a tiny spec dir. `broken` selects one failure to inject."""
    (tmp / "wireframes").mkdir(parents=True)
    (tmp / "feature-screens").mkdir(parents=True)
    (tmp / "wireframes" / "01-demo.md").write_text(DOMAIN, encoding="utf-8")
    (tmp / "feature-screens" / "FS-001-splash.md").write_text(
        FS1, encoding="utf-8"
    )
    (tmp / "feature-screens" / "FS-002-login.md").write_text(
        FS2, encoding="utf-8"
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
    (tmp / "Design_Direction.md").write_text(DD_TEXT, encoding="utf-8")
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
    rows = WF_ROWS.format(fr_cell="(deferred to Stage 6)")
    if broken == "uncovered":
        (tmp / "feature-screens" / "FS-003-orphan.md").write_text(
            "# FS-003 Orphan\n\n## §1. Identity + Trace\n\nNone yet.\n",
            encoding="utf-8",
        )
    elif broken == "not-in-fs":
        rows = rows.replace("FS-002 | UC-001", "FS-009 | UC-001")
    elif broken == "duplicate":
        rows += ("| WF-002 | Login | Action | Medium | 01-demo | FS-002 "
                 "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |\n")
    elif broken == "gap":
        rows = rows.replace("| WF-002 |", "| WF-003 |")
    elif broken == "no-source-uc":
        rows = rows.replace("| UC-001 | EI-001 |", "| — | EI-001 |")
    elif broken == "no-source-ei":
        rows = rows.replace("| UC-001 | EI-001 |", "| UC-001 | — |")
    elif broken == "no-owner-f":
        rows = rows.replace("| EI-001 | F-001 |", "| EI-001 | — |")
    elif broken == "no-owner-fs":
        rows = rows.replace("| FS-002 | UC-001 |", "| — | UC-001 |")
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


ASSET_HDR = "## AST-001 — Login hero\n"
ASSET_PROMPT = (
    "prompt:\n" + STYLE_LOCK + "\n"
    "seven rounded-square tiles stacked in one row, clearly separate raised\n"
    "objects with visible edge shadows; static; horizontal 16:9 framing\n"
)
ASSET_NEGATIVE = "negative:\ntext, letters, logo, watermark\n"
ASSET_PLACEMENT = "placement: aspect-lock 300×169, file 900×507 (16:9)\n"

ASSET_ROW = (
    "placed-on: WF-002 §C hero\n"
    "screen: FS-002\n"
    "role: evidence\n"
    "aspect: 16:9\n"
    + ASSET_PLACEMENT +
    "blend: tone-match #F5EFE4\n"
    "\n"
    + ASSET_PROMPT +
    "\n"
    + ASSET_NEGATIVE +
    "\n"
    "style source: Design_Direction.md §5 imagery\n"
    "alt: Illustration of a login hero\n"
    "variants: light, dark\n"
    "delivery: SVG\n"
    "status: planned\n"
)

ASSET_ROW_APPWIDE = (
    "placed-on: app-wide\n"
    "screen: —\n"
    "role: illustration\n"
    "aspect: 16:9\n"
    "placement: aspect-lock 300×169, file 900×507 (16:9)\n"
    "blend: tone-match #F5EFE4\n"
    "\n"
    "prompt:\n" + STYLE_LOCK + "\n"
    "one shared brand mark, flat fills; static; horizontal 16:9 framing\n"
    "\n"
    "negative:\n"
    "text, letters, logo\n"
    "\n"
    "style source: Design_Direction.md §5 imagery\n"
    "alt: decorative\n"
    "variants: light\n"
    "delivery: SVG\n"
    "status: planned\n"
)


def asset_spec(tmp: Path, *, cite: bool = True, row: str = ASSET_ROW,
               registry: bool = True) -> Path:
    """`minimal_spec` plus an image slot cite and (optionally) an asset registry."""
    minimal_spec(tmp)
    dom = tmp / "wireframes" / "01-demo.md"
    body = dom.read_text(encoding="utf-8")
    if cite:
        body += "\nImage slot: AST-001 (§C hero).\n"
    dom.write_text(body, encoding="utf-8")
    if registry:
        hdr = "## AST-002 — Shared\n" if "AST-002" in row else ASSET_HDR
        if "AST-002" in row and not row.startswith("##"):
            row = "## AST-002 — Shared\n" + ASSET_ROW_APPWIDE
        (tmp / "wireframes" / "_asset-registry.md").write_text(
            "# Asset Registry\n\n## Registry\n\n" + hdr + row,
            encoding="utf-8",
        )
    return tmp


def fs_imagery(tmp: Path, line: str = None) -> Path:
    """Append an `imagery:` sub-line to the FS-002 fixture."""
    line = line or ("   - imagery: `role: evidence` + `alt-intent: x` "
                    "+ `source: produced`")
    p = tmp / "feature-screens" / "FS-002-login.md"
    p.write_text(p.read_text(encoding="utf-8") + "\n" + line + "\n",
                 encoding="utf-8")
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

    def test_deferred_fs_screen_is_excluded(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp), broken="uncovered")
            (spec / "Feature_Screen.md").write_text(
                "# Feature Screens\n"
                "| FS-001 | Splash | - |\n"
                "| FS-002 | Login | - |\n"
                "| FS-003 | Orphan | deferred — out of scope |\n",
                encoding="utf-8",
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 0,
                             msg=proc.stdout + proc.stderr)

    def test_wf_not_in_feature_screen_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            proc = run_gate(minimal_spec(Path(tmp), broken="not-in-fs"))
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("wf-not-in-feature-screen", out)
            self.assertIn("FS-009", out)

    def test_duplicate_wf_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp), broken="duplicate")
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            self.assertIn("wf-duplicate", proc.stdout + proc.stderr)

    def test_shared_fs_and_shared_name_fail(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            master = (spec / "Wireframes.md").read_text(encoding="utf-8")
            master = master.replace(
                "| WF-002 | Login | Action | Medium | 01-demo | FS-002 "
                "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |",
                "| WF-002 | Login | Action | Medium | 01-demo | FS-002 "
                "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |\n"
                "| WF-003 | Login Detail | Action | Medium | 01-demo | FS-002 "
                "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |",
            )
            (spec / "Wireframes.md").write_text(master, encoding="utf-8")
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("fs-double-covered", out)
            self.assertIn("FS-002", out)
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            master = (spec / "Wireframes.md").read_text(encoding="utf-8")
            (spec / "feature-screens" / "FS-003-twin.md").write_text(
                "# FS-003 Twin\n\n## §1. Identity + Trace\n\nWF-003.\n",
                encoding="utf-8",
            )
            master = master.replace(
                "| WF-002 | Login | Action | Medium | 01-demo | FS-002 "
                "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |",
                "| WF-002 | Login | Action | Medium | 01-demo | FS-002 "
                "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |\n"
                "| WF-003 | Login | Action | Medium | 01-demo | FS-003 "
                "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |",
            )
            (spec / "Wireframes.md").write_text(master, encoding="utf-8")
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("wf-name-collision", out)
            self.assertIn("login", out)
    def test_system_row_cap_fails(self):
        # Cap is 8 (Splash + 6 onboarding + Paywall): 9 system rows fail.
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            names = ("Settings", "Profile", "Help", "About", "Terms",
                     "Privacy", "Support", "Feedback")
            added = ""
            for i, name in enumerate(names, start=3):
                fsid = f"FS-{i:03d}"
                (spec / "feature-screens" / f"{fsid}-{name.lower()}.md").write_text(
                    f"# {fsid} {name}\n\n## §1. Identity + Trace\n\n"
                    f"WF-{i:03d}.\n",
                    encoding="utf-8",
                )
                added += (f"| WF-{i:03d} | {name} | Management | Light | "
                          f"(system) | {fsid} | — | — | — | — |\n")
            master = (spec / "Wireframes.md").read_text(encoding="utf-8")
            master = master.replace(
                "| WF-002 | Login | Action | Medium | 01-demo | FS-002 "
                "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |",
                "| WF-002 | Login | Action | Medium | 01-demo | FS-002 "
                "| UC-001 | EI-001 | F-001 | (deferred to Stage 6) |\n"
                + added.rstrip("\n"),
            )
            (spec / "Wireframes.md").write_text(master, encoding="utf-8")
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            self.assertIn("system-row-cap", proc.stdout + proc.stderr)
            self.assertIn("8 system screens", proc.stdout + proc.stderr)
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            proc = run_gate(minimal_spec(Path(tmp), broken="gap"))
            self.assertEqual(proc.returncode, 1)
            self.assertIn("wf-numbering-gap", proc.stdout + proc.stderr)

    def test_missing_cites_fail(self):
        for broken, needle in (
            ("no-source-uc", "no-source-uc"),
            ("no-source-ei", "no-source-ei"),
            ("no-owner-f", "no-owner-f"),
            ("no-owner-fs", "no-owner-fs"),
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

    def test_f_cite_from_another_screen_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            master = (spec / "Wireframes.md").read_text(encoding="utf-8")
            master = master.replace(
                "| WF-001 | Splash | Consumption | Light | (system) "
                "| FS-001 | — | — | — | — |",
                "| WF-001 | Splash | Consumption | Light | (system) "
                "| FS-001 | — | — | F-001 | — |",
            )
            (spec / "Wireframes.md").write_text(master, encoding="utf-8")
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("f-wrong-screen F-001", out)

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

    def test_body_forward_reads_fail(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            domain = spec / "wireframes" / "01-demo.md"
            domain.write_text(
                domain.read_text(encoding="utf-8") + "\nSee FR-042.\n",
                encoding="utf-8",
            )
            bare = run_gate(spec)
            self.assertEqual(bare.returncode, 1)
            self.assertIn("forward-read FR-042", bare.stdout + bare.stderr)
            allowed = run_gate(spec, "--allow-backfill")
            self.assertEqual(
                allowed.returncode, 0, msg=allowed.stdout + allowed.stderr
            )
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            domain = spec / "wireframes" / "01-demo.md"
            domain.write_text(
                domain.read_text(encoding="utf-8") + "\nSee NFR-001.\n",
                encoding="utf-8",
            )
            for extra in ([], ["--allow-backfill"]):
                proc = run_gate(spec, *extra)
                self.assertEqual(proc.returncode, 1, msg=str(extra))
                self.assertIn(
                    "forward-read NFR-001", proc.stdout + proc.stderr
                )

    def test_empty_domain_file_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / "wireframes" / "01-demo.md").write_text(
                "", encoding="utf-8"
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            self.assertIn("empty-domain-file", proc.stdout + proc.stderr)

    def test_heading_only_domain_file_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / "wireframes" / "01-demo.md").write_text(
                "# 01 — Demo\n\n## §A. Domain\n", encoding="utf-8"
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("missing-sections", out)
            self.assertIn("missing-states", out)
            self.assertIn("missing-touch-target-row", out)

    def test_missing_states_and_touch_row_fail(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            domain = spec / "wireframes" / "01-demo.md"
            text = domain.read_text(encoding="utf-8")
            text = text.replace("Loading, ", "")
            text = text.replace("touch targets", "tap areas")
            text = text.replace("Touch targets", "Tap areas")
            domain.write_text(text, encoding="utf-8")
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("missing-states Loading", out)
            self.assertIn("missing-touch-target-row", out)

    def test_missing_backfill_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            fs2 = spec / "feature-screens" / "FS-002-login.md"
            fs2.write_text(
                fs2.read_text(encoding="utf-8").replace("WF-002", "pending"),
                encoding="utf-8",
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("missing-wf-backfill", out)
            self.assertIn("WF-002", out)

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

    def test_missing_fs_column_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            master = (spec / "Wireframes.md").read_text(encoding="utf-8")
            master = master.replace(" | Owner FS-XXX", "")
            (spec / "Wireframes.md").write_text(master, encoding="utf-8")
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            self.assertIn("no-fs-column", proc.stdout + proc.stderr)

    def test_missing_state_file_fails_closed(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / ".project-docs-state.json").unlink()
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            self.assertIn("no-state", proc.stdout + proc.stderr)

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
                     "result": "pass", "engine": "test",
                     "run-id": "validate_wireframe.py-t2"},
                ]}),
                encoding="utf-8",
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 0,
                             msg=proc.stdout + proc.stderr)


    def test_system_only_file_skips_state_coverage(self):
        """U2: a domain file whose WFs are all `(system)` rows passes without
        Empty/Disabled — forcing the words would breed dummy text."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            body = DOMAIN.replace(
                "First Visit, Returning, Error, Loading, Empty, Success, Disabled.",
                "First Visit, Returning, Error, Loading, Success.",
            ).replace("WF-001, WF-002.", "WF-001.").replace(G_BLOCK, G_THIN)
            (spec / "wireframes" / "00-system.md").write_text(
                body, encoding="utf-8")
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 0,
                             msg=proc.stdout + proc.stderr)

    def test_normal_file_with_same_body_fails_states(self):
        """U2 is narrow: the same thin body on a normal screen still fails."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            body = DOMAIN.replace(
                "First Visit, Returning, Error, Loading, Empty, Success, Disabled.",
                "First Visit, Returning, Error, Loading, Success.",
            ).replace(G_BLOCK, G_THIN)
            (spec / "wireframes" / "02-login.md").write_text(
                body, encoding="utf-8")
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("missing-states Empty, Disabled (domain file lacks", out)

    def test_resolvable_nav_target_passes(self):
        """U12: a §D navigation target that resolves to a §3 row is fine."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            domain = spec / "wireframes" / "01-demo.md"
            domain.write_text(
                domain.read_text(encoding="utf-8").replace(
                    "State sequences with touch targets.",
                    "State sequences with touch targets, "
                    "navigating to WF-002 on success.",
                ),
                encoding="utf-8",
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 0,
                             msg=proc.stdout + proc.stderr)

    def test_dangling_nav_target_fails(self):
        """U12: a §D navigation target with no §3 row is a dead-end flow."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            domain = spec / "wireframes" / "01-demo.md"
            domain.write_text(
                domain.read_text(encoding="utf-8").replace(
                    "State sequences with touch targets.",
                    "State sequences with touch targets, "
                    "navigating to WF-999 on success.",
                ),
                encoding="utf-8",
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("unresolvable-nav-target WF-999", out)


    def test_grouped_prose_g_fails_audit_reversal(self):
        """WP2 acceptance 2: the audit's grouped §G ("Danh sách và vài nút.")
        passed with exit 0 before the contract — it must now fail the three
        structural checks."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            domain = spec / "wireframes" / "01-demo.md"
            text = domain.read_text(encoding="utf-8")
            g_start = text.find("## §G. Approved Wireframes")
            domain.write_text(
                text[:g_start]
                + "## §G. Approved Wireframes\nDanh sách và vài nút.\n",
                encoding="utf-8",
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            for check in ("no-grouping-map", "no-container-inventory",
                          "no-ascii-layout"):
                self.assertIn(check, out)

    def test_three_markers_state_scope_names_screen(self):
        """WP5 G12: with ≥2 `**Screen**:` markers, a missing state is reported
        against its own screen block, not the file."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / "wireframes" / "01-demo.md").write_text(
                "# 01 — Demo\n"
                "\n"
                "## §A. Domain + Sources\n"
                "Source UC-001, EI-001, F-001.\n"
                "\n"
                "## §B. Composition\n"
                "The one composition for Login.\n"
                "\n"
                "## §C. Composition Check\n"
                "Checked.\n"
                "\n"
                "## §D. Interaction Walkthrough\n"
                "State sequences with touch targets.\n"
                "\n"
                "## §E. State Matrix\n"
                "Shared matrix.\n"
                "\n"
                "## §F. UX Direction Gate\n"
                "Approved.\n"
                "\n"
                "**Screen**: `WF-001`\n"
                "First Visit, Returning, Error, Loading, Empty, Success, Disabled.\n"
                "## §G. Approved Wireframes\n" + G_BLOCK +
                "**Screen**: `WF-002`\n"
                "First Visit, Returning, Error, Loading, Success, Disabled.\n"
                "## §G. Approved Wireframes\n" + G_THIN,
                encoding="utf-8",
            )
            proc = run_gate(spec)
            self.assertEqual(proc.returncode, 1)
            out = proc.stdout + proc.stderr
            self.assertIn("missing-states Empty (WF-002 lacks", out)

class WireframeUpgradeProseContractTests(unittest.TestCase):
    """Task-C prose upgrades (U1/U8/U11/U13/U10) pinned so they cannot regress."""

    def test_single_pointer_rule_and_no_regex_reason(self):
        skill = read("skills/project-docs-wireframes/SKILL.md")
        self.assertIn("2.5.1", skill)
        self.assertIn("single-pointer", skill)
        self.assertIn("never by machine regex", skill)
        self.assertIn("swipe to reveal, tap to confirm", skill)

    def test_main_frame_single_path(self):
        skill = read("skills/project-docs-wireframes/SKILL.md")
        self.assertIn("Main-Frame-Single-Path", skill)

    def test_hidden_fr_example_and_gate_naming(self):
        skill = read("skills/project-docs-wireframes/SKILL.md")
        self.assertIn("FreeShip", skill)
        self.assertIn("hidden FR", skill)
        self.assertIn("not a \"handoff slot\" system", skill)

    def test_fixed_fluid_in_components(self):
        components = read("skills/project-docs-wireframes/references/_common-components.md")
        self.assertIn("Sizing Discipline", components)
        self.assertIn("`fixed`", components)
        self.assertIn("`fluid`", components)
        self.assertIn("120pt", components)


class AssetRegistryGateTests(unittest.TestCase):
    """AST-XXX image briefs: the registry ↔ domain-body link is machine-checked."""

    def test_commodity_tier_condensed_screen_passes(self):
        """D4 — depth by tier: a commodity screen condensed to one-line
        sections still clears every required output (headings, §G labels,
        7 states, touch targets)."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = minimal_spec(Path(tmp))
            (spec / "wireframes" / "01-demo.md").write_text(
                DOMAIN_COMMODITY, encoding="utf-8")
            out = run_gate(spec)
        self.assertEqual(0, out.returncode, out.stdout)

    def test_clean_spec_without_assets_passes(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(minimal_spec(Path(tmp)))
        self.assertEqual(0, out.returncode, out.stdout)

    def test_asset_cited_and_registered_passes(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(Path(tmp)))
        self.assertEqual(0, out.returncode, out.stdout)

    def test_missing_registry_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(Path(tmp), registry=False))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-registry-missing", out.stdout)

    def test_orphan_cite_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            # registry has only an app-wide block; AST-001 is cited but unregistered
            out = run_gate(asset_spec(Path(tmp), row="## AST-002 — Shared\n"
                                      + ASSET_ROW_APPWIDE))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-orphan", out.stdout)

    def test_uncited_row_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(Path(tmp), cite=False))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-missing-row", out.stdout)

    def test_invalid_aspect_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(Path(tmp),
                                      row=ASSET_ROW.replace("16:9", "5:4")))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-aspect-invalid", out.stdout)

    def test_missing_alt_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace("alt: Illustration of a login hero",
                                      "alt: "),
            ))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-no-alt", out.stdout)

    def test_missing_prompt_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace(ASSET_PROMPT, "prompt:\n"),
            ))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-no-prompt", out.stdout)

    def test_missing_negative_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace(ASSET_NEGATIVE, "negative:\n"),
            ))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-no-negative", out.stdout)

    def test_prompt_without_style_lock_fails(self):
        """D1 — style drift: the prompt must carry the DD §5 Style lock block."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(Path(tmp),
                                      row=ASSET_ROW.replace(STYLE_LOCK, "")))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-style-drift", out.stdout)

    def test_dd_without_style_lock_fails(self):
        """D1 — the lock is declared in DD §5; a spec that never declared it
        fails closed instead of silently passing every prompt."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            spec = asset_spec(Path(tmp))
            (spec / "Design_Direction.md").write_text(
                "# Design Direction\n`EI-001` realizes calm under `VD-001`.\n",
                encoding="utf-8")
            out = run_gate(spec)
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-style-drift", out.stdout)

    def test_prompt_without_background_hex_fails(self):
        """D2 — the prompt must state a background: a hexless prompt fails
        (and drifts off the DD §5 style lock with it)."""
        hexless = (ASSET_ROW.replace("#F5EFE4", "warm paper")
                   .replace("#C4744E", "clay").replace("#8AA08A", "sage"))
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(Path(tmp), row=hexless))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-prompt-no-background", out.stdout)

    def test_inline_negative_in_prompt_fails(self):
        """D2 — exclusions live in `negative`; the prompt stays affirmative."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp), row=ASSET_ROW.replace(
                    ASSET_NEGATIVE, "without watermark marks\n" + ASSET_NEGATIVE)))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-inline-negative", out.stdout)

    def test_ui_word_in_prompt_fails(self):
        """D2 — a UI word in the prompt hallucinates UI chrome."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp), row=ASSET_ROW.replace(
                    ASSET_NEGATIVE, "a button row beneath\n" + ASSET_NEGATIVE)))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-ui-leak", out.stdout)

    def test_ui_word_bound_to_textless_shape_passes(self):
        """D2 — the lesson-1 escape hatch: bound to a textless shape, not a
        bare UI noun, the word is legal."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp), row=ASSET_ROW.replace(
                    ASSET_NEGATIVE,
                    "a headline shape rendered as solid bars beneath\n"
                    + ASSET_NEGATIVE)))
        self.assertEqual(0, out.returncode, out.stdout)

    def test_missing_blend_fails(self):
        """D2 — background blend is a pre-decision, never a post-fix."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace("blend: tone-match #F5EFE4\n", "")))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-no-blend", out.stdout)

    def test_blend_tone_match_outside_dd_fails(self):
        """D2 — the app background is immutable: tone-match may only name a
        DD §5 tone, never drag the screen tone onto a drifted image."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace("blend: tone-match #F5EFE4",
                                      "blend: tone-match #123456")))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-blend-drift", out.stdout)

    def test_missing_style_source_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace("Design_Direction.md §5 imagery",
                                      "Design_Direction.md imagery"),
            ))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-no-style-source", out.stdout)

    def test_placement_math_mismatch_fails(self):
        """D3 — slot/file and the declared aspect must agree: the old
        `aspect: 16:9` + 3:4 placement row is caught."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace(
                    ASSET_PLACEMENT,
                    "placement: aspect-lock 300×403, file 896×1200 (3:4)\n")))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-placement-mismatch", out.stdout)

    def test_untyped_placement_fails(self):
        """D3 — `full-bleed` without numbers is not a placement."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace(ASSET_PLACEMENT,
                                      "placement: full-bleed\n")))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-placement-mismatch", out.stdout)

    def test_under_resolution_fails(self):
        """D3 — content slots ship at @3x: a 2× file fails."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace(
                    ASSET_PLACEMENT,
                    "placement: aspect-lock 300×169, file 600×338 (16:9)\n")))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-under-resolution", out.stdout)

    def test_cover_crop_that_leaves_bands_fails(self):
        """D3 — a cover-crop whose scaled width cannot cover the slot fails."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace(
                    ASSET_PLACEMENT,
                    "placement: cover-crop 300×844 → 390×844, scale 1.0\n")))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-placement-mismatch", out.stdout)

    def test_cover_crop_with_math_passes(self):
        """D3 — the documented texture/background path stays legal: a file that
        covers the slot after cropping needs no @3x rule."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace(
                    ASSET_PLACEMENT,
                    "placement: cover-crop 1024×1024 → 390×844, "
                    "scale 844/1024 = 0.82, crop 227pt per side\n")))
        self.assertEqual(0, out.returncode, out.stdout)

    def test_missing_placement_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            out = run_gate(asset_spec(
                Path(tmp),
                row=ASSET_ROW.replace(ASSET_PLACEMENT, ""),
            ))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-no-placement", out.stdout)

    def test_legacy_pipe_table_fails_placement(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            row = ("| AST-001 | WF-002 §C hero | FS-002 | evidence | 16:9 | "
                   "Prompt text | no text, no logo | Design_Direction.md "
                   "§5 imagery | Illustration of a login hero | light, dark "
                   "| SVG | planned |\n")
            out = run_gate(asset_spec(Path(tmp), row=row))
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-no-placement", out.stdout)

    def test_fenced_example_is_not_parsed_as_data(self):
        """The shipped template's only AST-001 lives inside a fence — it must not
        satisfy a cite (and must not itself be flagged as an uncited row)."""
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            t = Path(tmp)
            asset_spec(t, cite=True, registry=False)
            (t / "wireframes" / "_asset-registry.md").write_text(
                read("skills/project-docs-wireframes/references/_asset-registry.md"),
                encoding="utf-8",
            )
            out = run_gate(t)
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-orphan", out.stdout)
        self.assertNotIn("asset-missing-row", out.stdout)

    def test_prompt_authoring_rule_ships_and_is_referenced(self):
        rule = (CONTENT / "skills" / "project-docs-wireframes" / "references"
                / "_prompt-authoring.md")
        self.assertTrue(rule.exists(), "prompt-authoring rule must ship")
        skill = read("skills/project-docs-wireframes/SKILL.md")
        self.assertIn("_prompt-authoring.md", skill)
        self.assertIn("prompt-authoring anatomy",
                      read("skills/project-docs-wireframes/references/_asset-registry.md"))

    # --- FS image carrier -> AST row (the former blind spot) ----------------
    def test_fs_produced_carrier_without_row_fails(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            t = Path(tmp)
            asset_spec(t, cite=False,
                       row="## AST-002 — Shared\n" + ASSET_ROW_APPWIDE)
            fs_imagery(t)
            out = run_gate(t)
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-carrier-unbriefed", out.stdout)

    def test_fs_produced_carrier_with_matching_row_passes(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            t = Path(tmp)
            asset_spec(t)          # AST-001, screen FS-002, role evidence, cited
            fs_imagery(t)
            out = run_gate(t)
        self.assertEqual(0, out.returncode, out.stdout)

    def test_fs_in_app_carrier_needs_no_row(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            t = Path(tmp)
            asset_spec(t, cite=False, registry=False)
            fs_imagery(t, "   - imagery: `role: evidence` + `alt-intent: x` "
                          "+ `source: in-app`")
            out = run_gate(t)
        self.assertEqual(0, out.returncode, out.stdout)

    def test_fs_missing_source_reads_as_produced(self):
        with tempfile.TemporaryDirectory(prefix="wf-gate-") as tmp:
            t = Path(tmp)
            asset_spec(t, cite=False, registry=False)
            fs_imagery(t, "   - imagery: `role: evidence` + `alt-intent: x`")
            out = run_gate(t)
        self.assertNotEqual(0, out.returncode)
        self.assertIn("asset-carrier-unbriefed", out.stdout)

    # --- master checklist parity -------------------------------------------
    def test_source_flag_documented(self):
        fs = read("skills/project-docs-feature-screens/references/Feature_Screen.md")
        self.assertIn("`source` (`produced` / `in-app`)", fs)
        self.assertIn("asset-carrier-unbriefed",
                      read("skills/project-docs-wireframes/references/_asset-registry.md"))


if __name__ == "__main__":
    unittest.main()
