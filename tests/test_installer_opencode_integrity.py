"""Opencode-target install integrity.

Covers the integration gaps fixed in installer.py:
- validate() must fail when hooks/ is missing (hooks were copied but
  never listed in _expected_installed_files).
- Transformed copies must keep the source exec bit (write_text drops +x).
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
                ".opencode/skills/ios-swiftui-architect/SKILL.md",
                ".opencode/skills/project-recon/SKILL.md",
                ".opencode/skills/ios-project-docs/SKILL.md",
                ".opencode/scripts/validate_fr.py",
                ".opencode/scripts/validate_wireframe.py",
                ".opencode/hooks/update_task_status.py",
                ".opencode/doc-templates/spec-requirements.md",
                "opencode.json",
                "AGENTS.md",
            ):
                self.assertTrue(
                    (target / name).is_file(), f"missing after install: {name}"
                )

    def test_missing_hooks_fails_validate(self):
        """Every IDE whose templates ship hooks must require them."""
        for ide, prefix in (
            ("opencode", ".opencode"),
            ("claude", ".claude"),
            ("agents", ".agents"),
            ("trae", ".trae"),
        ):
            with tempfile.TemporaryDirectory(prefix="installer-hooks-") as tmp:
                target = Path(tmp)
                inst = Installer(target, ide=ide, backup=False)
                inst.install(force=True, backup=False)
                self.assertTrue(inst.validate(), f"fresh {ide} install invalid")

                hooks = target / prefix / "hooks"
                if not hooks.is_dir():
                    continue  # no hooks shipped for this IDE — nothing to require
                for f in hooks.iterdir():
                    f.unlink()
                hooks.rmdir()
                self.assertFalse(
                    inst.validate(), f"{ide} install validates without hooks/"
                )

    def test_transform_preserves_exec_bit(self):
        with tempfile.TemporaryDirectory(prefix="installer-exec-") as tmp:
            target = Path(tmp)
            Installer(target, ide="opencode", backup=False).install(
                force=True, backup=False
            )
            for script in (target / ".opencode/scripts").iterdir():
                if not script.is_file():
                    continue
                import os

                source = (
                    ROOT
                    / "src/ios_spec_driven_installer/templates/content/scripts"
                    / script.name
                )
                if source.is_file() and os.access(source, os.X_OK):
                    self.assertTrue(
                        os.access(script, os.X_OK),
                        f"exec bit lost on install: {script.name}",
                    )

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
