import os
import re
import shutil
import stat
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content"
SKILLS = CONTENT / "skills"
STATE_SCRIPTS = SKILLS / "slp-state" / "scripts"
FP_SCRIPT = STATE_SCRIPTS / "state_fingerprint.sh"

sys.path.insert(0, str(ROOT / "src"))


def run(*args, cwd=None, timeout=30):
    return subprocess.run(
        [str(a) for a in args],
        capture_output=True,
        text=True,
        cwd=cwd,
        timeout=timeout,
    )


def fp_token(output: str) -> str:
    m = re.search(r"^fp: (\S+)", output, re.MULTILINE)
    assert m, "missing `fp:` token line in fingerprint output"
    return m.group(1)


class FingerprintScriptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if shutil.which("bash") is None:
            raise unittest.SkipTest("bash not available")
        if shutil.which("jq") is None:
            raise unittest.SkipTest("jq not available (required by slp-state scripts)")
        if shutil.which("sha256sum") is None and shutil.which("shasum") is None:
            raise unittest.SkipTest("no SHA-256 tool available")

    def setUp(self):
        # Mirror the installed layout so WORKSPACE_ROOT resolution matches
        # production: <root>/.agents/skills/slp-state/scripts/*.sh
        self.tmp = Path(self._tmp_dir())
        scripts = self.tmp / ".agents" / "skills" / "slp-state" / "scripts"
        scripts.mkdir(parents=True)
        for src in STATE_SCRIPTS.glob("*.sh"):
            shutil.copy2(src, scripts / src.name)
        self.scripts = scripts
        self.peer = "xp-peer"
        out = run("bash", scripts / "init_peer.sh", self.peer, self.tmp)
        self.assertEqual(out.returncode, 0, out.stderr)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    @staticmethod
    def _tmp_dir():
        import tempfile

        return tempfile.mkdtemp(prefix="fp-test-")

    def fp(self, *extra):
        out = run("bash", self.scripts / "state_fingerprint.sh", self.peer, self.tmp, *extra)
        self.assertEqual(out.returncode, 0, out.stderr)
        return out.stdout

    def test_script_exists_executable_and_syntax_ok(self):
        self.assertTrue(FP_SCRIPT.is_file())
        self.assertTrue(
            bool(FP_SCRIPT.stat().st_mode & (stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)),
            "state_fingerprint.sh must keep the +x bit (copy2 preserves it on install)",
        )
        out = run("bash", "-n", FP_SCRIPT)
        self.assertEqual(out.returncode, 0, out.stderr)

    def test_output_format_has_stable_compare_token(self):
        lines = self.fp().splitlines()
        self.assertTrue(lines[0].startswith(f"FP {self.peer} @ "))
        self.assertRegex(lines[1], r"^fp: ([0-9a-f]{8}|WEAK-\d+)$")
        self.assertTrue(lines[2].startswith("root: "))
        self.assertIn("state:", lines[3])
        body = "\n".join(lines)
        for key in (
            "status.json:",
            "_state/MEMORY.md:",
            "context-compact.md:",
            "MEMORY.md:",
            "peers.json:",
            "answers:",
            "constraints:",
            "risks:",
            "questions:",
        ):
            self.assertIn(key, body)

    def test_fp_token_stable_across_runs(self):
        first = self.fp()
        second = self.fp()
        self.assertEqual(fp_token(first), fp_token(second))
        # Only the timestamp line may move between identical runs.
        a = [l for l in first.splitlines() if not l.startswith(f"FP {self.peer} @ ")]
        b = [l for l in second.splitlines() if not l.startswith(f"FP {self.peer} @ ")]
        self.assertEqual(a, b)

    def test_append_memory_changes_only_that_line(self):
        before = self.fp()
        mem = self.tmp / "herdr-context" / self.peer / "_state" / "MEMORY.md"
        before_mem = next(l for l in before.splitlines() if l.startswith("_state/MEMORY.md:"))
        with open(mem, "a", encoding="utf-8") as f:
            f.write("- test lesson\n")
        after = self.fp()
        self.assertNotEqual(fp_token(before), fp_token(after))
        for line in after.splitlines():
            if line.startswith("_state/MEMORY.md:"):
                old_l = int(before_mem.rsplit("L", 1)[1])
                self.assertTrue(line.endswith(f"L{old_l + 1}"), line)
            elif line.startswith(("FP ", "fp:", "root:")) or not line.strip():
                continue
            else:
                self.assertIn(
                    line,
                    before.splitlines(),
                    f"unexpected change outside the appended file: {line}",
                )

    def test_constraint_bump_moves_counters(self):
        before = self.fp()
        out = run(
            "bash",
            self.scripts / "update_state.sh",
            "constraint",
            self.peer,
            "do",
            "Test standing rule",
        )
        self.assertEqual(out.returncode, 0, out.stderr)
        after = self.fp()
        self.assertIn("constraints:1", after)
        self.assertNotEqual(fp_token(before), fp_token(after))

    def test_update_state_trailer_emits_fresh_fp(self):
        out = run("bash", self.scripts / "update_state.sh", "start", self.peer, "001")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn(f"FP {self.peer} @ ", out.stdout)
        self.assertRegex(out.stdout, r"(?m)^fp: ([0-9a-f]{8}|WEAK-\d+)$")
        self.assertIn("state: busy", out.stdout)

    def test_missing_files_reported_not_crash(self):
        shutil.rmtree(self.tmp / "herdr-context")
        out = run("bash", self.scripts / "state_fingerprint.sh", self.peer, self.tmp)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("MISSING", out.stdout)
        self.assertIn("NO herdr-context HERE", out.stdout)
        self.assertIn("NOT a deletion", out.stdout)

    def test_four_digit_answers_counted(self):
        peer_dir = self.tmp / "herdr-context" / self.peer
        (peer_dir / "1000-answer-2099-01-01-future.md").write_text("# x\n", encoding="utf-8")
        out = self.fp()
        m = re.search(r"^answers: (\d+) latest=(\S+)", out, re.MULTILINE)
        self.assertIsNotNone(m, "missing answers inventory line")
        assert m is not None
        self.assertEqual(m.group(2), "1000")


class FingerprintContractTests(unittest.TestCase):
    def read(self, relative_path: str) -> str:
        return (CONTENT / relative_path).read_text(encoding="utf-8")

    def test_rule_docs_compare_only_the_fp_token(self):
        state = self.read("skills/slp-state/SKILL.md")
        peer = self.read("skills/slp-peer/SKILL.md")
        self.assertIn("fp:", state)
        self.assertIn("compare ONLY the `fp:` token", state)
        self.assertIn("fp:", peer)

    def test_counters_rule_protects_standing_directives(self):
        state = self.read("skills/slp-state/SKILL.md")
        self.assertIn("constraints", state)
        self.assertIn("standing directives may have changed", state)

    def test_installer_validates_shipped_skill_scripts(self):
        from ios_spec_driven_installer.installer import Installer
        import tempfile

        with tempfile.TemporaryDirectory(prefix="fp-install-") as tmp:
            target = Path(tmp)
            installer = Installer(target, ide="agents", backup=False)
            installer.install(force=True, backup=False)
            shipped = target / ".agents" / "skills" / "slp-state" / "scripts" / "state_fingerprint.sh"
            self.assertTrue(shipped.is_file())
            self.assertTrue(installer.validate())
            shipped.unlink()
            self.assertFalse(installer.validate())


if __name__ == "__main__":
    unittest.main()
