import json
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


class FinishActionTests(unittest.TestCase):
    """`update_state.sh finish` — the one-command completion duty."""

    def setUp(self):
        if shutil.which("bash") is None:
            raise unittest.SkipTest("bash not available")
        if shutil.which("jq") is None:
            raise unittest.SkipTest("jq not available")
        import tempfile

        self.tmp = Path(tempfile.mkdtemp(prefix="finish-test-"))
        scripts = self.tmp / ".agents" / "skills" / "slp-state" / "scripts"
        scripts.mkdir(parents=True)
        for src in STATE_SCRIPTS.glob("*.sh"):
            shutil.copy2(src, scripts / src.name)
        self.state_scripts = scripts

        # Stub transport: records the exact args it receives.
        collab = self.tmp / ".agents" / "skills" / "slp-collab" / "scripts"
        collab.mkdir(parents=True)
        self.send_log = self.tmp / "send.log"
        self.send_stub = collab / "slp-send.sh"
        self._write_send_stub(exit_code=0)

        self.peer = "xp-peer"
        out = run("bash", scripts / "init_peer.sh", self.peer, self.tmp)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.peer_dir = self.tmp / "herdr-context" / self.peer
        self.answer = self.peer_dir / "001-answer-2026-01-01-demo.md"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _write_send_stub(self, exit_code: int):
        self.send_stub.write_text(
            "#!/usr/bin/env bash\n"
            f'printf "target=%s\\nmessage=%s\\n" "$1" "$2" >> "{self.send_log}"\n'
            f"exit {exit_code}\n",
            encoding="utf-8",
        )
        self.send_stub.chmod(0o755)

    def write_handback(self, text: str | None = None, path: Path | None = None):
        target = path if path is not None else self.answer
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            text
            if text is not None
            else "# HANDBACK 001 — demo\n\n**Disposition:** CONFIRM\n\n## Terminal sentinel\n- `TASK_COMPLETE`\n",
            encoding="utf-8",
        )
        return target

    def start(self, task="001"):
        out = run("bash", self.state_scripts / "update_state.sh", "start", self.peer, task)
        self.assertEqual(out.returncode, 0, out.stderr)
        return out

    def finish(self, *extra):
        rel = f"herdr-context/{self.peer}/{self.answer.name}"
        return run(
            "bash",
            self.state_scripts / "update_state.sh",
            "finish",
            self.peer,
            "001",
            rel,
            *extra,
        )

    def status(self):
        return json.loads(
            (self.peer_dir / "_state" / "status.json").read_text(encoding="utf-8")
        )

    # ---------- happy path ----------

    def test_happy_path_updates_state_and_notifies(self):
        self.start()
        self.write_handback()
        out = self.finish("CONFIRM", "did the thing")
        self.assertEqual(out.returncode, 0, out.stderr)

        st = self.status()
        self.assertEqual(st["state"], "idle")
        self.assertIsNone(st["current_task"])
        self.assertEqual(st["last_task"], "001")
        self.assertEqual(
            st["last_answer_path"], f"herdr-context/{self.peer}/{self.answer.name}"
        )
        self.assertEqual(st["last_answer_summary"], "did the thing")

        # compact regenerated by the shared do_done path
        self.assertIn("last_completed: 001", (self.peer_dir / "_state" / "context-compact.md").read_text(encoding="utf-8"))

        # canonical [DONE] callback, built by the tool
        msg = self.send_log.read_text(encoding="utf-8")
        self.assertIn("target=Lead", msg)
        self.assertIn(
            f"message=[DONE] {self.peer}: herdr-context/{self.peer}/{self.answer.name} — CONFIRM",
            msg,
        )

    def test_verdict_is_uppercased_for_the_callback(self):
        self.start()
        self.write_handback()
        out = self.finish("confirm_with_fixes", "s")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("— CONFIRM_WITH_FIXES", self.send_log.read_text(encoding="utf-8"))
        self.assertEqual(self.status()["state"], "idle")

    def test_trailer_prints_fresh_fp(self):
        self.start()
        self.write_handback()
        out = self.finish("CONFIRM", "s")
        self.assertRegex(out.stdout, r"(?m)^fp: ([0-9a-f]{8}|WEAK-\d+)$")

    # ---------- fail-closed guards ----------

    def test_invalid_verdict_fails_without_touching_state(self):
        self.start()
        self.write_handback()
        out = self.finish("MAYBE", "s")
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("invalid verdict", out.stderr)
        self.assertEqual(self.status()["state"], "busy")
        self.assertFalse(self.send_log.exists())

    def test_blocked_is_rejected_as_not_a_completion(self):
        self.start()
        self.write_handback()
        out = self.finish("BLOCKED", "s")
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("BLOCKED is not a completion verdict", out.stderr)
        # and it must tell the peer the correct path
        self.assertIn("done", out.stderr)
        self.assertEqual(self.status()["state"], "busy")
        self.assertFalse(self.send_log.exists())

    def test_missing_answer_file_fails_closed(self):
        self.start()
        out = self.finish("CONFIRM", "s")
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("answer file not found", out.stderr)
        self.assertEqual(self.status()["state"], "busy")

    def test_handback_without_sentinel_is_refused(self):
        self.start()
        self.write_handback(text="just some notes\n")
        out = self.finish("CONFIRM", "s")
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("Terminal sentinel", out.stderr)
        self.assertEqual(self.status()["state"], "busy")
        self.assertFalse(self.send_log.exists())

    def test_whitespace_in_path_fails_early(self):
        self.start()
        spaced = self.peer_dir / "sub dir" / "002-answer-x.md"
        self.write_handback(path=spaced)
        out = run(
            "bash",
            self.state_scripts / "update_state.sh",
            "finish",
            self.peer,
            "001",
            f"herdr-context/{self.peer}/sub dir/002-answer-x.md",
            "CONFIRM",
            "s",
        )
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("whitespace", out.stderr)
        self.assertEqual(self.status()["state"], "busy")
        self.assertFalse(self.send_log.exists())

    # ---------- transport failure handling ----------

    def test_send_failure_still_commits_state(self):
        self.start()
        self.write_handback()
        self._write_send_stub(exit_code=1)
        out = self.finish("CONFIRM", "s")
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("notification FAILED", out.stderr)
        self.assertIn("Retry only the notification", out.stderr)
        # the state update must NOT be lost
        st = self.status()
        self.assertEqual(st["state"], "idle")
        self.assertEqual(st["last_task"], "001")

    def test_missing_send_script_still_commits_state(self):
        self.start()
        self.write_handback()
        self.send_stub.unlink()
        out = self.finish("CONFIRM", "s")
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("slp-send.sh was not found", out.stderr)
        self.assertEqual(self.status()["state"], "idle")

    # ---------- regression: done stays state-only ----------

    def test_done_does_not_notify(self):
        self.start()
        self.write_handback()
        out = run(
            "bash",
            self.state_scripts / "update_state.sh",
            "done",
            self.peer,
            "001",
            f"herdr-context/{self.peer}/{self.answer.name}",
            "state only",
        )
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(self.status()["state"], "idle")
        self.assertFalse(self.send_log.exists(), "done must not send anything")


class FinishContractTests(unittest.TestCase):
    def read(self, relative_path: str) -> str:
        return (CONTENT / relative_path).read_text(encoding="utf-8")

    def test_sync_repair_documented_where_the_lead_looks(self):
        lead = self.read("skills/slp-lead/SKILL.md")
        collab = self.read("skills/slp-collab/SKILL.md")
        init = self.read("skills/slp-init/SKILL.md")
        for doc in (lead, collab, init):
            self.assertIn("sync", doc)
        # the Lead must be told a dispatched row + existing answer = missed callback
        self.assertIn("taskctl.sh sync", lead)
        self.assertIn("missed callback", lead)
        # auto-binding is documented next to the CLI
        self.assertIn("auto-bind", collab)

    def test_completion_duty_documented_across_layers(self):
        peer = self.read("skills/slp-peer/SKILL.md")
        state = self.read("skills/slp-state/SKILL.md")
        collab = self.read("skills/slp-collab/SKILL.md")
        baseline = self.read("skills/slp-peer-knowledge/references/COMMON-BASELINE.md")

        for doc in (peer, state, collab, baseline):
            self.assertIn("update_state.sh finish", doc)
        # BLOCKED must be explicitly excluded from the completion verdict set.
        self.assertIn("not a completion", peer)
        self.assertIn("not a completion", state)

    def test_finish_is_not_a_new_script(self):
        # The completion duty must live in update_state.sh — no extra script.
        script = self.read("skills/slp-state/scripts/update_state.sh")
        self.assertIn("finish)", script)
        self.assertIn("do_done", script)
        stray = list(STATE_SCRIPTS.glob("finish*.sh"))
        self.assertEqual(stray, [], f"unexpected new script(s): {stray}")


class TaskctlBindingAndSyncTests(unittest.TestCase):
    """taskctl: request-path binding on `new` + `sync` reconciliation ladder."""

    TASKCTL_SRC = SKILLS / "slp-collab" / "scripts" / "taskctl.sh"

    def setUp(self):
        if shutil.which("bash") is None:
            raise unittest.SkipTest("bash not available")
        for tool in ("jq", "python3"):
            if shutil.which(tool) is None:
                raise unittest.SkipTest(f"{tool} not available")
        import tempfile

        self.tmp = Path(tempfile.mkdtemp(prefix="taskctl-test-"))
        scripts = self.tmp / ".agents" / "skills" / "slp-collab" / "scripts"
        scripts.mkdir(parents=True)
        for src in self.TASKCTL_SRC.parent.iterdir():
            if src.is_file():
                shutil.copy2(src, scripts / src.name)
        self.taskctl = scripts / "taskctl.sh"

        ctx = self.tmp / "herdr-context"
        (ctx / "_registry").mkdir(parents=True)
        (ctx / "_registry" / "peers.json").write_text(
            json.dumps(
                {
                    "schema_version": 1,
                    "Lead": {"logical_name": "Lead", "pane_id": "w1:p1"},
                    "peers": {
                        "engineer-x": {
                            "logical_name": "engineer-x",
                            "role": "engineer",
                            "pane_id": "w1:p2",
                        }
                    },
                }
            ),
            encoding="utf-8",
        )
        self.peer_dir = ctx / "engineer-x"
        self.peer_dir.mkdir(parents=True)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def tc(self, *args, check=True):
        out = run("env", "CONTEXT_DIR=herdr-context", "bash", self.taskctl, *args, cwd=self.tmp)
        if check:
            self.assertEqual(out.returncode, 0, f"{args}: {out.stderr}")
        return out

    def tasks(self):
        return json.loads(
            (self.tmp / "herdr-context" / "_tasks" / "tasks.json").read_text(encoding="utf-8")
        )

    def task(self, task_id):
        return self.tasks()["tasks"][task_id]

    # ---------- `new` binds the request path ----------

    def test_new_autobinds_single_conventional_request_file(self):
        req = self.peer_dir / "001-request-2026-01-01-demo.md"
        req.write_text("# req\n", encoding="utf-8")
        out = self.tc("new", "engineer-x", "demo")
        task_id = out.stdout.strip().splitlines()[-1].strip()
        self.assertEqual(task_id, "001")
        self.assertEqual(
            self.task("001")["request_path"],
            "herdr-context/engineer-x/001-request-2026-01-01-demo.md",
        )

    def test_new_without_request_file_stays_empty_and_does_not_fail(self):
        out = self.tc("new", "engineer-x", "no request yet")
        self.assertEqual(out.returncode, 0)
        task_id = out.stdout.strip().splitlines()[-1].strip()
        self.assertEqual(self.task(task_id)["request_path"], "")

    def test_new_warns_and_stays_empty_when_ambiguous(self):
        (self.peer_dir / "010-request-a.md").write_text("# a\n", encoding="utf-8")
        (self.peer_dir / "010-request-b.md").write_text("# b\n", encoding="utf-8")
        out = self.tc("new", "engineer-x", "ambiguous", "--id=010")
        self.assertIn("WARNING", out.stderr)
        self.assertEqual(self.task("010")["request_path"], "")

    def test_explicit_request_wins_over_convention(self):
        (self.peer_dir / "001-request-2026-01-01-demo.md").write_text("# req\n", encoding="utf-8")
        self.tc("new", "engineer-x", "explicit", "--request=herdr-context/engineer-x/custom.md")
        self.assertEqual(
            self.task("001")["request_path"], "herdr-context/engineer-x/custom.md"
        )

    # ---------- `sync` reconciliation ladder ----------

    def _legacy_dispatched_task(self):
        """A task with no bound request path — the shape that stranded task 043."""
        self.tc("new", "engineer-x", "legacy")
        self.tc("dispatch", "001")
        t = self.task("001")
        self.assertEqual(t["request_path"], "")
        self.assertEqual(t["status"], "dispatched")
        return t

    def test_sync_resolves_task_with_no_bound_paths(self):
        self._legacy_dispatched_task()
        (self.peer_dir / "001-answer-2026-01-02-done.md").write_text(
            "# HANDBACK 001\n\n**Disposition:** CONFIRM_WITH_FIXES\n\n## Terminal sentinel\n- `TASK_COMPLETE`\n",
            encoding="utf-8",
        )
        self.tc("sync")
        t = self.task("001")
        self.assertEqual(t["status"], "done")
        self.assertEqual(
            t["answer_path"], "herdr-context/engineer-x/001-answer-2026-01-02-done.md"
        )
        self.assertEqual(t["verdict"], "CONFIRM_WITH_FIXES")
        self.assertTrue(t["callback_recorded"])

    def test_sync_is_idempotent(self):
        self._legacy_dispatched_task()
        (self.peer_dir / "001-answer-2026-01-02-done.md").write_text(
            "**Disposition:** CONFIRM\n", encoding="utf-8"
        )
        self.tc("sync")
        before = self.tasks()["tasks"]
        self.tc("sync")
        self.assertEqual(before, self.tasks()["tasks"])

    def test_sync_ignores_orphan_answer_file_without_failing(self):
        self.tc("new", "engineer-x", "still pending")
        (self.peer_dir / "099-answer-2026-01-09-orphan.md").write_text(
            "**Disposition:** CONFIRM\n", encoding="utf-8"
        )
        out = self.tc("sync")
        self.assertEqual(out.returncode, 0)
        self.assertEqual(self.task("001")["status"], "pending")
        self.assertEqual(self.task("001")["answer_path"], "")


if __name__ == "__main__":
    unittest.main()
