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

    def test_project_docs_skill_has_both_resumable_handoffs(self):
        command = read("skills/ios-project-docs/SKILL.md")

        self.assertIn('handoff_step = 3', command)
        self.assertIn('/pencil-ui <project> --concept', command)
        self.assertIn('/pencil-ui <project> --lowfi', command)
        self.assertIn('/pencil-ui <project> --prototype', command)
        self.assertIn('/pencil-ui <project> --highfi', command)
        self.assertIn('highfi_review_status = "passed"', command)

    def test_v23_concept_sprint_contract_is_consistent_across_layers(self):
        command = read("skills/ios-project-docs/SKILL.md")
        state = json.loads(read("doc-templates/project-docs-state.json.template"))
        pencil = state["pencil"]
        sprint = read("skills/project-docs-wireframes/references/concept-sprint.md")
        master = read("skills/mobile-ui-master/SKILL.md")
        renderer = read("skills/mobile-ui-pencil-renderer/SKILL.md")
        concept_template = read("doc-templates/Prototype_Concept.md")
        concept_rendering = read(
            "skills/mobile-ui-pencil-renderer/references/concept-rendering.md"
        )

        # State schema v3 carries concept fields
        self.assertEqual(state["$schema_version"], "project-docs-state-v3")
        self.assertEqual(pencil["concept_status"], "pending")
        self.assertEqual(pencil["concept_review_status"], "pending")
        self.assertIsNone(pencil["concept_direction"])

        # Entry-point skill Step 3B wires the sprint end-to-end
        self.assertIn("references/concept-sprint.md", command)
        self.assertIn("concept_direction", command)
        self.assertIn("18.6", command)

        # Sprint protocol enforces anti-boxing + identity
        self.assertIn("Anti-Default-Pattern Checklist", sprint)
        self.assertIn("Identity Statement", sprint)
        self.assertIn("Divergence Quota", sprint)
        self.assertIn("≥3", sprint)

        # Master owns the Concept Gate rubric with hard fails
        self.assertIn("18.6 Concept Gate", master)
        self.assertIn("Concept-Metaphor Fit", master)
        self.assertIn("Distinctiveness", master)
        self.assertIn("reskin", master)

        # Renderer exposes --concept without owning direction selection
        self.assertIn("--concept", renderer)
        self.assertIn("concept_status", renderer)
        self.assertIn("MUST NOT pick the winning direction", concept_rendering)

        # Template persists directions + rejected archive + identity
        self.assertIn("Identity Statement", concept_template)
        self.assertIn("Rejected-Directions Archive", concept_template)
        self.assertIn("concept_direction", concept_template)

        # Overview is retired everywhere except historical notes
        for relative in (
            "skills/ios-project-docs/SKILL.md",
            "skills/project-docs-workflow/SKILL.md",
            "skills/project-docs-contract/SKILL.md",
            "skills/project-docs-uc/SKILL.md",
            "skills/project-docs-fr/SKILL.md",
        ):
            text = read(relative)
            self.assertNotIn("doc-templates/Project_Overview.md", text)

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

    def test_manifest_and_master_skill_v17_are_packaged_sources(self):
        manifest = CONTENT / "skills" / "mobile-ui-pencil-renderer" / "templates" / "pencil-manifest.md"
        master = read("skills/mobile-ui-master/SKILL.md")

        self.assertTrue(manifest.is_file())
        self.assertIn("Invocation Contract (v1.7.0)", master)
        self.assertIn("three explicit modes", master)
        self.assertIn("Low-Fi Evidence Gate", master)

    def test_creative_information_protocol_is_persisted_across_layers(self):
        reference = read(
            "skills/mobile-ui-master/references/12-creative-information-composition.md"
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


class EntryPointSkillsManifestTests(unittest.TestCase):
    """Option B (task 006): ios-* entry points ship as skills, no commands/."""

    def test_manifest_lists_ios_entry_skills_and_no_commands(self):
        import sys
        import tempfile
        from pathlib import Path as _Path

        sys.path.insert(0, str(ROOT / "src"))
        from ios_spec_driven_installer.installer import Installer

        with tempfile.TemporaryDirectory(prefix="manifest-") as tmp:
            installer = Installer(_Path(tmp), ide="agents", backup=False)
            required = installer._expected_installed_files()

        for name in ("ios-execute", "ios-spec", "ios-project-docs"):
            self.assertIn(f".agents/skills/{name}/SKILL.md", required)
        self.assertFalse(
            [r for r in required if "/commands/" in r],
            "commands/ must not ship under option B",
        )


if __name__ == "__main__":
    unittest.main()
