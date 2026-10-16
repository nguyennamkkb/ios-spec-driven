"""Every supported IDE installs a complete toolkit, and re-installing keeps
the user's specs.

`Installer.validate()` derives its required-file list from templates/, so it
only has teeth on the *installed* side — which is the side a broken install
damages. The mutation check below pins that: delete one shipped file and the
IDE's install must stop validating.
"""

import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ios_spec_driven_installer.installer import Installer  # noqa: E402

IDES = (
    ("claude", ".claude"),
    ("opencode", ".opencode"),
    ("trae", ".trae"),
    ("agents", ".agents"),
)

# One artifact per shipped kind, plus the gates' shared module the five
# validators import — a toolkit missing it cannot run a single gate.
ARTIFACTS = (
    "skills/execution-quality-gates/SKILL.md",
    "scripts/validate_fr.py",
    "scripts/_gate_state.py",
    "doc-templates/spec-design.md",
)


class FourIdeInstallTests(unittest.TestCase):
    def test_every_ide_installs_the_toolkit_and_keeps_specs(self):
        for ide, prefix in IDES:
            with self.subTest(ide=ide), \
                    tempfile.TemporaryDirectory(prefix="installer4-") as tmp:
                target = Path(tmp)
                installer = Installer(target, ide=ide, backup=False)
                installer.install(force=True, backup=False)
                self.assertTrue(installer.validate(), f"{ide}: install incomplete")
                for rel in ARTIFACTS:
                    self.assertTrue(
                        (target / prefix / rel).is_file(),
                        f"{ide}: missing {prefix}/{rel}",
                    )

                spec = target / "specs/MoodTracker/feature-screens/FS-001.md"
                spec.parent.mkdir(parents=True)
                spec.write_text("# Feature Screen — FS-001 Demo\n", encoding="utf-8")
                installer.install(force=True, backup=False)
                self.assertTrue(spec.is_file(), f"{ide}: re-install deleted the spec")
                self.assertIn("FS-001", spec.read_text(encoding="utf-8"))

    def test_validate_goes_red_when_a_shipped_file_is_missing(self):
        for ide, prefix in IDES:
            with self.subTest(ide=ide), \
                    tempfile.TemporaryDirectory(prefix="installer4-") as tmp:
                target = Path(tmp)
                installer = Installer(target, ide=ide, backup=False)
                installer.install(force=True, backup=False)
                (target / prefix / "doc-templates" / "spec-design.md").unlink()
                self.assertFalse(
                    installer.validate(),
                    f"{ide}: a missing template did not fail validate()",
                )


if __name__ == "__main__":
    unittest.main()
