"""Re-installing must not delete the user's specs.

`specs/` is the user's own work, but it lives inside the config dir the toolkit
owns — and re-installing is the documented way to update the toolkit. A bare
`shutil.rmtree(config_dir)` therefore deleted the project docs being worked on,
which is how a 9-screen run was lost.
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

    def _specs_survive(self, backup: bool) -> None:
        with tempfile.TemporaryDirectory(prefix="installer-") as tmp:
            target = Path(tmp)
            Installer(target, ide="agents", backup=False).install(force=True, backup=False)

            spec = target / ".agents/specs/MoodTracker/feature-screens/FS-001.md"
            spec.parent.mkdir(parents=True)
            spec.write_text("# Feature Screen — FS-001 Demo\n", encoding="utf-8")

            Installer(target, ide="agents", backup=backup).install(
                force=True, backup=backup
            )

            self.assertTrue(spec.is_file(), "re-install deleted the user's specs")
            self.assertIn("FS-001", spec.read_text(encoding="utf-8"))
            # …and the toolkit really was refreshed, not just skipped.
            self.assertTrue((target / ".agents/scripts/validate_handoff.py").is_file())


if __name__ == "__main__":
    unittest.main()
