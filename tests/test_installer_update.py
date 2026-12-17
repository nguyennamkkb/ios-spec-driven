"""Updating an install replaces toolkit skills in place.

The installer never wipes the config dir and never makes a backup: each
shipped skill is replaced as a whole, skills the toolkit dropped are
removed, the user's own skills stay, and only the marked block of
CLAUDE.md / AGENTS.md is rewritten so Project facts survive.
"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

from click.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ios_spec_driven_installer.cli import main  # noqa: E402
from ios_spec_driven_installer.installer import Installer  # noqa: E402

FACTS = "## Project facts\n\n- Bundle id: `com.acme.mood`\n"


class InstallerUpdateTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="installer-update-")
        self.target = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_update_keeps_user_skills_and_refreshes_toolkit_skills(self):
        Installer(self.target, ide="claude").install()
        skills = self.target / ".claude/skills"
        own = skills / "my-skill/SKILL.md"
        own.parent.mkdir()
        own.write_text("mine\n", encoding="utf-8")
        stale = skills / "mobile-prd/old-file.md"
        stale.write_text("stale\n", encoding="utf-8")
        (self.target / ".claude/agents").mkdir()

        Installer(self.target, ide="claude").install()

        self.assertEqual(own.read_text(encoding="utf-8"), "mine\n")
        self.assertTrue((self.target / ".claude/agents").is_dir())
        self.assertFalse(stale.exists(), "file left over from an old skill version")
        self.assertTrue((skills / "mobile-prd/SKILL.md").is_file())
        self.assertEqual(list(self.target.glob(".claude.backup.*")), [])

    def test_update_removes_skills_the_toolkit_no_longer_ships(self):
        Installer(self.target, ide="claude").install()
        skills = self.target / ".claude/skills"
        dropped = skills / "dropped-skill/SKILL.md"
        dropped.parent.mkdir()
        dropped.write_text("old\n", encoding="utf-8")
        manifest = skills / ".ios-spec-driven.json"
        data = json.loads(manifest.read_text(encoding="utf-8"))
        data["skills"].append("dropped-skill")
        manifest.write_text(json.dumps(data), encoding="utf-8")

        Installer(self.target, ide="claude").install()

        self.assertFalse(dropped.parent.exists())
        self.assertNotIn(
            "dropped-skill", json.loads(manifest.read_text(encoding="utf-8"))["skills"]
        )

    def test_update_of_pre_manifest_install_removes_renamed_skills(self):
        skills = self.target / ".claude/skills"
        for name in ("ios-trace", "ios-prd", "figma-ui-flow"):
            (skills / name).mkdir(parents=True)
            (skills / name / "SKILL.md").write_text("old\n", encoding="utf-8")

        Installer(self.target, ide="claude").install()

        self.assertFalse((skills / "ios-trace").exists())
        self.assertFalse((skills / "ios-prd").exists())
        self.assertTrue((skills / "figma-ui-flow/SKILL.md").is_file())

    def test_guide_update_keeps_project_facts(self):
        Installer(self.target, ide="claude").install()
        guide = self.target / "CLAUDE.md"
        text = guide.read_text(encoding="utf-8")
        text = text.replace("<com.example.app>", "com.acme.mood")
        text = text.replace("## 1. Think Before Coding", "## 1. OLD HEADING")
        guide.write_text(text, encoding="utf-8")

        Installer(self.target, ide="claude").install()

        text = guide.read_text(encoding="utf-8")
        self.assertIn("com.acme.mood", text)
        self.assertNotIn("OLD HEADING", text)
        self.assertEqual(text.count("<!-- ios-spec-driven:start -->"), 1)

    def test_guide_without_markers_keeps_only_its_project_facts(self):
        guide = self.target / "CLAUDE.md"
        guide.write_text(
            "# CLAUDE.md\n\nold rules\n\n" + FACTS + "\n## Toolkit Skills (invoke by name)\n\nold list\n",
            encoding="utf-8",
        )

        Installer(self.target, ide="claude").install()

        text = guide.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("<!-- ios-spec-driven:start -->"))
        self.assertIn("com.acme.mood", text)
        self.assertNotIn("old rules", text)
        self.assertNotIn("old list", text)

    def test_users_own_guide_is_kept_under_the_block(self):
        guide = self.target / "AGENTS.md"
        guide.write_text("# My notes\n\nkeep me\n", encoding="utf-8")

        Installer(self.target, ide="opencode").install()

        text = guide.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("<!-- ios-spec-driven:start -->"))
        self.assertIn("keep me", text)

    def test_cli_installs_several_ides_in_one_run(self):
        result = CliRunner().invoke(
            main,
            ["install", str(self.target), "--ide", "claude", "--ide", "opencode", "--ide", "agents"],
        )
        self.assertEqual(result.exit_code, 0, result.output)
        for ide in ("claude", "opencode", "agents"):
            self.assertTrue((self.target / f".{ide}/skills/mobile-prd/SKILL.md").is_file())
        agents_md = (self.target / "AGENTS.md").read_text(encoding="utf-8")
        self.assertEqual(agents_md.count("<!-- ios-spec-driven:start -->"), 1)

        again = CliRunner().invoke(
            main, ["install", str(self.target), "--ide", "claude", "--ide", "opencode", "--force"]
        )
        self.assertEqual(again.exit_code, 0, again.output)
        self.assertEqual(list(self.target.glob(".*.backup.*")), [])

    def test_cli_install_prompt_accepts_one_or_several_numbers(self):
        result = CliRunner().invoke(main, ["install", str(self.target)], input="2\n")
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertTrue((self.target / ".opencode/skills/mobile-prd/SKILL.md").is_file())
        self.assertFalse((self.target / ".claude").exists())

        other = self.target / "second"
        result = CliRunner().invoke(main, ["install", str(other)], input="1, 4\n")
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertTrue((other / ".claude/skills/mobile-prd/SKILL.md").is_file())
        self.assertTrue((other / ".agents/skills/mobile-prd/SKILL.md").is_file())
        self.assertFalse((other / ".opencode").exists())

    def test_cli_ide_by_number_all_and_status(self):
        result = CliRunner().invoke(main, ["install", str(self.target), "--ide", "all", "--force"])
        self.assertEqual(result.exit_code, 0, result.output)
        for dot in (".claude", ".opencode", ".trae", ".agents"):
            self.assertTrue((self.target / dot / "skills/mobile-prd/SKILL.md").is_file(), dot)

        result = CliRunner().invoke(main, ["status", str(self.target)])
        self.assertEqual(result.exit_code, 0, result.output)
        for label in ("Claude", "Opencode", "Trae", "Agents"):
            self.assertIn(label, result.output)

        result = CliRunner().invoke(main, ["status", str(self.target), "--ide", "2"])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("Opencode", result.output)
        self.assertNotIn("Trae", result.output)

    def test_cli_uninstall_by_number(self):
        CliRunner().invoke(main, ["install", str(self.target), "--ide", "1", "--ide", "2"])
        result = CliRunner().invoke(main, ["uninstall", str(self.target)], input="2\ny\n")
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertFalse((self.target / ".opencode/skills/mobile-prd/SKILL.md").exists())
        self.assertTrue((self.target / ".claude/skills/mobile-prd/SKILL.md").is_file())

        result = CliRunner().invoke(main, ["uninstall", str(self.target), "--ide", "all", "--force"])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertFalse((self.target / ".claude/skills/mobile-prd/SKILL.md").exists())

    def test_guides_come_from_one_slim_template(self):
        # CLAUDE.md / AGENTS.md are generated from the single shared guide
        # template (only the title heading differs); no per-IDE copy remains
        # to drift, and the template stays short enough to load every session.
        template = ROOT / "src/ios_spec_driven_installer/templates/formats/guide.md"
        text = template.read_text(encoding="utf-8")
        self.assertLess(len(text.splitlines()), 50)
        self.assertLess(len(text), 4000)
        for rule in ("Reasoning", "Evidence", "Options", "Solution", "Execute & verify"):
            self.assertIn(f"**{rule}:**", text)
        for ide_dir in ("claude", "agents", "opencode"):
            self.assertFalse((template.parent / ide_dir / "CLAUDE.md").exists())
            self.assertFalse((template.parent / ide_dir / "AGENTS.md").exists())

        Installer(self.target, ide="claude").install()
        Installer(self.target, ide="opencode").install()
        claude_guide = (self.target / "CLAUDE.md").read_text(encoding="utf-8")
        agents_guide = (self.target / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("# CLAUDE.md", claude_guide)
        self.assertEqual(claude_guide.replace("# CLAUDE.md", "# AGENTS.md", 1), agents_guide)
        self.assertEqual(claude_guide.count("<!-- ios-spec-driven:start -->"), 1)


if __name__ == "__main__":
    unittest.main()
