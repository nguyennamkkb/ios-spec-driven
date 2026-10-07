"""ddg.sh fallback contract.

`project-docs-prd/scripts/ddg.sh` must exist, be executable, ship with
installs (installer copies whole skill dirs), be referenced by the PRD skill
prerequisites, and print clean `URL | title` lines for a live query.
"""

import stat
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
SCRIPT = CONTENT / "skills" / "project-docs-prd" / "scripts" / "ddg.sh"
SKILL = CONTENT / "skills" / "project-docs-prd" / "SKILL.md"

sys.path.insert(0, str(ROOT / "src"))
from ios_spec_driven_installer.installer import Installer  # noqa: E402


class TestDdgFallback(unittest.TestCase):
    def test_script_exists_and_executable(self):
        self.assertTrue(SCRIPT.is_file(), "ddg.sh missing from skill")
        mode = SCRIPT.stat().st_mode
        self.assertTrue(mode & stat.S_IXUSR, "ddg.sh not executable")

    def test_skill_references_fallback(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertIn("scripts/ddg.sh", text)

    def test_live_query_returns_url_title_lines(self):
        proc = subprocess.run(
            ["bash", str(SCRIPT), "mood tracker app 2025"],
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
        self.assertGreaterEqual(len(lines), 3, f"too few results:\n{proc.stdout}")
        for line in lines:
            url, sep, _title = line.partition(" | ")
            self.assertTrue(sep, f"missing ' | ' separator: {line}")
            self.assertTrue(
                url.startswith("http"), f"not a URL: {line}"
            )
            self.assertNotIn("result-link", line, f"raw HTML leaked: {line}")

    def test_ships_with_install(self):
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "proj"
            target.mkdir()
            Installer(str(target), ide="agents").install()
            installed = target / ".agents" / "skills" / "project-docs-prd" / "scripts" / "ddg.sh"
            self.assertTrue(installed.is_file(), "ddg.sh not installed")
            self.assertTrue(
                installed.stat().st_mode & stat.S_IXUSR,
                "exec bit lost on install",
            )


if __name__ == "__main__":
    unittest.main()
