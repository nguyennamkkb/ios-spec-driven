"""Re-installing must not delete the user's specs.

Spec output lives at the project root (`specs/`, sibling of the config
dir), so reinstalls never touch it — the config dir is wiped and rebuilt
while `specs/` sits outside it. A one-time migration carries a legacy
`<config>/specs/` out to `<target>/specs/` (leaving both alone if both
exist).
"""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ios_spec_driven_installer.installer import Installer  # noqa: E402


class InstallerPreservesSpecsTests(unittest.TestCase):
    def test_reinstall_keeps_specs(self):
        self._specs_survive(backup=True)

    def test_reinstall_keeps_specs_without_backup(self):
        """`--no-backup` is the worst case — nothing else holds a copy."""
        self._specs_survive(backup=False)

    def test_reinstall_migrates_legacy_specs(self):
        with tempfile.TemporaryDirectory(prefix="installer-") as tmp:
            target = Path(tmp)
            Installer(target, ide="agents", backup=False).install(force=True, backup=False)

            legacy = target / ".agents/specs/MoodTracker/feature-screens/FS-001.md"
            legacy.parent.mkdir(parents=True)
            legacy.write_text("# Feature Screen — FS-001 Demo\n", encoding="utf-8")

            Installer(target, ide="agents", backup=False).install(
                force=True, backup=False
            )

            new = target / "specs/MoodTracker/feature-screens/FS-001.md"
            self.assertTrue(new.is_file(), "re-install did not migrate legacy specs")
            self.assertIn("FS-001", new.read_text(encoding="utf-8"))
            self.assertFalse(
                (target / ".agents/specs").exists(),
                "legacy specs path should be gone after migration",
            )

    def _specs_survive(self, backup: bool) -> None:
        with tempfile.TemporaryDirectory(prefix="installer-") as tmp:
            target = Path(tmp)
            Installer(target, ide="agents", backup=False).install(force=True, backup=False)

            spec = target / "specs/MoodTracker/feature-screens/FS-001.md"
            spec.parent.mkdir(parents=True)
            spec.write_text("# Feature Screen — FS-001 Demo\n", encoding="utf-8")

            Installer(target, ide="agents", backup=backup).install(
                force=True, backup=backup
            )

            self.assertTrue(spec.is_file(), "re-install deleted the user's specs")
            self.assertIn("FS-001", spec.read_text(encoding="utf-8"))
            # …and the toolkit really was refreshed, not just skipped.
            self.assertTrue((target / ".agents/skills/ios-trace/scripts/trace.py").is_file())


if __name__ == "__main__":
    unittest.main()
