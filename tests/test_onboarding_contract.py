"""Onboarding-set contract — `references/_onboarding.md`, both gates.

Six distinctly named onboarding screens minimum (presence-conditional: a
concept-approved no-entry set holds zero, never 1–5), each with a §3 hero
`imagery` line, a §8 value-proof naming one P0/P1 function, first-class
WF cites, and a hero `AST-XXX` slot + registry row at Stage 5.
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
HGate = CONTENT / "scripts" / "validate_handoff.py"
WGate = CONTENT / "scripts" / "validate_wireframe.py"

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


# Six value moments, each proving one frozen function.
MOMENTS = (
    ("instant capture", "F-001", "P0", "UC-001", "EI-001"),
    ("weekly plan", "F-002", "P0", "UC-002", "EI-002"),
    ("smart reminders", "F-003", "P1", "UC-003", "EI-003"),
    ("shareable report", "F-004", "P1", "UC-004", "EI-004"),
    ("offline sync", "F-005", "P1", "UC-005", "EI-005"),
    ("personal goal", "F-006", "P0", "UC-006", "EI-006"),
)

TEMPLATE_FS = (CONTENT / "skills" / "project-docs-feature-screens"
               / "references" / "Feature_Screen.md").read_text(encoding="utf-8")
CHECKLIST = "\n".join(
    line.replace("- [ ]", "- [x]")
    for line in TEMPLATE_FS.splitlines()
    if line.startswith("- [ ] **[REQUIRED]**")
)

STATE4 = ('{"validator_runs": [{"stage": 4, "script": "validate_handoff.py", '
          '"result": "pass", "engine": "test", "run-id": "validate_handoff.py-t1"}]}')
STATE5 = ('{"validator_runs": [{"stage": 5, "script": "validate_wireframe.py", '
          '"result": "pass", "engine": "test", "run-id": "validate_wireframe.py-t1"}]}')

# DD §5 Style lock block (D1): every asset prompt opens with this text verbatim.
STYLE_LOCK = (
    "Flat vector spot illustration, restrained duotone; warm paper #F5EFE4; "
    "muted clay #C4744E and sage #8AA08A fills; uniform flat solid fills, "
    "crisp vector edges, single flat plane"
)
DD_STAGE5 = (
    "# Design Direction\n"
    "`EI-001` realizes first-run value under `VD-001`.\n\n"
    "## §5. Visual Design\n"
    "Imagery type: illustration. Crop: aspect ∈ {3:4, 4:3, 16:9, 9:16, 1:1}, "
    "focal point centred, safe area 8%. App background tone #F5EFE4.\n\n"
    "**Style lock block**\n\n"
    "```text\n" + STYLE_LOCK + "\n```\n"
)


def fs_ob(n: int, *, hero: bool = True, proof_prio: str | None = None) -> str:
    """One onboarding FS file (1-based N). `proof_prio` overrides the proof's
    function priority for the negative test (map row must match)."""
    value, f, prio, uc, ei = MOMENTS[n - 1]
    fid = f"FS-{n:03d}"
    entry = "cold start" if n == 1 else f"first-run sequence from OB-{n - 1}"
    nxt = f"OB-{n + 1}" if n < 6 else "app Home"
    action = "Finish-6" if n == 6 else f"Continue-{n}"
    proof_fn = f
    fields = (
        "n/a — OB-%d takes no input: the value moment is proven by preview, "
        "personalization lands on OB-6." % n
    )
    if n == 6:
        fields = (
            "|-------|------|-----------|------------|-----------|\n"
            "| goal | enum | no (default: stay-motivated) | one of the listed goals | err_goal |\n"
            "\n"
            "> **Onboarding personalization block:** Required? no, default "
            "stay-motivated | Downstream payoff: Home personalizes the "
            "first-run checklist | Skip behavior: skipping keeps the default "
            "and Home shows the full checklist."
        )
    imagery = ""
    if hero:
        imagery = (
            "\n   - imagery: `role: evidence` + `alt-intent: OB-%d hero "
            "showing %s` + `source: produced`" % (n, value)
        )
    given3 = (
        "Given the user skips OB-6, When skip runs, Then Home shows the full "
        "checklist under the default goal"
        if n == 6 else
        "Given the user advances from OB-%d, When %s runs, Then the run lands "
        "on %s with state kept" % (n, action, nxt)
    )
    return f"""\
# Feature Screen — {fid} Onboarding OB-{n}

## §1. Identity + Trace

- **ID**: `{fid}`
- **PRD feature group**: First run
- **Trace**: `{uc}` + `{ei}`
- **Status**: Draft
- **Necessity**: `entry-point`

## §2. Entry / Exit

- **Entry points**: {entry}
- **Exit targets**: advance to {nxt}
- **Back behavior**: back returns to the previous onboarding moment
- **Route table + time budget (entry-point screens only; N/A with reason otherwise)**: first-run to OB-{n} within the launch budget

## §3. Sections + Components

1. **OB-{n} hero {value}** — proof of {value} first, primary advance second, help last.{imagery}
   - touch target: primary advance at least 44pt; the hero itself is not tappable
   - safe-area notes: Dynamic Island clear; home-indicator clear
2. **OB-{n} advance** — one primary control plus skip.
   - touch target: advance at least 44pt
   - safe-area notes: thumb-zone placement, no overflow at 390pt width

## §4. Fields (typed)

{fields}

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| {action} | `{f}` | tap | moment shown | skeleton | advance to {nxt} | err_ob{n} → retry |

## §6. Screen States

- **loading**: skeleton for the OB-{n} hero
- **content**: hero plus {value} proof
- **empty**: N/A — OB-{n} always ships its proof asset, there is no empty case
- **error**: OB-{n} proof failed to load — message plus retry keeps the moment
- **offline**: OB-{n} cached proof from the install bundle plus banner
- **permission-denied**: N/A — OB-{n} requests no system permission at all

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / retry) |
|----------------------------|--------------|--------------------------------------|
| err_ob{n} | OB-{n} proof could not load | retry |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| OB-{n} hero proof (preview of {value} via `{proof_fn}`) | `IMMEDIATE` | it proves {value} before any signup decision is asked |
| Advance control | `SECONDARY` | stays quiet so the value proof keeps first glance |
| Skip link | `RARE` | exit path for returning users who already know the value |

**Counter Hypothesis** — the alternative anchor considered.

| | |
|---|---|
| Counter hypothesis | a stats-first header for OB-{n} |
| Why it loses | it answers a different question than this screen exists to settle |
| Chosen anchor | OB-{n} hero proof |

## §9. Acceptance (3–6 Given/When/Then)

1. Given first run reaches OB-{n}, When it renders, Then the hero proof for {value} is visible without scrolling on a reference phone
2. Given OB-{n} proof fails, When retry runs, Then err_ob{n} maps to its message and recovery
3. {given3}

## §10. Checklist

{CHECKLIST}
"""


def function_map(rows: str) -> str:
    return (
        "| F-ID | Name (verb + object) | UCs | Type | GoalCrit | UserVal | Freq | "
        "Aha | DepUnlock | Biz | Friction | Priority | Evidence | Depends on | Screen |\n"
        "|------|----------------------|-----|------|----------|---------|------|-----|-----------|-----|----------|----------|----------|------------|--------|\n"
        + rows
    )


def handoff_spec(tmp: Path, *, count: int = 6, hero: bool = True,
                 proof_prio_over: dict | None = None) -> Path:
    """Stage-4 spec with `count` onboarding screens."""
    (tmp / "feature-screens").mkdir(parents=True, exist_ok=True)
    index_rows, map_rows = "", ""
    for n in range(1, count + 1):
        value, f, prio, uc, ei = MOMENTS[n - 1]
        if proof_prio_over and n in proof_prio_over:
            prio = proof_prio_over[n]
        (tmp / "feature-screens" / f"FS-{n:03d}-onboarding-ob-{n}.md").write_text(
            fs_ob(n, hero=hero), encoding="utf-8")
        index_rows += f"| FS-{n:03d} | Onboarding OB-{n} |\n"
        map_rows += (
            f"| {f} | Prove {value} | {uc} | Core | 5 | 5 | 4 | 5 | 3 | 0 | 2 "
            f"| {prio} | PRD | - | FS-{n:03d} Primary |\n"
        )
    (tmp / "Feature_Screen.md").write_text(
        "| FS | Screen |\n|---|---|\n" + index_rows
        + "\n## §6. Screen States\n\nloading | content | empty | error | "
        "offline | permission-denied\n",
        encoding="utf-8")
    (tmp / "feature-screens" / "_function-map.md").write_text(
        function_map(map_rows), encoding="utf-8")
    prd5 = "".join(f"| G{n} | UC-{n:03d} | GF-{n:03d} | FR |\n" for n in range(1, 7))
    prd8 = "".join(
        f"| {n} | Onboarding OB-{n} | First run | First run |\n" for n in range(1, 7))
    (tmp / "PRD.md").write_text(
        "## 5. Product Truth\n" + prd5
        + "\n## 6. Scope\n\nFirst run only.\n"
        + "\n## 8. Screen Inventory\n" + prd8
        + "\n## 9. Timeline\n\nTBD quarter.\n",
        encoding="utf-8")
    ei_rows = "".join(
        f"| `EI-{n:03d}` | OB-{n} value dominates first glance | `UC-{n:03d}` "
        "| `VD-001` |\n" for n in range(1, 7))
    (tmp / "Design_Direction.md").write_text(
        "## §2. Identity Statement\n\n### EI Annex\n\n"
        "| EI | Perceptual thesis | Source UC | Realized under VD |\n"
        "|----|-------------------|-----------|-------------------|\n" + ei_rows,
        encoding="utf-8")
    (tmp / ".project-docs-state.json").write_text(STATE4, encoding="utf-8")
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


WF_MASTER = """\
# Demo — Wireframes

## §3. Screen Inventory Summary

| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner FS-XXX | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |
|------------------|-------------|-----------|---------|--------|----------|----------|----------|-------------|----------------|
{rows}"""

G_BLOCK = """\
Screen value sentence: OB value lands in seconds.
Primary meaning and action: see the proof, advance rested.
Minimum evidence visible now: hero plus one proof line.
Supporting and deferred information: details deferred past signup.
Dominant information carrier: the hero image.
Grouping map and relationship type: single group, sequential relationship.
Container inventory with justification: one stage, it bounds the proof.
Open-space role: breathing room around the proof.
Overload / long-content strategy: single moment per screen.
Empty-state value and next action: proof always ships, advance stays.
Visual Hierarchy #1 → #4 (eye-priority order): hero, proof line, advance, skip.
Content Zones Map (A/B/C/D): A hero, B proof, C help, D legal.
ASCII layout with component references: [Component:btnPrimary §3.1] under the proof.
Component list citing _common-components.md §3.1: hero slot and buttons.
Layout variants (≥1 for Medium/Dense): stacked narrow variant.
"""

def asset_block(n: int, wid: str, fsid: str, ob: int) -> str:
    return (
        f"## AST-{n:03d} — OB-{ob} hero\n"
        f"placed-on: {wid} §G hero\n"
        f"screen: {fsid}\n"
        "role: evidence\n"
        "aspect: 16:9\n"
        "placement: aspect-lock 300×169, file 900×507 (16:9)\n"
        "blend: tone-match #F5EFE4\n"
        "prompt:\n" + STYLE_LOCK + "\n"
        f"flat hero for OB-{ob} value proof; static; horizontal 16:9 framing\n"
        "\n"
        "negative:\n"
        "text, logo, watermark\n"
        "\n"
        "style source: Design_Direction.md §5 imagery\n"
        f"alt: OB-{ob} hero showing value\n"
        "variants: light, dark\n"
        "delivery: SVG\n"
        "status: planned\n"
    )



def wf_rows(n_ob: int = 6) -> str:
    rows = ("| WF-001 | Splash | Consumption | Light | (system) | FS-001 "
            "| — | — | — | — |\n")
    for n in range(2, 2 + n_ob):
        ob = n - 1
        rows += (f"| WF-{n:03d} | Onboarding OB-{ob} | Discovery | Light | "
                 f"(system) | FS-{n:03d} | UC-001 | EI-001 | F-{n:03d} | "
                 "(deferred to Stage 6) |\n")
    last = 2 + n_ob
    rows += (f"| WF-{last:03d} | IAP / Paywall | Action | Medium | (system) | "
             f"FS-{last:03d} | — | — | — | — |\n")
    return rows


def wireframe_spec(tmp: Path, *, n_ob: int = 6, hero: bool = True,
                   ob_cites: bool = True) -> Path:
    """Stage-5 spec: Splash + `n_ob` onboarding + Paywall (8 system rows)."""
    (tmp / "wireframes").mkdir(parents=True, exist_ok=True)
    (tmp / "feature-screens").mkdir(parents=True, exist_ok=True)
    last = 2 + n_ob
    scopes = ""
    reg_rows = ""
    for n in range(1, last + 1):
        if n == 1:
            name, slug = "Splash", "splash"
        elif n == last:
            name, slug = "Paywall", "paywall"
        else:
            name, slug = f"Onboarding OB-{n - 1}", f"onboarding-ob-{n - 1}"
        fsid, wid = f"FS-{n:03d}", f"WF-{n:03d}"
        body = f"# {fsid} {name}\n\n## §1. Identity + Trace\n\n{wid} back-filled by Stage 5.\n"
        if 2 <= n < last:
            body += ("   - imagery: role: evidence + alt-intent: OB-%d hero "
                     "showing value + source: produced\n" % (n - 1))
        (tmp / "feature-screens" / f"{fsid}-{slug}.md").write_text(
            body, encoding="utf-8")
        scope = f"**Screen**: `{wid}`\n\n**G. Approved {name}**\n\n" + G_BLOCK
        if 2 <= n < last and hero:
            scope += f"Image slot: AST-{n:03d} (§G hero).\n"
            reg_rows += asset_block(n, wid, fsid, n - 1) + "\n"
        scopes += scope + "\n"
    (tmp / "wireframes" / "00-system.md").write_text(
        "# 00 — System\n\nTouch targets sized per ladder.\n\n"
        "## §A. Domain + Sources\nSystem entry.\n\n"
        "## §B. Composition\nThe one composition.\n\n"
        "## §C. Composition Check\nChecked.\n\n"
        "## §D. Interaction Walkthrough\nSequences.\n\n"
        "## §E. State Matrix\nFirst Visit, Returning, Error, Loading, Empty, "
        "Success, Disabled.\n\n"
        "## §F. UX Direction Gate\nApproved.\n\n"
        "## §G. Approved Wireframes\n" + scopes,
        encoding="utf-8")
    (tmp / "wireframes" / "_asset-registry.md").write_text(
        "# Asset Registry\n\n## Registry\n\n" + reg_rows,
        encoding="utf-8")
    (tmp / "feature-screens" / "_function-map.md").write_text(
        "| F-ID | Name | UCs | Screen |\n"
        + "".join(f"| F-{n:03d} | Prove value {n - 1} | UC-001 | FS-{n:03d} |\n"
                   for n in range(2, last)),
        encoding="utf-8")
    rows = wf_rows(n_ob)
    if not ob_cites:
        rows = rows.replace("FS-003 | UC-001 | EI-001 | F-003",
                            "FS-003 | — | — | —")
    (tmp / "Wireframes.md").write_text(
        WF_MASTER.format(rows=rows), encoding="utf-8")
    (tmp / "PRD.md").write_text(
        "## 5. Product Truth\n| G1 | UC-001 | GF-001 | FR |\n", encoding="utf-8")
    (tmp / "Design_Direction.md").write_text(DD_STAGE5, encoding="utf-8")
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
    return tmp


class OnboardingHandoffTests(unittest.TestCase):
    def test_clean_six_screen_set_passes(self):
        with tempfile.TemporaryDirectory(prefix="ob-handoff-") as t:
            out = run_gate(HGate, handoff_spec(Path(t)))
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)

    def test_five_screens_fail_min_6(self):
        with tempfile.TemporaryDirectory(prefix="ob-handoff-") as t:
            out = run_gate(HGate, handoff_spec(Path(t), count=5))
            self.assertEqual(out.returncode, 1)
            self.assertIn("onboarding-min-6", out.stdout)

    def test_missing_hero_fails(self):
        with tempfile.TemporaryDirectory(prefix="ob-handoff-") as t:
            spec = handoff_spec(Path(t))
            p = spec / "feature-screens" / "FS-003-onboarding-ob-3.md"
            p.write_text(p.read_text(encoding="utf-8").replace(
                "   - imagery: `role: evidence`", "   - imagery: `role: brand`",
            ), encoding="utf-8")
            out = run_gate(HGate, spec)
            self.assertEqual(out.returncode, 1)
            # brand is not a hero role; evidence/illustration is required.
            self.assertIn("onboarding-hero-missing", out.stdout)

    def test_p2_proof_function_fails(self):
        with tempfile.TemporaryDirectory(prefix="ob-handoff-") as t:
            out = run_gate(HGate, handoff_spec(Path(t), proof_prio_over={6: "P2"}))
            self.assertEqual(out.returncode, 1)
            self.assertIn("onboarding-value-proof", out.stdout)


class OnboardingWireframeTests(unittest.TestCase):
    def test_clean_eight_system_rows_pass(self):
        with tempfile.TemporaryDirectory(prefix="ob-wf-") as t:
            out = run_gate(WGate, wireframe_spec(Path(t)))
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)

    def test_five_onboarding_rows_fail_min_6(self):
        with tempfile.TemporaryDirectory(prefix="ob-wf-") as t:
            out = run_gate(WGate, wireframe_spec(Path(t), n_ob=5))
            self.assertEqual(out.returncode, 1)
            self.assertIn("onboarding-min-6", out.stdout)

    def test_missing_hero_slot_fails(self):
        with tempfile.TemporaryDirectory(prefix="ob-wf-") as t:
            spec = wireframe_spec(Path(t))
            dom = spec / "wireframes" / "00-system.md"
            dom.write_text(dom.read_text(encoding="utf-8").replace(
                "Image slot: AST-003 (§G hero).\n", ""), encoding="utf-8")
            out = run_gate(WGate, spec)
            self.assertEqual(out.returncode, 1)
            self.assertIn("onboarding-hero-missing", out.stdout)

    def test_onboarding_row_without_cites_fails(self):
        with tempfile.TemporaryDirectory(prefix="ob-wf-") as t:
            out = run_gate(WGate, wireframe_spec(Path(t), ob_cites=False))
            self.assertEqual(out.returncode, 1)
            self.assertIn("onboarding-needs-cites", out.stdout)


class OnboardingWiringTests(unittest.TestCase):
    def test_reference_ships_and_is_wired(self):
        ref = CONTENT / "skills" / "project-docs-feature-screens" / "references" / "_onboarding.md"
        self.assertTrue(ref.is_file())
        self.assertIn("onboarding-min-6", ref.read_text(encoding="utf-8"))
        fs = read("skills/project-docs-feature-screens/SKILL.md")
        wf = read("skills/project-docs-wireframes/SKILL.md")
        self.assertIn("_onboarding.md", fs)
        self.assertIn("_onboarding.md", wf)

    def test_reference_ships_with_install(self):
        with tempfile.TemporaryDirectory(prefix="installer-") as t:
            Installer(Path(t), ide="agents", backup=False).install()
            self.assertTrue((
                Path(t) / ".agents" / "skills" / "project-docs-feature-screens"
                / "references" / "_onboarding.md"
            ).is_file())


if __name__ == "__main__":
    unittest.main()
