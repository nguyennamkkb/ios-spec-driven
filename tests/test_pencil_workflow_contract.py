import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"


def read(relative_path: str) -> str:
    return (CONTENT / relative_path).read_text(encoding="utf-8")


class PencilWorkflowContractTests(unittest.TestCase):
    def test_state_template_separates_lowfi_and_highfi_review(self):
        state = json.loads(read("doc-templates/project-docs-state.json.template"))
        pencil = state["pencil"]

        self.assertEqual(pencil["phase"], "idle")
        self.assertIsNone(pencil["handoff_step"])
        self.assertIsNone(pencil["review_target"])
        self.assertEqual(pencil["lowfi_review_status"], "pending")
        self.assertEqual(pencil["highfi_review_status"], "pending")
        self.assertEqual(pencil["review_status"], "pending")
        self.assertEqual(pencil["manifest"], "pencil/Pencil_Manifest.md")

    def test_project_docs_command_has_both_resumable_handoffs(self):
        command = read("commands/ios-project-docs.md")

        self.assertIn('handoff_step = 5', command)
        self.assertIn('/pencil-ui <project> --lowfi', command)
        self.assertIn('handoff_step = 8', command)
        self.assertIn('/pencil-ui <project> --highfi', command)
        self.assertIn('highfi_review_status = "passed"', command)

    def test_lowfi_handoff_persists_concepts_before_pause(self):
        wireframes = read("skills/project-docs-wireframes/SKILL.md")

        self.assertIn("canonical handoff", wireframes)
        self.assertIn("before requesting Pencil Low-Fi", wireframes)
        self.assertIn('lowfi_review_status = "passed"', wireframes)
        self.assertIn("Missing evidence blocks comparison and WF allocation", wireframes)

    def test_renderer_uses_target_specific_prerequisites_and_valid_paths(self):
        renderer = read("skills/mobile-ui-pencil-renderer/SKILL.md")

        self.assertIn("WF/FR/UX Flow/UI Blueprint are not prerequisites", renderer)
        self.assertIn("target `lowfi`", renderer)
        self.assertIn("target `highfi`", renderer)
        self.assertIn(
            "{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/references/pencil-naming.md",
            renderer,
        )
        self.assertNotIn("{{IDE_CONFIG_DIR}}references/pencil-naming.md", renderer)

    def test_roadmap_requires_approved_highfi_evidence(self):
        roadmap = read("skills/project-docs-roadmap/SKILL.md")

        self.assertIn("Pencil High-Fi is a hard prerequisite", roadmap)
        self.assertIn('highfi_review_status = "passed"', roadmap)
        self.assertIn("non-null `approved_at`", roadmap)
        self.assertIn("Visual Status = `Render-Validated`", roadmap)

    def test_ui_metadata_has_single_owner_and_consistent_qc(self):
        ui_template = read("doc-templates/UI_Design.md")
        ui_skill = read("skills/project-docs-ui/SKILL.md")

        self.assertIn("Visual Status metadata is consistent with Pencil state", ui_template)
        self.assertIn("may update only the `Visual Status` metadata", ui_template)
        self.assertIn("UI Blueprint body remains owned by `project-docs-ui`", ui_template)
        self.assertIn("final High-Fi review + explicit approval", ui_skill)
        self.assertIn("/pencil-ui <project> --highfi", ui_skill)

    def test_manifest_and_master_skill_v15_are_packaged_sources(self):
        manifest = CONTENT / "skills" / "mobile-ui-pencil-renderer" / "templates" / "pencil-manifest.md"
        master = read("skills/mobile-ui-master-skill/SKILL.md")

        self.assertTrue(manifest.is_file())
        self.assertIn("Invocation Contract (v1.6.0)", master)
        self.assertIn("three explicit modes", master)
        self.assertIn("Low-Fi Evidence Gate", master)

    def test_creative_information_protocol_is_persisted_across_layers(self):
        reference = read(
            "skills/mobile-ui-master-skill/references/12-creative-information-composition.md"
        )
        experience = read("doc-templates/experience-model/_experience-skeleton.md")
        wireframes = read("skills/project-docs-wireframes/SKILL.md")
        ui = read("doc-templates/ui-design/_ui-skeleton.md")

        self.assertIn("Screen Value Contract", reference)
        self.assertIn("Container Justification Test", reference)
        self.assertIn("Screen Value Contract", experience)
        # Container Justification + Grouping map persist in the wireframes skill
        self.assertIn("Containers require justification", wireframes)
        self.assertIn("Grouping map", wireframes)
        self.assertIn("Creative Information Composition", ui)

    def test_wireframe_step_does_not_force_visual_tokens_or_card_stack(self):
        wireframes = read("skills/project-docs-wireframes/SKILL.md")

        # Negative assertions (specific patterns that should NOT be in wireframes after merge)
        self.assertNotIn("**Design System**:", wireframes)        # no Design System declaration
        self.assertNotIn("DESIGN_TOKEN_[", wireframes)            # no placeholder token file reference
        self.assertNotIn("${component.card", wireframes)          # no token component path
        # Positive assertions (anti-boxing / no-design-token rules)
        self.assertIn("Do NOT load", wireframes)                  # warns against token loading
        self.assertIn("No design tokens, no visual styling in this output", wireframes)  # explicit no-tokens rule
        self.assertIn("Containers require justification", wireframes)   # anti-boxing rule
        self.assertIn("card-in-card composition fail the gate", wireframes)  # anti-card-stack rule


if __name__ == "__main__":
    unittest.main()
