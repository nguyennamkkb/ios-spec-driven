"""Uninstall removes only what the installer generated."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ios_spec_driven_installer.installer import Installer  # noqa: E402


class InstallerUninstallTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="installer-uninstall-")
        self.target = Path(self._tmp.name).resolve()

    def tearDown(self):
        self._tmp.cleanup()

    def test_untouched_install_leaves_nothing_behind(self):
        for ide in ("claude", "opencode", "agents", "trae"):
            inst = Installer(self.target, ide=ide)
            inst.install()
            self.assertEqual(inst.uninstall(), [])
        self.assertEqual(list(self.target.iterdir()), [])

    def test_user_files_and_edits_stay(self):
        inst = Installer(self.target, ide="claude")
        inst.install()
        own = self.target / ".claude/skills/my-skill/SKILL.md"
        own.parent.mkdir()
        own.write_text("mine\n", encoding="utf-8")
        agents = self.target / ".claude/agents/reviewer.md"
        agents.parent.mkdir()
        agents.write_text("mine\n", encoding="utf-8")
        settings = self.target / ".claude/settings.json"
        settings.write_text('{"model": "mine"}\n', encoding="utf-8")
        guide = self.target / "CLAUDE.md"
        guide.write_text(
            guide.read_text(encoding="utf-8").replace("<com.example.app>", "com.acme.mood"),
            encoding="utf-8",
        )
        spec = self.target / "spec/01-prd.md"
        spec.parent.mkdir()
        spec.write_text("prd\n", encoding="utf-8")

        kept = inst.uninstall()

        self.assertEqual(kept, [settings])
        for path in (own, agents, settings, spec):
            self.assertTrue(path.is_file(), path)
        self.assertFalse((self.target / ".claude/skills/mobile-prd").exists())
        self.assertFalse((self.target / ".claude/settings.local.json").exists())
        self.assertFalse((self.target / ".claude/skills/.ios-spec-driven.json").exists())
        text = guide.read_text(encoding="utf-8")
        self.assertIn("com.acme.mood", text)
        self.assertNotIn("ios-spec-driven:start", text)
        self.assertNotIn("Think Before Coding", text)

    def test_guide_without_toolkit_block_is_left_alone(self):
        inst = Installer(self.target, ide="claude")
        inst.install()
        guide = self.target / "CLAUDE.md"
        guide.write_text("# My own rules\n", encoding="utf-8")

        kept = inst.uninstall()

        self.assertEqual(kept, [guide])
        self.assertEqual(guide.read_text(encoding="utf-8"), "# My own rules\n")

    def test_shared_agents_md_stays_while_the_other_ide_is_installed(self):
        Installer(self.target, ide="opencode").install()
        Installer(self.target, ide="agents").install()
        guide = self.target / "AGENTS.md"

        Installer(self.target, ide="opencode").uninstall()
        self.assertIn("ios-spec-driven:start", guide.read_text(encoding="utf-8"))
        self.assertFalse((self.target / ".opencode").exists())

        Installer(self.target, ide="agents").uninstall()
        self.assertFalse(guide.exists())


if __name__ == "__main__":
    unittest.main()
