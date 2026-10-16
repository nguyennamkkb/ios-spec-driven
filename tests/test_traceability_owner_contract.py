"""Traceability gate wiring: one owner, and a script that really ships.

`validate_traceability.py` is live (execution chain), not dead code: it must
have exactly one owning skill — `execution-quality-gates` §Gate 3 — so the
invocation cannot drift across skills, and the shipped script cannot become
an orphan nothing calls.
"""

import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
SKILLS = CONTENT / "skills"
SCRIPT = CONTENT / "scripts" / "validate_traceability.py"

# The invocation as an owner writes it: shipped path + the feature argument.
INVOCATION = re.compile(r"scripts/validate_traceability\.py\s+\[feature-name\]")
OWNER = SKILLS / "execution-quality-gates" / "SKILL.md"


class TraceabilityOwnerTests(unittest.TestCase):
    def test_script_ships(self):
        self.assertTrue(SCRIPT.is_file(), "validate_traceability.py is not shipped")

    def test_exactly_one_owner_invokes_the_gate(self):
        owners = sorted(
            str(p.relative_to(SKILLS))
            for p in SKILLS.rglob("SKILL.md")
            if INVOCATION.search(p.read_text(encoding="utf-8"))
        )
        self.assertEqual(
            owners,
            [str(OWNER.relative_to(SKILLS))],
            "validate_traceability.py must have exactly one owner skill "
            "(execution-quality-gates §Gate 3); others point at it, never "
            "restate the command",
        )


if __name__ == "__main__":
    sys.exit(0 if unittest.main(exit=False).result.wasSuccessful() else 1)
