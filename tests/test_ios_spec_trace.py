"""ios-trace (tools/ios-spec-shared/trace.py) and the ios-* spec skills that ship it.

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
SPEC_SKILLS = ["ios-prd", "ios-design-direction", "ios-screens", "ios-wireframe",
               "ios-flow", "ios-logic", "ios-roadmap", "ios-trace"]
UI_SKILLS = ["ios-spec", "mobile-ui-master", "mobile-ux-fundamentals", "apple-design-iphone", "apple-design-ipad",
             "apple-design-watch", "apple-design-widget", "apple-design-iphone-duo", "liquid-glass-design",
             "pinterest-scout", "icon-scout", "generating-oneshot-image-prompts", "mcp-figma",
             "figma-layout-scout", "q-motion-scout", "swiftui-animation"]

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


def heads(*names):
    return "".join(f"\n## {n}\n\nText.\n" for n in names)


DIRECTION_CHECK = "\n## Direction check\n\n| DD | How this file honours it |\n|---|---|\n| DD-01 | one tap |\n"


def phases(n_mvp=13, n_later=2):
    out = []
    for i in range(1, n_mvp + n_later + 1):
        rel = "MVP" if i <= n_mvp else "v1.1"
        dep = f"Depends: PH-{i - 1:02d}\n" if i > 1 else ""
        task = {1: "FR-001", n_mvp + 1: "FR-002"}.get(i, "NFR-01")
        out.append(f"### PH-{i:02d} · Phase {i}\nRelease: {rel}\n{dep}QPlan: L2\n\n"
                   f"#### PH-{i:02d}.T01 · Task\nTrace: {task}\n")
    return "\n".join(out)


def build(market=True):
    prd_fm = fm("01-prd").replace("updated:", f"market: {'researched' if market else 'skipped'}\n"
                                               "targets: iphone, widget\nupdated:")
    per_trace = "Trace: MKT-01\n" if market else ""
    f1_trace = "MKT-01, PER-01" if market else "PER-01"
    kpi = "KPI: KPI-01\n" if market else ""
    files = {
        "01-prd.md": prd_fm + "# PRD\n" + heads("1. Overview", "2. Target platforms") +
        f"\n## 3. Personas\n\n### PER-01 · Busy parent\n{per_trace}Status: active\n"
        f"\n## 4. Features\n\n### F-01 · Quick log\nTrace: {f1_trace}\nPriority: Must\nRelease: MVP\n{kpi}"
        "\n### F-02 · Glance widget\nTrace: PER-01\nPriority: Should\nRelease: v1.1\nTarget: widget\n"
        "\n## 5. Non-functional requirements\n\n### NFR-01 · Minimum iOS\nTrace: PER-01\n" +
        heads("6. Release plan", "7. Out of scope", "Open questions") + tail(),
        "02-design-direction.md": fm("02-design-direction", ["01-prd"]) + "# DD\n" +
        heads("1. Brand spirit") + "\n## 2. Visual positioning\n\n"
        "informed-by: references/visual-research/b1-direction-calm/ANALYSIS.md#G1\n" +
        "\n## 3. Design principles\n\n### DD-01 · Speed wins\nTrace: PER-01\n"
        "\n## 4. Design tokens\n\n### TOK-01 · color.surface.calm\nTrace: DD-01\n" +
        heads("5. Motion and feedback", "6. Accessibility", "7. Platform targets", "Open questions") + tail(),
        "03-screens/_inventory.md": fm("03-screens/_inventory", ["01-prd"]) + "# Inventory\n" +
        heads("Splash and onboarding", "Screen inventory") +
        "\n## F → SCR matrix\n\n| SCR-01 | F-01 |\n| SCR-02 | F-02 |\n" +
        heads("Features without screens", "Other targets") + tail(),
        "03-screens/SCR-01-home.md": fm("03-screens/SCR-01-home", ["01-prd", "02-design-direction"]) +
        "# SCR-01 · Home\nTrace: F-01\n" + heads("Goal", "Usage context") +
        "\n## Functional blocks\n\n### SCR-01.B01 · Log button\nTrace: F-01\n" +
        "\n## Implementation options\n\ninformed-by: references/visual-research/b2-pattern-log/ANALYSIS.md#G1\n" +
        heads("Delight moments", "Edge cases") + DIRECTION_CHECK + tail(),
        "03-screens/SCR-02-widget.md": fm("03-screens/SCR-02-widget", ["01-prd", "02-design-direction"]) +
        "# SCR-02 · Today widget\nTrace: F-02\nSurface: widget\n" + heads("Goal", "Usage context") +
        "\n## Functional blocks\n\n### SCR-02.B01 · Today count\nTrace: F-02\n" +
        "\n## Implementation options\n\ninformed-by: references/visual-research/b2-pattern-log/ANALYSIS.md#G1\n" +
        heads("Delight moments", "Edge cases") + DIRECTION_CHECK + tail(),
        "05-flows.md": fm("05-flows", ["01-prd"]) + "# Flows\n" +
        heads("1. Entry points", "2. Navigation structure") +
        "\n## 3. Flows\n\n### FL-01 · Daily log\nTrace: F-01\n\n#### FL-01.E01 · Open app\n"
        "From: ENTRY:launch\nTo: SCR-01\nNav: tab\n"
        "\n### FL-02 · Widget tap\nTrace: F-02\n\n#### FL-02.E01 · Tap widget\nFrom: SCR-02\nTo: SCR-01\nNav: open-app\n" +
        heads("4. Overall map") + tail(),
        "06-logic/FR-core.md": fm("06-logic/FR-core", ["01-prd"]) + "# FR\n"
        "\n## Requirements\n\n### FR-001 · Save entry\nTrace: SCR-01.B01\n\n#### FR-001.AC1 · Saved\n"
        "\n### FR-002 · Widget count\nTrace: SCR-02.B01\n\n#### FR-002.AC1 · Count\n" + tail(),
        "06-logic/data-model.md": fm("06-logic/data-model", ["01-prd"]) + "# Data\n"
        "\n## Entities\n\n### DM-01 · Entry\nTrace: FR-001\n" + heads("Storage") + tail(),
        "07-roadmap.md": fm("07-roadmap", ["01-prd"]) + "# Roadmap\n" +
        heads("1. Overview", "2. Dependency graph") + "\n## 3. Phases\n\n" + phases() +
        heads("4. Risks") + tail(),
    }
    pr = "references/visual-research/b2-pattern-log/"
    files[pr + "SELECTION.md"] = ("# Selection\n\n| File | Verdict | pin_url | Collected | Reason |\n|---|---|---|---|---|\n"
                                  "| log_01_a.jpg | KEEP | https://pinterest.com/pin/2 | 2026-10-18 | one-tap log |\n")
    files[pr + "ANALYSIS.md"] = ("# Analysis\n\n## PATTERN 01 — log_01_a.jpg — https://pinterest.com/pin/2 — collected 2026-10-18\n"
                                 "Serves: F-01\n\n## GROUPING — 2-4 groups\n- Group G1 \"One tap\": members 01\nVerdict: G1 chosen\n")
    vr = "references/visual-research/b1-direction-calm/"
    files[vr + "SELECTION.md"] = ("# Selection\n\n| File | Verdict | pin_url | Collected | Reason |\n|---|---|---|---|---|\n"
                                  "| calm_01_a.jpg | KEEP | https://pinterest.com/pin/1 | 2026-10-18 | quiet hierarchy |\n")
    files[vr + "ANALYSIS.md"] = ("# Analysis\n\n## KEEP 01 — calm_01_a.jpg — https://pinterest.com/pin/1 — collected 2026-10-18\n"
                                 "Archetype: tracker\n\n## GROUPING — 2-4 groups\n"
                                 "- Group G1 \"Quiet\": members 01 — thesis calm\nVerdict: G1 chosen\n")
    for n, state in ((1, "default"), (2, "placeholder")):
        files[f"04-wireframes/WF-SCR-0{n}.md"] = (
            fm(f"04-wireframes/WF-SCR-0{n}", ["02-design-direction"]) + f"# WF-SCR-0{n} · Wireframe\nTrace: SCR-0{n}, DD-01\n"
            + heads("References", "Layout regions") + "\n## Content slots\n\nUses TOK-01.\n"
            + heads("Interactions") + f"\n## States\n\n### WF-SCR-0{n}.S-{state} · State\n"
            + heads("Adaptivity") + DIRECTION_CHECK + tail())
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
        with tempfile.TemporaryDirectory(prefix="ios-trace-") as tmp:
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
        self.assert_error(files, "targets must include iphone")

    def test_unknown_target_fails(self):
        files = build()
        files["01-prd.md"] = files["01-prd.md"].replace("targets: iphone, widget", "targets: iphone, widget, tv")
        self.assert_error(files, "unknown target 'tv'")

    def test_optional_target_needs_a_surface(self):
        files = build()
        files["03-screens/SCR-02-widget.md"] = files["03-screens/SCR-02-widget.md"].replace("Surface: widget\n", "")
        self.assert_error(files, "no SCR has Surface: widget")

    def test_surface_must_be_declared(self):
        files = build()
        files["03-screens/SCR-02-widget.md"] = files["03-screens/SCR-02-widget.md"].replace(
            "Surface: widget", "Surface: watch")
        self.assert_error(files, "Surface 'watch' is not declared")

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
        files["03-screens/SCR-02-widget.md"] = files["03-screens/SCR-02-widget.md"].replace(
            "Surface: widget", "Surface: widget\nKind: splash")
        self.assert_error(files, "only allowed on Surface: iphone")

    def test_design_direction_must_cite_visual_research(self):
        files = build()
        files["02-design-direction.md"] = files["02-design-direction.md"].replace(
            "informed-by: references/visual-research/b1-direction-calm/ANALYSIS.md#G1\n", "")
        self.assert_error(files, "cites no references/visual-research")

    def test_cited_batch_must_exist(self):
        files = build()
        for k in [k for k in files if k.startswith("references/")]:
            del files[k]
        self.assert_error(files, "is cited but does not exist")

    def test_batch_needs_a_keep_row(self):
        files = build()
        key = "references/visual-research/b1-direction-calm/SELECTION.md"
        files[key] = files[key].replace("KEEP", "DROP")
        self.assert_error(files, "has no KEEP row")

    def test_batch_needs_a_grouping_verdict(self):
        files = build()
        key = "references/visual-research/b1-direction-calm/ANALYSIS.md"
        files[key] = files[key].replace("Verdict: G1 chosen\n", "")
        self.assert_error(files, "ending in 'Verdict:'")

    def test_screen_must_cite_pattern_research(self):
        files = build()
        key = "03-screens/SCR-01-home.md"
        files[key] = files[key].replace("informed-by: references/visual-research/b2-pattern-log/ANALYSIS.md#G1\n", "")
        self.assert_error(files, "run the pattern research")

    def test_screen_needs_direction_check(self):
        files = build()
        key = "03-screens/SCR-01-home.md"
        files[key] = files[key].replace("## Direction check", "## Notes")
        self.assert_error(files, "missing heading ## Direction check")

    def test_direction_check_must_cite_a_dd(self):
        files = build()
        key = "04-wireframes/WF-SCR-01.md"
        files[key] = files[key].replace("| DD-01 | one tap |", "| — | one tap |")
        self.assert_error(files, "Direction check cites no DD")

    def test_built_from_must_list_design_direction(self):
        files = build()
        key = "04-wireframes/WF-SCR-02.md"
        files[key] = files[key].replace("  - 02-design-direction@1.0\n", "")
        self.assert_error(files, "built_from must list 02-design-direction")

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

    def test_ddg_fallback_ships_executable(self):
        ddg = SKILLS / "ios-prd" / "scripts" / "ddg.sh"
        self.assertTrue(ddg.is_file())
        self.assertTrue(os.access(ddg, os.X_OK))

    def test_templates_carry_required_headings(self):
        templates = {
            "market": "ios-prd/assets/00-market.template.md",
            "prd": "ios-prd/assets/01-prd.template.md",
            "dd": "ios-design-direction/assets/02-design-direction.template.md",
            "inventory": "ios-screens/assets/_inventory.template.md",
            "screen": "ios-screens/assets/SCR.template.md",
            "wireframe": "ios-wireframe/assets/WF.template.md",
            "flows": "ios-flow/assets/05-flows.template.md",
            "fr": "ios-logic/assets/FR.template.md",
            "datamodel": "ios-logic/assets/data-model.template.md",
            "roadmap": "ios-roadmap/assets/07-roadmap.template.md",
            "cr": "ios-trace/assets/00-change-requests.template.md",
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
                    for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                        if vietnamese.search(line):
                            hits.append(f"{f.relative_to(SKILLS)}:{n}")
                            break
        self.assertEqual([], hits, "non-English text left in spec or UI skills")


if __name__ == "__main__":
    unittest.main()
