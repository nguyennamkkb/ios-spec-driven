"""Wireframe research-enrichment contract (task 019).

The wireframe skill ships into customer projects, so it must be
self-contained (no repo-local paths) and every inlined number must be
present verbatim. Upstream alignment (Design Direction + Feature Screen)
is a mandatory, checkable step — not prose advice.
"""

import unittest
from pathlib import Path


CONTENT = (
    Path(__file__).resolve().parents[1]
    / "src"
    / "ios_spec_driven_installer"
    / "templates"
    / "content"
)
WF_SKILL = CONTENT / "skills" / "project-docs-wireframes" / "SKILL.md"


def read(relative_path: str) -> str:
    return (CONTENT / relative_path).read_text(encoding="utf-8")


class WireframeSelfContainedTests(unittest.TestCase):
    def test_no_repo_local_paths_in_shipped_skill(self):
        """A shipped skill with a research/ or docs/ path is a dead
        reference in the customer's project."""
        skill_dir = CONTENT / "skills" / "project-docs-wireframes"
        bad = [
            f"{p.relative_to(CONTENT)}:{i} {line.strip()[:80]}"
            for p in sorted(skill_dir.rglob("*"))
            if p.is_file()
            for i, line in enumerate(
                p.read_text(encoding="utf-8").splitlines(), 1
            )
            if "research/" in line or "docs/" in line
        ]
        self.assertEqual([], bad)


class UpstreamAnchorTests(unittest.TestCase):
    def test_upstream_anchor_is_mandatory_before_composition(self):
        skill = WF_SKILL.read_text(encoding="utf-8")
        self.assertIn("Upstream Anchor", skill)
        self.assertIn("MANDATORY before", skill)
        self.assertIn("WF → FS:", skill)
        self.assertIn("FS → WF:", skill)
        self.assertIn("DD → WF:", skill)
        self.assertIn("Owner F-XXX", skill)
        self.assertIn("trace table", skill)
        self.assertIn("WF coverage", skill)
    def test_forbidden_inputs_are_named(self):
        skill = WF_SKILL.read_text(encoding="utf-8")
        self.assertIn("FORBIDDEN inputs", skill)
        self.assertIn("§§4–5", skill)

    def test_two_way_alignment_is_in_p10_and_output_contract(self):
        skill = WF_SKILL.read_text(encoding="utf-8")
        self.assertIn("two-way", skill)
        self.assertIn("WF coverage", skill)


class ResearchNumbersTests(unittest.TestCase):
    NUMBERS = (
        "24×24",
        "44×44",
        "48×48",
        "60×60",
        "7.5mm",
        "1cm",
        "11mm",
        "400ms",
        "4.5:1",
        "3:1",
        "200%",
        "4 chunks",
        "44–48 dp/pt",
    )

    def test_numbers_are_inlined_in_skill(self):
        skill = WF_SKILL.read_text(encoding="utf-8")
        for number in self.NUMBERS:
            self.assertIn(number, skill)

    def test_lower_confidence_and_unknown_are_explicit(self):
        skill = WF_SKILL.read_text(encoding="utf-8")
        self.assertIn("LOWER CONFIDENCE", skill)
        self.assertIn("UNKNOWN", skill)
        self.assertIn("never invent", skill)

    def test_external_sources_are_cited(self):
        skill = WF_SKILL.read_text(encoding="utf-8")
        for source in (
            "WCAG 2.2 SC 2.5.8",
            "WCAG 2.2 SC 2.5.5",
            "Apple HIG",
            "Material Design",
            "Microsoft Learn",
            "NN/g",
            "Hoober",
            "Cowan",
        ):
            self.assertIn(source, skill)

    def test_gate_record_cites_law(self):
        skill = WF_SKILL.read_text(encoding="utf-8")
        self.assertIn("cites its research law", skill)

    def test_templates_carry_the_numbers(self):
        wireframes = read("skills/project-docs-wireframes/references/Wireframes.md")
        self.assertIn("Touch-target row per screen", wireframes)
        self.assertIn("Upstream Anchor trace table", wireframes)
        patterns = read("skills/project-docs-wireframes/references/_app-wide-patterns.md")
        self.assertIn("Research-backed touch ladder", patterns)
        self.assertIn("4.5:1", patterns)
        components = read("skills/project-docs-wireframes/references/_common-components.md")
        self.assertIn("Link / CTA Color Discipline", components)


if __name__ == "__main__":
    unittest.main()
