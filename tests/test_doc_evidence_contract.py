import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"


def read(relative_path: str) -> str:
    return (CONTENT / relative_path).read_text(encoding="utf-8")

# Retired-renderer needles are split so the repo-wide sweep stays at zero hits.
_PEN = "pen" + "cil"
_PEN_CAP = "Pen" + "cil"


class DocEvidenceContractTests(unittest.TestCase):
    def test_state_template_v5_carries_design_direction_and_featurescreen(self):
        state = json.loads(read("skills/project-docs-contract/references/project-docs-state.json.template"))
        design = state["design_direction"]
        featurescreen = state["featurescreen"]

        self.assertEqual(state["$schema_version"], "project-docs-state-v5")
        self.assertIsNone(design["concept_direction"])
        self.assertEqual(design["status"], "pending")
        self.assertIsNone(design["confirmed_at"])
        self.assertEqual(featurescreen["status"], "pending")
        self.assertNotIn("screens", featurescreen)
        self.assertNotIn("gate_results", state)
        self.assertNotIn("ui_strategy", design)
        self.assertNotIn("migration", state)
        checklists = state["checklists"]
        for key in ("prd", "overview", "design_direction", "featurescreen",
                    "fr", "wireframes", "flows", "roadmap"):
            self.assertEqual(checklists[key], "pending")
        self.assertNotIn(_PEN, state)
        self.assertNotIn("experience", state)
        self.assertNotIn("visual_direction", state)

    def test_overview_lives_in_exactly_one_chain_row(self):
        """Overview is a Stage-2-only artifact: the workflow chain table must
        not also claim it at Stage 1 (contract Document Sequence + entry
        skill Step table both list it once)."""
        workflow = read("skills/project-docs-workflow/SKILL.md")
        lines = workflow.splitlines()
        header = next(i for i, line in enumerate(lines)
                      if line.startswith("| Stage | Document | Per-doc skill |"))
        rows = []
        for line in lines[header + 1:]:
            if not line.startswith("|"):
                break
            if line.startswith("|------"):
                continue
            rows.append(line)
        stage1 = [r for r in rows if r.startswith("| 1 ")]
        stage2 = [r for r in rows if r.startswith("| 2 ")]
        self.assertEqual(len(stage1), 1)
        self.assertEqual(len(stage2), 1)
        self.assertNotIn("Overview", stage1[0])
        self.assertIn("Overview", stage2[0])
    def test_state_lifecycle_has_no_generated_state(self):
        """Two-key protocol: checklists pending→complete (skill),
        status pending→approved (orchestrator). No `generated` state exists —
        the only allowed mention is the disclaimer saying so."""
        workflow = read("skills/project-docs-workflow/SKILL.md")
        hits = [line for line in workflow.splitlines() if "generated" in line]
        self.assertEqual(len(hits), 1)
        self.assertIn("there is no `generated` state", hits[0])

    def test_project_docs_skill_step3_uses_doc_artifacts_only(self):
        command = read("skills/ios-project-docs/SKILL.md")

        self.assertIn("Design_Direction.md", command)
        self.assertIn("concept_direction", command)
        self.assertIn('checklists.design_direction = "complete"', command)
        self.assertIn("VD-XXX", command)
        self.assertNotIn("/" + _PEN + "-ui", command)
        self.assertNotIn(_PEN_CAP + "_Manifest", command)
        self.assertNotIn("Render-Validated", command)
        self.assertNotIn("mobile-ui-" + _PEN + "-renderer", command)

    def test_v23_concept_sprint_contract_is_consistent_across_layers(self):
        command = read("skills/ios-project-docs/SKILL.md")
        state = json.loads(read("skills/project-docs-contract/references/project-docs-state.json.template"))
        design = state["design_direction"]
        featurescreen = state["featurescreen"]
        sprint = read("skills/project-docs-wireframes/references/concept-sprint.md")
        master = read("skills/mobile-ui-master/SKILL.md")
        design_template = read("skills/project-docs-design-direction/references/Design_Direction.md")

        # State schema v5 carries direction + featurescreen + checklists blocks (no renderer)
        self.assertEqual(state["$schema_version"], "project-docs-state-v5")
        self.assertIsNone(design["concept_direction"])
        self.assertEqual(design["status"], "pending")
        self.assertNotIn("screens", featurescreen)

        # Entry-point skill stage 3 persists to Design_Direction (no boards)
        self.assertIn("references/concept-sprint.md", command)
        self.assertIn("concept_direction", command)
        self.assertIn("Design_Direction.md", command)
        self.assertNotIn("18.6", command)

        # Sprint protocol enforces anti-boxing + identity
        self.assertIn("Anti-Default-Pattern Checklist", sprint)
        self.assertIn("Identity Statement", sprint)
        self.assertIn("Divergence Quota", sprint)
        self.assertIn("≥3", sprint)

        # No weighted rubric in master; sprint carries collection checklist
        self.assertNotIn("18.6 Concept Gate", master)
        # Sprint keeps collection markers, no scoring
        self.assertIn("Concept Collection Checklist", sprint)
        self.assertIn("no scoring", sprint)

        # Design_Direction template persists directions + rejected archive + identity
        self.assertIn("Identity Statement", design_template)
        self.assertIn("Rejected-Directions Archive", design_template)
        self.assertIn("concept_direction", design_template)

        # Post-selection prune: winner only in §1, losers as §3 one-liners (no scoring)
        design_direction_skill = read("skills/project-docs-design-direction/SKILL.md")
        self.assertIn("Post-selection prune", sprint)
        self.assertIn("ONLY the selected direction", sprint)
        self.assertIn("prune in the same turn", design_direction_skill)
        self.assertIn("§1 holds ONLY the winner", design_direction_skill)
        self.assertIn("keeps ONLY the winner", design_template)

        # Direction deepening: §2A functional + §2B arrangement (direction level)
        self.assertIn("6B. Direction Deepening", sprint)
        self.assertIn("§2A. Functional orientation", sprint)
        self.assertIn("§2B. Arrangement orientation", sprint)
        self.assertIn("## §2A.", design_template)
        self.assertIn("## §2B.", design_template)
        self.assertIn("§2A/§2B deepened", design_direction_skill)

        # Style reference: optional, persisted + fenced, state-tracked
        self.assertIn("6C. Style Reference", sprint)
        self.assertIn("references/", sprint)
        self.assertIn("Design reference (user-supplied", design_template)
        self.assertIn("style reference folded", design_direction_skill)
        self.assertIn("style_reference", json.dumps(state))

        # Overview ships only through the PRD-owned skip rule (small + confirm).
        # (Needle is concatenated so the retired-term sweep stays at zero hits.)
        for relative in (
            "skills/ios-project-docs/SKILL.md",
            "skills/project-docs-workflow/SKILL.md",
            "skills/project-docs-contract/SKILL.md",
            "skills/project-docs-fr/SKILL.md",
        ):
            text = read(relative)
            self.assertNotIn("skills/project-docs-prd/references/Project" + "_Overview.md", text)

    def test_single_composition_contract_holds_no_alternatives(self):
        wireframes = read("skills/project-docs-wireframes/SKILL.md")

        self.assertIn("One composition per screen, no alternatives", wireframes)
        self.assertIn("Compose directly into §B", wireframes)
        self.assertIn("Do NOT allocate WF-XXX", wireframes)
        self.assertIn("Design_Direction.md", wireframes)
        self.assertNotIn("Divergent Composition Concepts", wireframes)
        self.assertNotIn("Concept-A", wireframes)
        self.assertNotIn("/" + _PEN + "-ui", wireframes)
        self.assertNotIn(_PEN_CAP + "_Manifest", wireframes)

    def test_render_pipeline_stays_retired(self):
        renderer_dir = CONTENT / "skills" / ("mobile-ui-" + _PEN + "-renderer")

        self.assertFalse(
            renderer_dir.exists(),
            "retired renderer dir must stay deleted (task 011)",
        )

    def test_roadmap_requires_ui_direction_approval(self):
        roadmap = read("skills/project-docs-roadmap/SKILL.md")

        self.assertIn("UI-direction approval is a hard prerequisite", roadmap)
        self.assertNotIn('gate_results.ui', roadmap)
        self.assertIn('`design_direction.status = "approved"`', roadmap)
        self.assertIn("Design_Direction.md", roadmap)
        self.assertNotIn("/" + _PEN + "-ui", roadmap)
        self.assertNotIn("Render-Validated", roadmap)

    def test_design_direction_vd_annex_has_single_owner(self):
        design_template = read("skills/project-docs-design-direction/references/Design_Direction.md")
        dd_skill = read("skills/project-docs-design-direction/SKILL.md")

        self.assertIn("VD annex", design_template)
        self.assertIn("VD-XXX", design_template)
        self.assertIn("VD-XXX IDs allocated here ONLY", dd_skill)
        self.assertIn("final review + explicit approval", dd_skill)
        self.assertIn("user approval", dd_skill)

    def test_mobile_ergonomics_checklist_present_in_checklist_and_fs_qc(self):
        command = read("skills/ios-project-docs/SKILL.md")
        feature_screen = read("skills/project-docs-feature-screens/references/Feature_Screen.md")

        for needle in ("≥44pt", "thumb zone", "390pt"):
            with self.subTest(needle=needle):
                self.assertIn(needle, command)
                self.assertIn(needle, feature_screen)

    def test_state_crosswalk_present_in_wf_and_fs_templates(self):
        """WP1 crosswalk (blueprint UC-1): the 6↔7 bridge is stated in both
        templates, and the WF checklist carries the 15-item §G block."""
        wireframes = read("skills/project-docs-wireframes/references/Wireframes.md")
        feature_screen = read("skills/project-docs-feature-screens/references/Feature_Screen.md")

        for needle in ("State Crosswalk", "permission-denied", "First Visit"):
            with self.subTest(needle=needle):
                self.assertIn(needle, wireframes)
                self.assertIn(needle, feature_screen)
        self.assertIn("Grouping map and relationship type:", wireframes)
        self.assertIn("ASCII layout with component references:", wireframes)

    def test_dark_pattern_screen_present_in_step5_and_6d(self):
        command = read("skills/ios-project-docs/SKILL.md")

        for needle in ("nagging", "streak", "toxic-positivity", "false-hierarchy", "consent"):
            with self.subTest(needle=needle):
                self.assertIn(needle, command)

    def test_build_ready_fields_present_in_fs_and_vd_annex(self):
        feature_screen = read("skills/project-docs-feature-screens/references/Feature_Screen.md")
        design_direction = read("skills/project-docs-design-direction/references/Design_Direction.md")

        self.assertIn("safe-area", feature_screen)
        for needle in ("spring", "haptics"):
            with self.subTest(needle=needle):
                self.assertIn(needle, design_direction)

    def test_accessibility_contrast_numbers_present_in_dd_and_3g(self):
        design_direction = read("skills/project-docs-design-direction/references/Design_Direction.md")
        command = read("skills/ios-project-docs/SKILL.md")

        for needle in ("4.5:1", "non-text", "luminosity"):
            with self.subTest(needle=needle):
                self.assertIn(needle, design_direction)
                self.assertIn(needle, command)

    def test_master_skill_v17_rubrics_intact(self):
        renderer_dir = CONTENT / "skills" / ("mobile-ui-" + _PEN + "-renderer")
        master = read("skills/mobile-ui-master/SKILL.md")

        self.assertFalse(renderer_dir.exists())
        self.assertIn("Invocation Contract (v1.8.0)", master)
        self.assertIn("two explicit modes", master)
        self.assertNotIn("Low-Fi Evidence Gate", master)
        self.assertNotIn("18.6 Concept Gate", master)
        self.assertIn("## 19. Cross-mode references", master)
    def test_creative_information_protocol_is_persisted_across_layers(self):
        reference = read(
            "skills/mobile-ui-master/references/12-creative-information-composition.md"
        )
        wireframes = read("skills/project-docs-wireframes/SKILL.md")
        contract = read("skills/project-docs-contract/SKILL.md")

        self.assertIn("Screen Value Contract", reference)
        self.assertIn("Container Justification Test", reference)
        # Container Justification + Grouping map persist in the wireframes skill
        self.assertIn("Containers require justification", wireframes)
        self.assertIn("Grouping map", wireframes)
        # Local Labels Convention in the contract carries the naming discipline
        self.assertIn("Local Labels Convention", contract)
        self.assertIn("No new ID prefix", contract)

    def test_design_knowledge_libraries_are_shipped(self):
        """Stages 3–5 name design knowledge libraries (`apple-design-*`,
        `*-ux-fundamentals`, `mobile-ui-style-engine`, `surface-background-design-skill`).
        Each named library must ship a SKILL.md, or the step points at nothing."""
        for name in (
            "apple-design-iphone", "apple-design-ipad", "apple-design-watch",
            "apple-design-widget", "apple-design-iphone-duo",
            "mobile-ux-fundamentals", "tablet-ux-fundamentals",
            "wearable-ux-fundamentals", "widget-ux-fundamentals",
            "foldable-ux-fundamentals", "mobile-ui-style-engine",
            "surface-background-design-skill",
        ):
            with self.subTest(skill=name):
                self.assertTrue(
                    (CONTENT / "skills" / name / "SKILL.md").exists(),
                    f"missing design knowledge library skill: {name}",
                )
        # Stage 3 wires the libraries in; that parity is the point of this test.
        dd = read("skills/project-docs-design-direction/SKILL.md")
        for name in ("mobile-ux-fundamentals", "mobile-ui-style-engine",
                     "surface-background-design-skill"):
            self.assertIn(name, dd)

    def test_wireframe_step_does_not_force_visual_tokens_or_card_stack(self):
        wireframes = read("skills/project-docs-wireframes/SKILL.md")

        # Negative assertions (specific patterns that should NOT be in wireframes after merge)
        self.assertNotIn("**Design System**:", wireframes)        # no Design System declaration
        self.assertNotIn("DESIGN_TOKEN_[", wireframes)            # no placeholder token file reference
        self.assertNotIn("${component.card", wireframes)          # no token component path
        # Positive assertions (anti-boxing / no-design-token rules)
        self.assertIn("Do NOT select design system here", wireframes)  # stage guard: tokens live in DD §5 VD Annex, chosen only at stage 3
        self.assertIn("No design tokens, no visual styling in this output", wireframes)  # explicit no-tokens rule
        self.assertIn("Containers require justification", wireframes)   # anti-boxing rule
        self.assertIn("require justification", wireframes)   # anti-boxing rule lives as checklist item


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


class CoverMatrixContractTests(unittest.TestCase):
    """S7 cover matrix (static wiring): FS carries trace fields, FR reads FS,
    flows cite FS error cover, wireframe back-fills WF links into FS."""

    def test_fs_carries_trace_fields(self):
        feature_screen = read("skills/project-docs-feature-screens/references/Feature_Screen.md")

        self.assertIn("UC-XXX", feature_screen)
        self.assertIn("FR-XXX", feature_screen)

    def test_function_reads_fs_screens(self):
        command = read("skills/ios-project-docs/SKILL.md")

        self.assertIn("approved FS-XXX screens relevant to the FR set", command)

    def test_flows_cite_fs_error_cover(self):
        command = read("skills/ios-project-docs/SKILL.md")

        self.assertIn("TF/SF error cover must cite", command)

    def test_wireframe_backfills_wf_links_into_fs(self):
        command = read("skills/ios-project-docs/SKILL.md")

        self.assertIn("back-fills FS", command)
        self.assertIn("corresponding", command)
    def test_master_routing_matrix_is_mandatory(self):
        master = read("skills/mobile-ui-master/SKILL.md")

        self.assertIn("## 16. Reference routing (MANDATORY", master)
        for row in ("| ui | splash", "| ui | onboarding",
                    "| ui | showcase/capability", "| ui | standard",
                    "| review | concept", "| review | lowfi/prototype",
                    "| review | highfi"):
            with self.subTest(row=row):
                self.assertIn(row, master)
        self.assertIn("FORBIDDEN", master)

    def test_master_forbidden_files_closed_per_target(self):
        master = read("skills/mobile-ui-master/SKILL.md")

        self.assertIn("FORBIDDEN in all `ui` rows: 08, 09, 11", master)
        self.assertIn("FORBIDDEN in `concept`/`lowfi`/`prototype` rows", master)

    def test_long_reference_has_toc_and_domain_headers(self):
        from pathlib import Path as _Path

        for ref in ("10-creative-direction-protocol.md",):
            text = (_Path(CONTENT) / "skills" / "mobile-ui-master"
                    / "references" / ref).read_text(encoding="utf-8")
            self.assertIn("## Contents", text)
        for ref in ("13-splash-and-launch.md", "14-value-onboarding.md",
                    "15-capability-showcase.md"):
            text = (_Path(CONTENT) / "skills" / "mobile-ui-master"
                    / "references" / ref).read_text(encoding="utf-8")
            self.assertIn("Load this file ONLY when", text)
            self.assertIn("Do NOT load when", text)



if __name__ == "__main__":
    unittest.main()
