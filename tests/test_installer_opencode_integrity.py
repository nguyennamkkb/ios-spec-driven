"""Opencode-target install integrity.

Covers the integration gaps fixed in installer.py:
- Skill scripts must keep the source exec bit.
- Installed .md files must not keep {{IDE_CONFIG_DIR}} or stale .claude/.
"""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ios_spec_driven_installer.installer import Installer  # noqa: E402


class OpencodeInstallIntegrityTests(unittest.TestCase):
    def test_fresh_opencode_install_validates(self):
        with tempfile.TemporaryDirectory(prefix="installer-opencode-") as tmp:
            target = Path(tmp)
            inst = Installer(target, ide="opencode", backup=False)
            inst.install(force=True, backup=False)
            self.assertTrue(inst.validate())

            for name in (
                ".opencode/skills/master-swiftui-architecture/SKILL.md",
                ".opencode/skills/project-recon/SKILL.md",
                ".opencode/skills/mobile-prd/SKILL.md",
                ".opencode/skills/mobile-trace/scripts/trace.py",
                ".opencode/skills/mobile-prd/scripts/ddg.sh",
                "opencode.json",
                "AGENTS.md",
            ):
                self.assertTrue(
                    (target / name).is_file(), f"missing after install: {name}"
                )

    def test_install_preserves_skill_script_exec_bit(self):
        import os

        source_skills = ROOT / "src/ios_spec_driven_installer/templates/content/skills"
        with tempfile.TemporaryDirectory(prefix="installer-exec-") as tmp:
            target = Path(tmp)
            Installer(target, ide="opencode", backup=False).install(
                force=True, backup=False
            )
            checked = 0
            for source in source_skills.glob("*/scripts/*"):
                if not (source.is_file() and os.access(source, os.X_OK)):
                    continue
                installed = target / ".opencode/skills" / source.relative_to(source_skills)
                self.assertTrue(
                    os.access(installed, os.X_OK),
                    f"exec bit lost on install: {installed.relative_to(target)}",
                )
                checked += 1
            self.assertGreater(checked, 0, "no executable skill script to check")

    def test_no_unreplaced_tokens_or_stale_claude_refs(self):
        with tempfile.TemporaryDirectory(prefix="installer-tokens-") as tmp:
            target = Path(tmp)
            Installer(target, ide="opencode", backup=False).install(
                force=True, backup=False
            )
            for md in (target / ".opencode").rglob("*.md"):
                text = md.read_text(encoding="utf-8")
                self.assertNotIn("{{IDE_CONFIG_DIR}}", text, f"token left in {md}")
                self.assertNotIn(
                    ".claude/", text, f"stale .claude/ ref left in {md}"
                )


if __name__ == "__main__":
    unittest.main()
