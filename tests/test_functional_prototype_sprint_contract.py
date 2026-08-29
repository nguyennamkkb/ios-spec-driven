import json
import unittest
from pathlib import Path


CONTENT = (
    Path(__file__).resolve().parents[1]
    / "src"
    / "ios_spec_driven_installer"
    / "templates"
    / "content"
)


def read(relative_path: str) -> str:
    return (CONTENT / relative_path).read_text(encoding="utf-8")


class FunctionalPrototypeSprintContractTests(unittest.TestCase):
    def test_step5_requires_prototype_evidence_before_wf_allocation(self):
        wireframes = read("skills/project-docs-wireframes/SKILL.md")

        self.assertIn("Functional Prototype Sprint", wireframes)
        self.assertIn("Function Visibility Matrix", wireframes)
        self.assertIn("Remove 30% Stress Test", wireframes)
        self.assertIn("Power User Stress Test", wireframes)
        self.assertIn('prototype_review_status = "passed"', wireframes)
        self.assertIn("Do NOT allocate WF-XXX", wireframes)

    def test_state_tracks_resumable_prototype_target(self):
        state = json.loads(read("doc-templates/project-docs-state.json.template"))
        pencil = state["pencil"]

        self.assertEqual(pencil["prototype_status"], "pending")
        self.assertEqual(pencil["prototype_review_status"], "pending")

    def test_renderer_has_dedicated_neutral_prototype_protocol(self):
        renderer = read("skills/mobile-ui-pencil-renderer/SKILL.md")
        protocol = read(
            "skills/mobile-ui-pencil-renderer/references/prototype-rendering.md"
        )
        naming = read("skills/mobile-ui-pencil-renderer/references/pencil-naming.md")

        self.assertIn("--prototype", renderer)
        self.assertIn("Functional Prototype Evidence Check", renderer)
        self.assertIn("sequential frames", protocol)
        self.assertIn("EI-XXX / Prototype-A / P0", naming)
        self.assertIn("Do not create `PT-XXX`, `PROTO-XXX`, or `FP-XXX`", naming)

    def test_wireframe_artifact_persists_full_prototype_reasoning(self):
        wireframes = read("skills/project-docs-wireframes/SKILL.md")

        # §A-G structure is defined inline in wireframes skill §5.2 (skeleton merged into skill)
        self.assertIn("**A. Domain + Source EI**", wireframes)
        self.assertIn("**B. Divergent Composition Concepts**", wireframes)
        self.assertIn("**C. Pencil Low-Fi Evidence**", wireframes)
        self.assertIn("**D. Functional Prototype Sprint**", wireframes)
        self.assertIn("**E. Prototype Comparison**", wireframes)
        self.assertIn("**F. UX Direction Gate**", wireframes)
        self.assertIn("**G. Approved Wireframes**", wireframes)
        self.assertIn("Function Visibility Matrix", wireframes)
        self.assertIn("Remove 30% Stress Test", wireframes)
        self.assertIn("Power User Stress Test", wireframes)

    def test_manifest_and_review_keep_prototype_evidence_distinct(self):
        manifest = read(
            "skills/mobile-ui-pencil-renderer/templates/pencil-manifest.md"
        )
        master = read("skills/mobile-ui-master-skill/SKILL.md")

        self.assertIn("## Functional Prototype Evidence", manifest)
        self.assertIn("prototype | Functional Prototype Evidence Check", manifest)
        self.assertIn("review_target = lowfi | prototype | highfi", master)
        self.assertIn("Functional Prototype Evidence Check", master)
        self.assertIn("does not add a new weighted gate", master)


if __name__ == "__main__":
    unittest.main()
