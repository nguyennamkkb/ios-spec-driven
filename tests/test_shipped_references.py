"""Every path a shipped skill or template names must actually exist.

AGENTS.md: "anything unused must not be mentioned (no dead references to
skills/files/commands)". A dead reference is invisible until a run reaches it.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"


class ShippedReferenceIntegrityTests(unittest.TestCase):
    PATHS = re.compile(r"`(?:\{\{IDE_CONFIG_DIR\}\})?((?:skills|doc-templates|scripts|guides|shared|hooks)/[A-Za-z0-9_./-]+\.md)`")

    def test_every_named_shipped_path_exists(self):
        missing = []
        for f in sorted(CONTENT.rglob("*.md")):
            for rel in self.PATHS.findall(f.read_text(encoding="utf-8")):
                if not (CONTENT / rel).exists():
                    missing.append(f"{f.relative_to(CONTENT)} → {rel}")
        self.assertEqual([], missing, "dead reference(s) to a file that is not shipped")


if __name__ == "__main__":
    unittest.main()
