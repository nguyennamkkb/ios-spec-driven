"""mobile-trace (tools/ios-spec-shared/trace.py) and the mobile-* spec skills that ship it.

A complete 7-layer spec (iPhone + widget target) must scan clean; each
mutation below must be caught. Shipped copies must match the master, and
every template must carry the headings trace.py requires.
"""

import importlib.util
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / "tools" / "ios-spec-shared"
TRACE = SHARED / "trace.py"
SKILLS = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content" / "skills"
SPEC_SKILLS = ["mobile-prd", "mobile-design-direction", "mobile-wireframe", "mobile-screens",
               "mobile-flow", "mobile-logic", "mobile-roadmap", "mobile-trace"]
FOUNDATIONS = (
    "### Color palette\n\n| Token | Role | Light | Dark | Against | Min | Figma |\n|---|---|---|---|---|---|---|\n"
    "| color.surface.calm | ground | #FAF6F0 | #101014 | — | — | VariableID:1:5 |\n"
    "| color.text.primary | text | #1A1918 | #F5F5F7 | color.surface.calm | 4.5 | VariableID:1:6 |\n"
    "\n### Type scale\n\n| Token | Text style | Weight | Design | Use |\n|---|---|---|---|---|\n"
    "| type.body | body | regular | default | reading |\n"
    "\n### Spacing scale\n\n| Token | pt | Use |\n|---|---|---|\n| space.s | 8 | tight |\n| space.m | 16 | padding |\n"
    "\n### Layout metrics\n\n| Metric | Value | Token | Note |\n|---|---|---|---|\n"
    "| Screen margin | 16 pt | space.m | |\n| Section gap | 32 pt | — | |\n| Card padding | 16 pt | space.m | |\n"
    "| Control height | 50 pt | — | |\n| Touch target | 44 pt | — | |\n")
UI_SKILLS = ["android-compose-architect", "master-android-architecture", "mobile-spec", "mobile-onboarding", "mobile-ui-master", "liquid-glass-design", "icon-scout", "asset-generator", "mobile-app-imagery", "figma-agent-tools",
             "figma-layout-scout", "figma-screen-reader", "q-motion-scout", "swiftui-animation"]


def body_lines(path):
    """Numbered lines after the YAML frontmatter.

    A skill's `description:` is its trigger field: the Vietnamese phrasings there
    are what make it fire for Vietnamese users. The body itself stays English.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    start = 0
    if lines and lines[0].strip() == "---":
        for i, line in enumerate(lines[1:], 1):
            if line.strip() == "---":
                start = i + 1
                break
    return list(enumerate(lines[start:], start + 1))

_spec = importlib.util.spec_from_file_location("ios_trace", TRACE)
trace = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(trace)


def fm(spec, built=()):
    lines = ["---", f"spec: {spec}", "version: 1.0", "status: approved"]
    if built:
        lines.append("built_from:")
        lines += [f"  - {b}@1.0" for b in built]
    else:
        lines.append("built_from: []")
    return "\n".join(lines + ["updated: 2026-10-18", "---", ""])


def tail():
    return "\n## Self-check\n\n- ✅ ok\n\n## Changelog\n\n| Version | Date | Change | IDs |\n|---|---|---|---|\n"


SUCCESS = ("\n## 9. Success criteria\n\n| Release | Metric | Target | Window | KPI |\n|---|---|---|---|---|\n"
           "| MVP | Logged days per week | ≥ 4 | first 30 days | — |\n"
           "| v1.1 | Widget users among actives | ≥ 20 % | first 30 days | — |\n")


def heads(*names):
    return "".join(f"\n## {n}\n\nText.\n" for n in names)


DIRECTION_CHECK = ("\n## Direction check\n\n| DD | How this file honours it |\n|---|---|\n| DD-01 | one tap |\n"
                   "\n- Vocabulary: PRD §8 words only\n")

PROOF = ("\n### Direction proof\n\n| Screen | Role | Serves | Proves | Light | Dark | Review |\n|---|---|---|---|---|---|---|\n"
         "| Today | daily anchor | F-01, PER-01 | DD-01 | 5:1 | 5:2 | pass |\n"
         "| Log | core action | F-01 | DD-01 | 5:3 | 5:4 | pass |\n"
         "| First Insight | emotional peak | F-01 | DD-01 | 5:5 | 5:6 | pass |\n")

N_ONB = 7  # onboarding screens SCR-01..SCR-07; home is SCR-08, the widget SCR-09
HOME, WIDGET = "03-wireframes/WF-SCR-08-home.md", "03-wireframes/WF-SCR-09-glance-widget.md"
WF_HOME, WF_WIDGET = HOME, WIDGET
INVENTORY = "03-wireframes/_inventory.md"


def phases(n_mvp=13, n_later=2):
    out = []
    for i in range(1, n_mvp + n_later + 1):
        rel = "MVP" if i <= n_mvp else "v1.1"
        dep = f"Depends: PH-{i - 1:02d}\n" if i > 1 else ""
        task = {1: "FR-001", n_mvp + 1: "FR-002", n_mvp + 2: "FR-003"}.get(i, "NFR-01")
        out.append(f"### PH-{i:02d} · Phase {i}\nRelease: {rel}\n{dep}QPlan: L2\n\n"
                   f"#### PH-{i:02d}.T01 · Task\nTrace: {task}\n")
    return "\n".join(out)


def doc(n, slug, name, head_fields, block_fields, states=("default",), slots="- **body** · text · Uses TOK-01."):
    """One merged wireframe document per screen (step 3 owns it, step 4 syncs node ids into it)."""
    sid = f"SCR-{n:02d}"
    wid = f"WF-SCR-{n:02d}"
    state_heads = ""
    for i, st in enumerate(states, 1):
        state_heads += (f"\n### {wid}.S-{st} · State\nAppearance: Dark, Light\n"
                        f"Frame: {sid} · {name} · {st.title()} · Dark | {sid} · {name} · {st.title()} · Light\n"
                        f"Node: {n}:{100 + i} | {n}:{200 + i}\n")
    return (f"03-wireframes/{wid}-{slug}.md",
            fm(f"03-wireframes/{wid}-{slug}", ["01-prd", "02-design-direction"]) +
            f"# {sid} · {name}\nName: {name}\nFigma: {n}:0\n{head_fields}"
            f"# {wid} · Wireframe {name}\nTrace: {sid}, DD-01\nStatus: active\n" +
            heads("Goal", "Usage context") +
            f"\n## Functional blocks\n\n### {sid}.B01 · Block\n{block_fields}" +
            heads("Options", "Information grid") +
            f"\n## Content slots\n\n{slots}\n" +
            heads("Interactions") +
            "\n## States\n" + state_heads +
            f"\n## Copy\n\n| Key | Text | Note |\n|---|---|---|\n| screen.{slug.replace('-', '')}.title | {name} | |\n" +
            heads("Delight moments", "Edge cases", "Adaptivity") +
            f"\n## Figma index\n\n| Item | CMP | Node |\n|---|---|---|\n| Section `{sid} · {name}` | — | {n}:0 |\n| body | — | {n}:9 |\n" +
            DIRECTION_CHECK + tail())


def inventory_table(n_onb):
    rows = [(i, f"SCR-{i:02d}", f"Intro {i}") for i in range(1, n_onb + 1)]
    rows += [(n_onb + 1, f"SCR-{n_onb + 1:02d}", "Home"), (n_onb + 2, f"SCR-{n_onb + 2:02d}", "Glance Widget")]
    return ("\n## Screen inventory\n\n| Order | ID | Name | Kind |\n|---|---|---|---|\n"
            + "".join(f"| {o} | {i} | {name} | — |\n" for o, i, name in rows))


def build(market=True, n_onb=N_ONB):
    prd_fm = fm("01-prd").replace("updated:", f"market: {'researched' if market else 'skipped'}\n"
                                               "targets: iphone, widget\nupdated:")
    per_trace = "Trace: MKT-01\n" if market else ""
    f1_trace = "MKT-01, PER-01" if market else "PER-01"
    kpi = "KPI: KPI-01\n" if market else ""
    home_n, widget_n = n_onb + 1, n_onb + 2
    onb_edges = "".join(
        f"\n#### FL-03.E{i:02d} · Step {i}\nFrom: {'ENTRY:first-launch' if i == 1 else f'SCR-{i - 1:02d}'}\n"
        f"To: SCR-{i:02d}\nNav: {'replace' if i == 1 else 'push'}\n" for i in range(1, n_onb + 2))
    files = {
        "01-prd.md": prd_fm + "# PRD\n" + heads("1. Overview", "2. Target platforms") +
        f"\n## 3. Personas\n\n### PER-01 · Busy parent\n{per_trace}Status: active\n"
        f"\n## 4. Features\n\n### F-01 · Quick log\nTrace: {f1_trace}\nPriority: Must\nRelease: MVP\n{kpi}"
        "\n### F-02 · Glance widget\nTrace: PER-01\nPriority: Should\nRelease: v1.1\nTarget: widget\n"
        "\n## 5. Non-functional requirements\n\n### NFR-01 · Minimum iOS\nTrace: PER-01\nBehaviour: none\n" +
        heads("6. Release plan", "7. Out of scope", "8. Value vocabulary") + SUCCESS + heads("Open questions") + tail(),
        "02-design-direction.md": fm("02-design-direction", ["01-prd"]).replace(
            "updated:", "figma: AbC123 · Calm app\nupdated:") + "# DD\n" +
        heads("1. Brand spirit") + "\n## 2. Visual positioning\n"
        "\n### Direction brief\n\n- Principles: DD-01 speed wins — removing a step beats adding information\n" +
        PROOF +
        "\n## 3. Design principles\n\n### DD-01 · Speed wins\nTrace: PER-01\nEvidence: 1:2, 3:4\n"
        "\n## 4. Design tokens\n\n" + FOUNDATIONS +
        "\n### TOK-01 · color.surface.calm\nTrace: DD-01\nFigma: color/surface/calm · VariableID:1:5\n"
        "\n### Imagery palette\n\n- ground #FAF6F0 · ink #1A1918 (confirmed by the user 2026-10-18)\n" +
        heads("5. Motion and feedback", "6. Accessibility", "7. Platform targets", "Open questions") + tail(),
        "03-wireframes/_inventory.md": fm("03-wireframes/_inventory", ["01-prd"]) + "# Inventory\n" +
        heads("Splash and onboarding") + inventory_table(n_onb) +
        f"\n## F → SCR matrix\n\n| SCR-{home_n:02d} | F-01 |\n| SCR-{widget_n:02d} | F-02 |\n" +
        heads("Features without screens", "Other targets") + tail(),
        "05-flows.md": fm("05-flows", ["01-prd"]) + "# Flows\n" +
        heads("1. Entry points", "2. Navigation structure") +
        f"\n## 3. Flows\n\n### FL-01 · Daily log\nTrace: F-01\n\n#### FL-01.E01 · Open app\n"
        f"From: ENTRY:launch\nTo: SCR-{home_n:02d}\nNav: tab\n"
        f"\n### FL-02 · Widget tap\nTrace: F-02\n\n#### FL-02.E01 · Tap widget\nFrom: SCR-{widget_n:02d}\n"
        f"To: SCR-{home_n:02d}\nNav: open-app\n"
        f"\n### FL-03 · First launch\nTrace: F-01\n{onb_edges}" +
        heads("4. Overall map") + tail(),
        "06-logic/FR-core.md": fm("06-logic/FR-core", ["01-prd"]) + "# FR\n"
        f"\n## Requirements\n\n### FR-001 · Save entry\nTrace: SCR-{home_n:02d}.B01\nData: DM-01\n"
        f"\n#### FR-001.AC1 · Saved\n"
        f"\n### FR-002 · Widget count\nTrace: SCR-{widget_n:02d}.B01\nData: none\n\n"
        f"Shows WF-SCR-{widget_n:02d}.S-placeholder until data loads.\n"
        f"\n#### FR-002.AC1 · Count\n"
        f"\n### FR-003 · Widget opens the app\nTrace: FL-02.E01\nData: none\n\n#### FR-003.AC1 · Lands on Home\n"
        "\n## Logic diagram\n\n```mermaid\nflowchart TD\n"
        f"  FR_001[\"FR-001 · Save entry\"] --> DM_01[\"DM-01 · Entry\"]\n"
        f"  SCR_{home_n:02d}_B01[\"SCR-{home_n:02d}.B01 · block\"] --> FR_001\n"
        f"  FR_002[\"FR-002 · Widget count\"] --> WF_SCR_{widget_n:02d}_S_placeholder[\"WF-SCR-{widget_n:02d}.S-placeholder · loading\"]\n"
        f"  SCR_{widget_n:02d}_B01[\"SCR-{widget_n:02d}.B01 · block\"] --> FR_002\n"
        f"  FR_003[\"FR-003 · Widget opens the app\"] --> FL_02_E01[\"FL-02.E01 · tap widget\"]\n"
        "```\n" + tail(),
        "06-logic/data-model.md": fm("06-logic/data-model", ["01-prd"]) + "# Data\n"
        "\n## Entities\n\n### DM-01 · Entry\nTrace: FR-001\n"
        "\n## Diagram\n\n```mermaid\nflowchart LR\n  DM_01[\"DM-01 · Entry\"]\n```\n"
        + heads("Storage") + tail(),
        "07-roadmap.md": fm("07-roadmap", ["01-prd"]) + "# Roadmap\n" +
        heads("1. Overview", "2. Dependency graph") + "\n## 3. Phases\n\n" + phases() +
        heads("4. Risks") + tail(),
        "04-screens/_assets.md": fm("04-screens/_assets", ["02-design-direction"]) + "# Assets\n" +
        "\n## AST-01 · Welcome hero\nSource: generated\n9:19.5 · 402 × 874 pt (@3x 1206 × 2622 px) · SCR-01\n"
        "\n```prompt\nEditorial flat vector scene on a solid ground #FAF6F0 with ink #1A1918, spanning 90 percent of the width\n```\n"
        "\n```negative\ntext, letters, logos\n```\n" + tail(),
    }
    for i in range(1, n_onb + 1):
        rel, text = doc(i, f"intro-{i}", f"Intro {i}", "Trace: F-01\nKind: onboarding\nStatus: active\n",
                        "Trace: F-01\nStatic: true\n",
                        slots="- **hero** · image · AST-01 · full-bleed · 9:19.5 · surface: onb-hero" if i == 1
                        else "- **hero** · image · AST-01 · reused · surface: onb-hero")
        files[rel] = text
    rel, text = doc(home_n, "home", "Home", "Trace: F-01\nKind: home\nStatus: active\n", "Trace: F-01\n")
    files[rel] = text
    rel, text = doc(widget_n, "glance-widget", "Glance Widget", "Trace: F-02\nSurface: widget\nStatus: active\n",
                    "Trace: F-02\n", states=("default", "placeholder"))
    files[rel] = text
    if market:
        files["00-market.md"] = (
            fm("00-market") + "# Market\n" + heads("1. Competitors") +
            "\n## 2. Market insights\n\n### MKT-01 · Logging takes too many taps\n"
            "Source: https://apps.apple.com/app/id1\nCollected: 2026-10-01\n" +
            heads("3. Business model") +
            "\n## 4. Business metrics\n\n### KPI-01 · D7 retention 25%\nTrace: MKT-01\n" +
            heads("Open questions") + tail())
    return files


class TraceScan(unittest.TestCase):
    def scan(self, files, *cmd):
        with tempfile.TemporaryDirectory(prefix="mobile-trace-") as tmp:
            spec = Path(tmp) / "spec"
            for rel, text in files.items():
                p = spec / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text, encoding="utf-8")
            return subprocess.run([sys.executable, str(TRACE), "--spec", str(spec)] + list(cmd or ["scan"]),
                                  capture_output=True, text=True)

    def assert_clean(self, files):
        res = self.scan(files)
        self.assertEqual(0, res.returncode, res.stdout)

    def assert_error(self, files, needle):
        res = self.scan(files)
        self.assertEqual(1, res.returncode, res.stdout)
        self.assertIn(needle, res.stdout)

    def test_full_spec_with_widget_target_is_clean(self):
        self.assert_clean(build())

    def test_skipped_market_spec_is_clean(self):
        self.assert_clean(build(market=False))

    def test_gate_passes_skipped_market(self):
        res = self.scan(build(market=False), "gate", "00-market", "01-prd")
        self.assertEqual(0, res.returncode, res.stdout)

    def test_researched_market_requires_market_file(self):
        files = build()
        del files["00-market.md"]
        self.assert_error(files, "00-market.md is missing")

    def test_skipped_market_with_market_file_conflicts(self):
        files = build()
        files["01-prd.md"] = files["01-prd.md"].replace("market: researched", "market: skipped")
        self.assert_error(files, "pick one")

    def test_targets_must_include_iphone(self):
        files = build()
        files["01-prd.md"] = files["01-prd.md"].replace("targets: iphone, widget", "targets: widget")
        self.assert_error(files, "targets must include phone")

    def test_unknown_target_fails(self):
        files = build()
        files["01-prd.md"] = files["01-prd.md"].replace("targets: iphone, widget", "targets: iphone, widget, tv")
        self.assert_error(files, "unknown target 'tv'")

    def test_optional_target_needs_a_surface(self):
        files = build()
        files[WIDGET] = files[WIDGET].replace("Surface: widget\n", "")
        self.assert_error(files, "no SCR has Surface: widget")

    def test_surface_must_be_declared(self):
        files = build()
        files[WIDGET] = files[WIDGET].replace(
            "Surface: widget", "Surface: watch")
        self.assert_error(files, "Surface 'wearable' is not declared")

    def test_must_feature_ships_in_mvp(self):
        files = build()
        files["01-prd.md"] = files["01-prd.md"].replace("Priority: Must\nRelease: MVP", "Priority: Must\nRelease: v1.1")
        self.assert_error(files, "Must features ship in MVP")

    def test_feature_needs_release(self):
        files = build()
        files["01-prd.md"] = files["01-prd.md"].replace("Release: v1.1\nTarget", "Target")
        self.assert_error(files, "F needs Release")

    def test_mkt_needs_collected_date(self):
        files = build()
        files["00-market.md"] = files["00-market.md"].replace("Collected: 2026-10-01\n", "")
        self.assert_error(files, "MKT needs Collected")

    def test_phases_ordered_by_release(self):
        files = build()
        files["07-roadmap.md"] = files["07-roadmap.md"].replace(
            "### PH-02 · Phase 2\nRelease: MVP", "### PH-02 · Phase 2\nRelease: v1.1")
        self.assert_error(files, "order phases by release")

    def test_target_heading_required_with_optional_target(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace("## 7. Platform targets", "## Other")
        self.assert_error(files, "7. Platform targets")

    def test_splash_only_on_iphone(self):
        files = build()
        files[WIDGET] = files[WIDGET].replace(
            "Surface: widget", "Surface: widget\nKind: splash")
        self.assert_error(files, "only allowed on Surface: phone")

    def test_design_direction_needs_a_figma_file(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace("figma: AbC123 · Calm app\n", "")
        self.assert_error(files, "has no 'figma: <file key> · <file name>'")

    def test_figma_needs_a_file_key(self):
        """A file without its key cannot be reopened or synced (conventions 13.4)."""
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "figma: AbC123 · Calm app\n", "figma: local (no file key) · Calm app\n")
        self.assert_error(files, "has no Figma file key")

    def test_reference_needs_a_file_key(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "figma: AbC123 · Calm app\n", "figma: AbC123 · Calm app\nreference: local · Warm app · 7:8, 9:10\n")
        self.assert_error(files, "'reference: local · Warm app · 7:8, 9:10' has no Figma file key")

    def test_reference_needs_node_ids(self):
        """A reference is evidence only through the nodes it names (conventions 13.6)."""
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "figma: AbC123 · Calm app\n", "figma: AbC123 · Calm app\nreference: Ref999 · Warm app · none\n")
        self.assert_error(files, "'reference:' must read")

    def test_reference_driven_direction_is_clean(self):
        """A direction read from a reference file scans clean: product file plus reference nodes."""
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "figma: AbC123 · Calm app\n", "figma: AbC123 · Calm app\nreference: Ref999 · Warm app · 7:8, 9:10\n")
        self.assert_clean(files)

    def test_principle_needs_figma_evidence(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace("Evidence: 1:2, 3:4", "Evidence: 1:2")
        self.assert_error(files, "DD-01 needs Evidence: with at least 2 Figma node ids")

    def test_color_token_needs_a_figma_variable(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "Figma: color/surface/calm · VariableID:1:5\n", "")
        self.assert_error(files, "TOK-01 needs Figma: <variable name> · VariableID:<id>")

    def test_direction_needs_proof_screens(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(PROOF, "")
        self.assert_error(files, "has no '### Direction proof'")

    def test_proof_needs_three_screens(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "| First Insight | emotional peak | F-01 | DD-01 | 5:5 | 5:6 | pass |\n", "")
        self.assert_error(files, "Direction proof lists 2 screens")

    def test_proof_screen_needs_both_appearances(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace("| 5:3 | 5:4 |", "| 5:3 | — |")
        self.assert_error(files, "'Log': no Dark frame node id")

    def test_proof_screen_serves_a_feature_and_proves_a_principle(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "| Log | core action | F-01 | DD-01 |", "| Log | core action | PER-01 | — |")
        res = self.scan(files)
        self.assertEqual(1, res.returncode, res.stdout)
        self.assertIn("'Log': Serves must name the F", res.stdout)
        self.assertIn("'Log': Proves must cite at least one DD", res.stdout)

    def test_principle_missing_from_proof_warns(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "Evidence: 1:2, 3:4\n", "Evidence: 1:2, 3:4\n\n### DD-02 · Calm ground\nTrace: PER-01\nEvidence: 1:5, 3:6\n")
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "DD-01 speed wins", "DD-01 speed wins · DD-02 calm ground")
        res = self.scan(files)
        self.assertIn("[proof] DD-02 is not shown on any proof screen", res.stdout)

    def test_open_figma_todo_row_blocks_the_roadmap(self):
        files = build()
        todo = ("# Figma to-do\n\n## To draw\n\n| ID | What to draw | Raised by | Status |\n|---|---|---|---|\n"
                "| SCR-08 | Home · Offline · Dark and Light | mobile-logic | {} |\n")
        files["00-figma-todo.md"] = todo.format("done")
        self.assert_clean(files)
        files["00-figma-todo.md"] = todo.format("open")
        self.assert_error(files, "[figma-todo] 00-figma-todo.md: 'SCR-08 · Home · Offline · Dark and Light' is still open")

    def test_task_may_trace_a_component(self):
        files = build()
        files["02-components.md"] = (fm("02-components", ["02-design-direction"]) + "# Components\n"
                                     "\n## Components\n\n### CMP-01 · Button\nTrace: TOK-01\nFigma: 2:3\n" + tail())
        res = self.scan(files)
        self.assertEqual(0, res.returncode, res.stdout)
        self.assertIn("CMP-01 has no task in the roadmap", res.stdout)
        files["07-roadmap.md"] = files["07-roadmap.md"].replace(
            "#### PH-02.T01 · Task\nTrace: NFR-01", "#### PH-02.T01 · Task\nTrace: CMP-01", 1)
        res = self.scan(files)
        self.assertEqual(0, res.returncode, res.stdout)
        self.assertNotIn("CMP-01 has no task", res.stdout)

    def test_every_screen_needs_a_default_state(self):
        files = build()
        files[HOME] = files[HOME].replace("### WF-SCR-08.S-default · State\n", "", 1)
        self.assert_error(files, "no WF-SCR-08.S-default")

    def test_every_non_default_state_needs_an_fr(self):
        files = build()
        files[WF_HOME] = files[WF_HOME].replace(
            "### WF-SCR-08.S-default · State\n",
            "### WF-SCR-08.S-default · State\nAppearance: Dark, Light\nFrame: SCR-08 · Home · Default · Dark | SCR-08 · Home · Default · Light\nNode: 8:101 | 8:201\n\n### WF-SCR-08.S-empty · State\nAppearance: Dark, Light\nFrame: SCR-08 · Home · Empty · Dark | SCR-08 · Home · Empty · Light\nNode: 8:301 | 8:401\n", 1)
        self.assert_error(files, "WF-SCR-08.S-empty has no FR saying when it shows")
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace(
            "#### FR-001.AC1 · Saved\n", "#### FR-001.AC1 · Saved\n\nWith no entries the screen shows WF-SCR-08.S-empty.\n", 1)
        self.assert_error(files, "the map does not show WF-SCR-08.S-empty")
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace(
            "  FR_001[\"FR-001",
            "  FR_001 --> WF_SCR_08_S_empty[\"WF-SCR-08.S-empty · no entries\"]\n  FR_001[\"FR-001", 1)
        self.assert_clean(files)

    def test_logic_diagram_is_required(self):
        files = build()
        text = files["06-logic/FR-core.md"]
        files["06-logic/FR-core.md"] = text.replace("## Logic diagram", "## Map", 1)
        self.assert_error(files, "missing heading ## Logic diagram")

    def test_logic_diagram_nodes_need_real_ids(self):
        files = build()
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace(
            "flowchart TD\n", "flowchart TD\n  NODE[\"FR-099 · invented\"]\n", 1)
        self.assert_error(files, "FR-099 is not defined in the spec")

    def test_logic_diagram_must_be_mermaid(self):
        files = build()
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace(
            "```mermaid\nflowchart TD", "```text\ndigraph {", 1)
        self.assert_error(files, "needs a ```mermaid block")

    def test_logic_diagram_must_open_with_a_diagram_type(self):
        files = build()
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace(
            "flowchart TD", "boxes and arrows", 1)
        self.assert_error(files, "must start with flowchart | graph | stateDiagram | erDiagram")

    def test_data_model_needs_its_diagram(self):
        files = build()
        files["06-logic/data-model.md"] = files["06-logic/data-model.md"].replace("## Diagram", "## Map", 1)
        self.assert_error(files, "missing heading ## Diagram")

    def test_fr_declares_the_data_it_touches(self):
        files = build()
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace("Trace: SCR-08.B01\nData: DM-01\n",
                                                                           "Trace: SCR-08.B01\n", 1)
        self.assert_error(files, "needs a 'Data: DM-NN' line")

    def test_data_must_name_dm_ids(self):
        files = build()
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace("Data: DM-01", "Data: SCR-08", 1)
        self.assert_error(files, "Data must name DM ids, not SCR-08")

    def test_data_must_exist(self):
        files = build()
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace("Data: DM-01", "Data: DM-07", 1)
        self.assert_error(files, "Data names DM-07, which is not defined")

    def test_edge_with_payload_needs_an_fr(self):
        files = build()
        files["05-flows.md"] = files["05-flows.md"].replace(
            "From: ENTRY:launch\nTo: SCR-08\nNav: tab\n",
            "From: ENTRY:launch\nTo: SCR-08\nNav: tab\nCondition: none\nData: today's entry\n", 1)
        self.assert_error(files, "FL-01.E01 (carries data) has no FR")

    def test_edge_with_a_condition_needs_an_fr(self):
        files = build()
        files["05-flows.md"] = files["05-flows.md"].replace(
            "From: ENTRY:launch\nTo: SCR-08\nNav: tab\n",
            "From: ENTRY:launch\nTo: SCR-08\nNav: tab\nCondition: entry not logged yet\nData: none\n", 1)
        self.assert_error(files, "FL-01.E01 (condition) has no FR")

    def test_light_only_spec_needs_one_appearance_set(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "market: researched", "market: researched")
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "updated:", "appearances: light\nupdated:", 1)
        for rel in list(files):
            if rel.startswith("03-wireframes/WF-SCR-"):
                files[rel] = re.sub(r"(Frame: )[^|\n]*· Dark \| ", r"\1", files[rel].replace("Appearance: Dark, Light", "Appearance: Light"))
        self.assert_clean(files)

    def test_undeclared_appearance_is_an_error(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "updated:", "appearances: light\nupdated:", 1)
        self.assert_error(files, "is not declared in 02-design-direction.md appearances")

    def test_appearance_value_must_be_dark_or_light(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "updated:", "appearances: dim\nupdated:", 1)
        self.assert_error(files, "appearances 'dim' is not dark or light")

    def test_proof_needs_two_distinct_frames(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "| Today | daily anchor | F-01, PER-01 | DD-01 | 5:1 | 5:2 | pass |",
            "| Today | daily anchor | F-01, PER-01 | DD-01 | 5:1 | 5:1 | pass |", 1)
        self.assert_error(files, "reuse the same node id")

    def test_built_from_cannot_claim_a_future_version(self):
        files = build()
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace("01-prd@1.0", "01-prd@2.0", 1)
        self.assert_error(files, "built_from claims 01-prd@2.0")

    def test_layer_six_requires_approved_inputs(self):
        files = build()
        files["01-prd.md"] = files["01-prd.md"].replace("status: approved", "status: review", 1)
        self.assert_error(files, "built from 01-prd@1.0 which is review")

    def test_nfr_can_declare_that_it_carries_no_behaviour(self):
        files = build()
        res = self.scan(files)
        self.assertNotIn("NFR-01 is named by no FR", res.stdout)

    def test_ready_passes_on_a_complete_spec(self):
        res = self.scan(build(), "ready")
        self.assertEqual(0, res.returncode, res.stdout)
        self.assertIn("READY", res.stdout)

    def test_ready_blocks_without_a_roadmap(self):
        files = build()
        del files["07-roadmap.md"]
        res = self.scan(files, "ready")
        self.assertEqual(1, res.returncode, res.stdout)
        self.assertIn("NOT READY", res.stdout)
        self.assertIn("07-roadmap.md has no phases", res.stdout)

    def test_ready_blocks_on_an_unapproved_file(self):
        files = build()
        files[WF_HOME] = files[WF_HOME].replace("status: approved", "status: review", 1)
        res = self.scan(files, "ready")
        self.assertEqual(1, res.returncode, res.stdout)
        self.assertIn("03-wireframes/WF-SCR-08-home.md: review", res.stdout)

    def test_widget_needs_a_placeholder_state(self):
        files = build()
        files[WIDGET] = files[WIDGET].replace("### WF-SCR-09.S-placeholder · State", "### WF-SCR-09.S-loading · State", 1)
        self.assert_error(files, "a widget screen needs a WF.S-placeholder")

    def test_inventory_order_must_be_unique_and_increasing_as_written(self):
        files = build()
        files[INVENTORY] = files[INVENTORY].replace("| 8 | SCR-08 |", "| 7 | SCR-08 |")
        self.assert_error(files, "Order 7 is used twice")
        files = build()
        files[INVENTORY] = files[INVENTORY].replace("| 7 | SCR-07 |", "| 10 | SCR-07 |")
        self.assert_error(files, "must be written in increasing Order")

    def test_figma_todo_status_vocabulary_is_closed(self):
        files = build()
        files["00-figma-todo.md"] = ("# Figma to-do\n\n## To draw\n\n| ID | What | Raised by | Status |\n"
                                    "|---|---|---|---|\n| X-01 | Draw a thing | mobile-wireframe | planned · PH-01 |\n")
        self.assert_error(files, "status must be open|done")
        files["00-figma-todo.md"] = files["00-figma-todo.md"].replace("planned · PH-01", "open — 2 of 5 states drawn")
        self.assert_error(files, "is still open")

    def test_camera_capability_needs_its_states(self):
        files = build()
        files[HOME] = files[HOME].replace("### SCR-08.B01 · Block\nTrace: F-01\n",
                                          "### SCR-08.B01 · Block\nTrace: F-01\nCapability: camera\n", 1)
        self.assert_error(files, "declares a camera capability but has no permission or camera-* state")

    def test_figma_snapshot_verifies_claimed_nodes(self):
        files = build()
        nodes = []
        names = {**{i: f"Intro {i}" for i in range(1, 8)}, 8: "Home", 9: "Glance Widget"}
        for n, nm in names.items():
            nodes.append({"id": f"{n}:0", "name": f"SCR-{n:02d} · {nm}", "type": "SECTION"})
            for i, st in enumerate(["default"] + (["placeholder"] if n == 9 else []), 1):
                for suf, ap in (("Dark", 100), ("Light", 200)):
                    nodes.append({"id": f"{n}:{ap + i}", "name": f"SCR-{n:02d} · {nm} · {st.title()} · {suf}",
                                  "type": "FRAME", "section": f"SCR-{n:02d} · {nm}"})
            nodes.append({"id": f"{n}:9", "name": "body", "type": "FRAME"})
        nodes += [{"id": x, "name": "evidence", "type": "FRAME"} for x in ("1:2", "3:4", "5:1", "5:2", "5:3", "5:4", "5:5", "5:6")]
        with tempfile.TemporaryDirectory(prefix="mobile-trace-") as tmp:
            spec = Path(tmp) / "spec"
            for rel, text in files.items():
                p = spec / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text, encoding="utf-8")
            snap = Path(tmp) / "snapshot.json"
            snap.write_text(__import__("json").dumps(nodes), encoding="utf-8")
            res = subprocess.run([sys.executable, str(TRACE), "--spec", str(spec), "scan", "--figma", str(snap)],
                                 capture_output=True, text=True)
            self.assertEqual(0, res.returncode, res.stdout)
            files[HOME] = files[HOME].replace("Node: 8:101", "Node: 8:999", 1)
            (spec / HOME).write_text(files[HOME], encoding="utf-8")
            res = subprocess.run([sys.executable, str(TRACE), "--spec", str(spec), "scan", "--figma", str(snap)],
                                 capture_output=True, text=True)
            self.assertEqual(1, res.returncode, res.stdout)
            self.assertIn("node 8:999 is not in the Figma snapshot", res.stdout)

    def test_feedback_surface_needs_an_fr(self):
        files = build()
        files[INVENTORY] = files[INVENTORY].replace(
            "\n## Features without screens", "\n## Feedback surfaces\n\n### FBK-01 · Home · Saved\nTrace: SCR-08\n\n## Features without screens", 1)
        self.assert_error(files, "FBK-01 has no FR")

    def test_fr_needs_an_acceptance_criterion(self):
        files = build()
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace("#### FR-001.AC1 · Saved\n", "", 1)
        self.assert_error(files, "FR-001 has no acceptance criterion")

    def test_open_app_edge_needs_an_fr(self):
        files = build()
        files["06-logic/FR-core.md"] = files["06-logic/FR-core.md"].replace("Trace: FL-02.E01", "Trace: SCR-09.B01", 1)
        self.assert_error(files, "FL-02.E01 (open-app) has no FR")

    def test_sheet_needs_a_way_out(self):
        files = build()
        files["05-flows.md"] = files["05-flows.md"].replace(
            "\n### FL-02 · Widget tap", "\n#### FL-01.E02 · Open intro\nFrom: SCR-08\nTo: SCR-07\nNav: sheet\n\n### FL-02 · Widget tap", 1)
        files["05-flows.md"] = files["05-flows.md"].replace("From: SCR-07\nTo: SCR-08\nNav: push\n", "From: SCR-06\nTo: SCR-08\nNav: push\n", 1)
        self.assert_error(files, "SCR-07 is entered by modal but has no outgoing edge")

    def test_interaction_to_another_screen_needs_an_edge(self):
        files = build()
        files[WF_HOME] = files[WF_HOME].replace(
            "\n## Interactions\n\nText.\n",
            "\n## Interactions\n\n| Control | Gesture | Result |\n|---|---|---|\n| settings | tap | → SCR-03 |\n", 1)
        self.assert_error(files, "interaction 'settings' opens SCR-03 but no FL.E goes SCR-08 → SCR-03")

    def test_screen_needs_a_name_matching_the_inventory(self):
        files = build()
        files[HOME] = files[HOME].replace("Name: Home\n", "")
        self.assert_error(files, "SCR-08 needs Name:")
        files = build()
        files[INVENTORY] = files[INVENTORY].replace("| Home |", "| Today |")
        self.assert_error(files, "SCR-08 Name 'Home' differs from the inventory ('Today')")

    def test_largest_text_is_a_check_not_a_state(self):
        files = build()
        files[HOME] = files[HOME].replace(
            "### WF-SCR-08.S-default · State\n",
            "### WF-SCR-08.S-default · State\nAppearance: Dark, Light\nFrame: SCR-08 · Home · Default · Dark | SCR-08 · Home · Default · Light\nNode: 8:101 | 8:201\n\n### WF-SCR-08.S-largest-text · Largest Text\nAppearance: Dark, Light\nFrame: SCR-08 · Home · Largest Text · Dark | SCR-08 · Home · Largest Text · Light\nNode: 8:301 | 8:401\n", 1)
        self.assert_error(files, "'largest-text' is a 4c check, not a state")

    def test_state_frame_follows_the_naming_rule(self):
        files = build()
        files[HOME] = files[HOME].replace("SCR-08 · Home · Default · Dark", "Home dark")
        self.assert_error(files, "no frame named 'SCR-08 · Home · <State> · Dark' for default/Dark")

    def test_state_needs_a_node_id(self):
        files = build()
        files[HOME] = files[HOME].replace("Node: 8:101 | 8:201", "Node: node-1 | node-2")
        self.assert_error(files, "default has no Figma node id for every declared appearance")

    def test_copy_keys_follow_area_screen_element(self):
        files = build()
        files[HOME] = files[HOME].replace("| screen.home.title |", "| Home title |")
        self.assert_error(files, "key 'Home title' must read area.screen.element")

    def test_wireframe_needs_a_figma_index(self):
        files = build()
        files[WF_HOME] = files[WF_HOME].replace("| body | — | 8:9 |", "| body | — | — |").replace(
            "| Section `SCR-08 · Home` | — | 8:0 |", "| Section `SCR-08 · Home` | — | — |")
        self.assert_error(files, "## Figma index has no row with a node id")

    def test_screen_needs_direction_check(self):
        files = build()
        key = HOME
        files[key] = files[key].replace("## Direction check", "## Notes")
        self.assert_error(files, "missing heading ## Direction check")

    def test_direction_check_must_cite_a_dd(self):
        files = build()
        key = WF_HOME
        files[key] = files[key].replace("| DD-01 | one tap |", "| — | one tap |")
        self.assert_error(files, "Direction check cites no DD")

    def test_built_from_must_list_design_direction(self):
        files = build()
        key = WF_WIDGET
        files[key] = files[key].replace("  - 02-design-direction@1.0\n", "")
        self.assert_error(files, "built_from must list 02-design-direction")

    def test_open_cr_on_approved_file_is_an_error(self):
        files = build()
        files["00-change-requests.md"] = ("# Change requests\n\n## Change requests\n\n### CR-01 · Fix F-01\n"
                                          "Raised-by: mobile-screens\nAffects: F-01\nStatus: open\n")
        self.assert_error(files, "[CR] CR-01 is open and affects F-01")

    def test_gate_fails_on_open_cr(self):
        files = build()
        files["00-change-requests.md"] = ("# Change requests\n\n## Change requests\n\n### CR-01 · Fix F-01\n"
                                          "Raised-by: mobile-screens\nAffects: F-01\nStatus: open\n")
        res = self.scan(files, "gate", "01-prd")
        self.assertEqual(1, res.returncode, res.stdout)
        self.assertIn("must accept or reject it first", res.stdout)

    def test_onboarding_needs_seven_to_thirteen_screens(self):
        self.assert_error(build(n_onb=6), "6 onboarding screens")
        self.assert_error(build(n_onb=14), "14 onboarding screens")
        self.assert_clean(build(n_onb=13))

    def test_home_is_required(self):
        files = build()
        files[HOME] = files[HOME].replace("Kind: home", "Kind: main")
        self.assert_error(files, "no iPhone screen has Kind: home")

    def test_main_screen_before_home_fails(self):
        files = build()
        key = "03-wireframes/WF-SCR-07-intro-7.md"
        files[key] = files[key].replace("Kind: onboarding", "Kind: main")
        self.assert_error(files, "main screen SCR-07 comes before home SCR-08 in the inventory")

    def test_order_comes_from_the_inventory_column(self):
        files = build()
        files[INVENTORY] = files[INVENTORY].replace("| 8 | SCR-08 |", "| 0 | SCR-08 |")
        self.assert_error(files, "home SCR-08 must be the inventory row right after the last onboarding screen")
        files = build()
        files[INVENTORY] = files[INVENTORY].replace("| Order |", "| Step |")
        self.assert_error(files, "needs a '## Screen inventory' table with Order and Name columns")

    def test_late_splash_is_ordered_by_the_inventory(self):
        files = build()
        rel, text = doc(10, "splash", "Splash", "Trace: F-01\nKind: splash\nStatus: active\n", "Trace: F-01\nStatic: true\n")
        files[rel] = text
        files[INVENTORY] = files[INVENTORY].replace("|---|---|---|---|\n", "|---|---|---|---|\n| 0 | SCR-10 | Splash | — |\n")
        files["05-flows.md"] = files["05-flows.md"].replace(
            "From: ENTRY:first-launch\nTo: SCR-01\nNav: replace\n",
            "From: ENTRY:first-launch\nTo: SCR-10\nNav: replace\n\n#### FL-03.E20 · Splash done\nFrom: SCR-10\nTo: SCR-01\nNav: replace\n")
        self.assert_clean(files)

    def test_wireframe_file_slug_comes_from_the_screen_name(self):
        files = build()
        files["03-wireframes/WF-SCR-08.md"] = files.pop(WF_HOME).replace(
            "spec: 03-wireframes/WF-SCR-08-home", "spec: 03-wireframes/WF-SCR-08")
        self.assert_error(files, "rename to 03-wireframes/WF-SCR-08-home.md")

    def test_image_slot_needs_an_asset(self):
        files = build()
        key = "03-wireframes/WF-SCR-01-intro-1.md"
        files[key] = files[key].replace("· image · AST-01 ·", "· image ·")
        self.assert_error(files, "image slot without an AST-NN")

    def test_image_slot_needs_a_known_surface(self):
        files = build()
        key = "03-wireframes/WF-SCR-01-intro-1.md"
        files[key] = files[key].replace("· surface: onb-hero", "")
        self.assert_error(files, "image slot without a surface code")
        files = build()
        files[key] = files[key].replace("surface: onb-hero", "surface: banner")
        self.assert_error(files, "unknown surface 'banner'")

    def test_asset_needs_spec_line(self):
        files = build()
        key = "04-screens/_assets.md"
        files[key] = files[key].replace("9:19.5 · 402 × 874 pt (@3x 1206 × 2622 px) · SCR-01\n", "")
        self.assert_error(files, "AST-01 needs one line `<aspect> · <size> · SCR-NN`")

    def test_asset_spec_line_parts(self):
        files = build()
        key = "04-screens/_assets.md"
        files[key] = files[key].replace("9:19.5 · 402 × 874 pt (@3x 1206 × 2622 px) · SCR-01", "5:4 · 402 × 874 · SCR-01")
        self.assert_error(files, "aspect '5:4' is invalid")
        self.assert_error(files, "AST-01 size needs px and the 3× pixel size")

    def test_asset_fields_are_rejected(self):
        files = build()
        key = "04-screens/_assets.md"
        files[key] = files[key].replace("9:19.5 · 402 × 874 pt (@3x 1206 × 2622 px) · SCR-01\n", "Placed-on: SCR-01\n9:19.5 · 402 × 874 pt (@3x 1206 × 2622 px) · SCR-01\n")
        self.assert_error(files, "AST-01 needs one line")

    def test_figma_asset_has_free_aspect_and_no_prompt(self):
        files = build()
        key = "04-screens/_assets.md"
        start = files[key].index("Source: generated")
        end = files[key].index("\n## Self-check")
        files[key] = (files[key][:start] + "Source: figma 40:2\n321:181 · 321 × 181 pt (@3x 963 × 543 px) · SCR-01\n"
                      + files[key][end:])
        self.assert_clean(files)

    def test_asset_needs_a_source(self):
        files = build()
        key = "04-screens/_assets.md"
        files[key] = files[key].replace("Source: generated\n", "")
        self.assert_error(files, "AST-01 needs Source: figma <node id> | generated")

    def test_asset_hex_must_come_from_the_palette(self):
        files = build()
        key = "04-screens/_assets.md"
        files[key] = files[key].replace("with ink #1A1918", "with ink #123456")
        self.assert_error(files, "outside the confirmed Imagery palette: #123456")

    def test_asset_prompt_needs_hex(self):
        files = build()
        key = "04-screens/_assets.md"
        files[key] = files[key].replace("on a solid ground #FAF6F0 with ink #1A1918, spanning", "on a warm cream ground, spanning")
        self.assert_error(files, "AST-01 prompt names no hex colour")

    def test_asset_prompt_needs_screen_ground(self):
        files = build()
        key = "04-screens/_assets.md"
        files[key] = files[key].replace("on a solid ground #FAF6F0 with ink #1A1918, spanning", "in ink #1A1918, spanning")
        self.assert_error(files, "AST-01 prompt does not name the screen ground (#faf6f0)")

    def test_asset_needs_negative_block(self):
        files = build()
        key = "04-screens/_assets.md"
        files[key] = files[key].replace("\n```negative\ntext, letters, logos\n```\n", "")
        self.assert_error(files, "AST-01 is missing its ```negative block")

    def test_prompt_must_state_coverage(self):
        files = build()
        key = "04-screens/_assets.md"
        files[key] = files[key].replace(", spanning 90 percent of the width", "")
        self.assert_error(files, "AST-01 prompt states no coverage")

    def test_prompt_must_not_ask_for_transparency(self):
        files = build()
        key = "04-screens/_assets.md"
        files[key] = files[key].replace("scene on a solid ground #FAF6F0", "scene with transparent background on #FAF6F0", 1)
        self.assert_error(files, "AST-01 prompt asks for 'transparent' in words")

    def test_foundation_tables_are_required(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace("### Spacing scale", "### Spacing")
        self.assert_error(files, "has no '### Spacing scale' table")

    def test_foundation_contrast_is_computed(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "| #1A1918 | #F5F5F7 | color.surface.calm | 4.5 |", "| #C9C4BE | #F5F5F7 | color.surface.calm | 4.5 |")
        self.assert_error(files, "color.text.primary on color.surface.calm (light)")

    def test_color_token_needs_a_palette_row(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "| color.surface.calm | ground |", "| color.surface.base | ground |").replace(
            "color.surface.calm | 4.5", "color.surface.base | 4.5")
        self.assert_error(files, "TOK-01 color.surface.calm has no row in ### Color palette")

    def test_layout_metrics_need_touch_target(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace("| Touch target | 44 pt |", "| Touch target | 40 pt |")
        self.assert_error(files, "Touch target must be at least 44 px")

    def test_odd_spacing_is_a_warning(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace("| space.m | 16 |", "| space.m | 15 |")
        res = self.scan(files)
        self.assertEqual(0, res.returncode, res.stdout)
        self.assertIn("15 px is odd", res.stdout)

    def test_spacing_must_ascend(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace("| space.m | 16 |", "| space.m | 6 |")
        self.assert_error(files, "Spacing scale space.m: values must be px and ascending")

    def test_imagery_palette_comes_from_color_palette(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "- ground #FAF6F0 · ink #1A1918", "- ground #FAF6F0 · ink #222222")
        self.assert_error(files, "Imagery palette uses hex values that are not in ### Color palette: #222222")

    def test_direction_brief_names_every_dd(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "- Principles: DD-01 speed wins", "- Principles: speed wins")
        self.assert_error(files, "Direction brief misses DD-01")

    def test_direction_check_needs_vocabulary_line(self):
        files = build()
        files[HOME] = files[HOME].replace("- Vocabulary: PRD §8 words only\n", "")
        self.assert_error(files, "has no 'Vocabulary: PRD §8' line")

    def test_reference_files_are_not_spec_files(self):
        res = self.scan(build())
        self.assertNotIn("[file]", res.stdout)

    def test_next_id_knows_kpi(self):
        res = self.scan(build(), "next-id", "KPI")
        self.assertEqual("KPI-02", res.stdout.strip())


class ShippedSpecSkills(unittest.TestCase):
    def test_shared_copies_match_master(self):
        for s in SPEC_SKILLS:
            for rel, master in (("scripts/trace.py", TRACE), ("references/spec-conventions.md",
                                                             SHARED / "spec-conventions.md")):
                copy = SKILLS / s / rel
                self.assertTrue(copy.is_file(), f"{s}/{rel} missing — run tools/ios-spec-shared/sync.sh")
                self.assertEqual(master.read_bytes(), copy.read_bytes(),
                                 f"{s}/{rel} drifted from the master — run tools/ios-spec-shared/sync.sh")

    def test_surface_codes_match_the_catalogue(self):
        text = (SKILLS / "mobile-app-imagery" / "references" / "surfaces.md").read_text()
        table = text.split("## 1. Quick table", 1)[1].split("## 2.", 1)[0]
        codes = set(re.findall(r"^\| `([a-z-]+)` \|", table, re.M)) - {"loading"}
        self.assertEqual(trace.SURFACES, codes)

    def test_ddg_fallback_ships_executable(self):
        ddg = SKILLS / "mobile-prd" / "scripts" / "ddg.sh"
        self.assertTrue(ddg.is_file())
        self.assertTrue(os.access(ddg, os.X_OK))

    def test_templates_carry_required_headings(self):
        templates = {
            "market": "mobile-prd/assets/00-market.template.md",
            "prd": "mobile-prd/assets/01-prd.template.md",
            "dd": "mobile-design-direction/assets/02-design-direction.template.md",
            "components": "mobile-design-direction/assets/02-components.template.md",
            "inventory": "mobile-wireframe/assets/_inventory.template.md",
            "wireframe": "mobile-wireframe/assets/WF.template.md",
            "flows": "mobile-flow/assets/05-flows.template.md",
            "fr": "mobile-logic/assets/FR.template.md",
            "datamodel": "mobile-logic/assets/data-model.template.md",
            "roadmap": "mobile-roadmap/assets/07-roadmap.template.md",
            "assets": "mobile-screens/assets/_assets.template.md",
            "cr": "mobile-trace/assets/00-change-requests.template.md",
        }
        for kind, rel in templates.items():
            text = (SKILLS / rel).read_text(encoding="utf-8")
            found = set(re.findall(r"(?m)^## (.+?)\s*$", text))
            need = trace.REQUIRED_HEADINGS[kind] + trace.TARGET_HEADINGS.get(kind, [])
            missing = [h for h in need if h not in found]
            self.assertEqual([], missing, f"{rel} lacks required headings")

    def test_spec_and_ui_skills_are_english(self):
        vietnamese = re.compile(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹĂÂĐÊÔƠƯ]")
        hits = []
        for s in SPEC_SKILLS + UI_SKILLS:
            for f in sorted((SKILLS / s).rglob("*")):
                if f.is_file() and f.suffix in (".md", ".py", ".json", ".sh"):
                    for n, line in body_lines(f):
                        if vietnamese.search(line):
                            hits.append(f"{f.relative_to(SKILLS)}:{n}")
                            break
        self.assertEqual([], hits, "non-English text left in spec or UI skills")


if __name__ == "__main__":
    unittest.main()
