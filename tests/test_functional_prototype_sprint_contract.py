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
        self.assertIn("holds comparison and WF allocation", wireframes)
        self.assertIn("Do NOT allocate WF-XXX", wireframes)

    def test_state_tracks_resumable_prototype_target(self):
        state = json.loads(read("skills/project-docs-contract/references/project-docs-state.json.template"))
        design = state["design_direction"]
        featurescreen = state["featurescreen"]

        self.assertEqual(state["$schema_version"], "project-docs-state-v5")
        self.assertIsNone(design["concept_direction"])
        self.assertNotIn("ui_strategy", design)
        self.assertEqual(featurescreen["status"], "pending")
        self.assertNotIn("screens", featurescreen)
        self.assertNotIn("migration", state)

    def test_doc_artifact_prototype_protocol(self):
        wireframes = read("skills/project-docs-wireframes/SKILL.md")

        self.assertIn("Functional Prototype substance review", wireframes)
        self.assertIn("EI-XXX / Prototype-A / P0", wireframes)
        self.assertIn("Function Visibility Matrix", wireframes)
        self.assertIn("holds comparison and WF allocation", wireframes)

    def test_wireframe_artifact_persists_full_prototype_reasoning(self):
        wireframes = read("skills/project-docs-wireframes/SKILL.md")

        # §A-G structure is defined inline in wireframes skill §5.2 (skeleton merged into skill)
        self.assertIn("**A. Domain + Sources**", wireframes)
        self.assertIn("**B. Divergent Composition Concepts**", wireframes)
        self.assertIn("**C. Low-Fi Structural Evidence**", wireframes)
        self.assertIn("**D. Functional Prototype Sprint**", wireframes)
        self.assertIn("**E. Prototype Comparison**", wireframes)
        self.assertIn("**F. UX Direction Gate**", wireframes)
        self.assertIn("**G. Approved Wireframes**", wireframes)
        self.assertIn("Function Visibility Matrix", wireframes)
        self.assertIn("Remove 30% Stress Test", wireframes)
        self.assertIn("Power User Stress Test", wireframes)

    def test_review_keeps_prototype_evidence_distinct(self):
        wireframes = read("skills/project-docs-wireframes/SKILL.md")
        master = read("skills/mobile-ui-master/SKILL.md")

        self.assertIn("Functional Prototype substance review", wireframes)
        self.assertIn("holds comparison and WF allocation", wireframes)
        self.assertIn("review_target = lowfi | prototype | highfi", master)
        self.assertIn("Doc-Artifact Reviewer", master)
        self.assertIn("Persisted doc-artifacts under review", master)
        self.assertNotIn("Functional Prototype Evidence Check", master)


if __name__ == "__main__":
    unittest.main()
