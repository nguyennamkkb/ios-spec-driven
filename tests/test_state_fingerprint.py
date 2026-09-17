import datetime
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


def run(*args, cwd=None, timeout=30, input=None):
    return subprocess.run(
        [str(a) for a in args],
        capture_output=True,
        text=True,
        cwd=cwd,
        timeout=timeout,
        input=input,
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


class _FinishFixtureBase(unittest.TestCase):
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

class FinishActionTests(_FinishFixtureBase):
    """`finish` — the one-command completion duty for the STANDARD/FULL lanes."""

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


class NoteActionTests(_FinishFixtureBase):
    """`update_state.sh note` — NOTICE/MICRO completion: no handback file, one tasklog line."""

    def note(self, verdict="CONFIRM", evidence="did the thing -> exit 0", task="001"):
        return run(
            "bash",
            self.state_scripts / "update_state.sh",
            "note",
            self.peer,
            task,
            verdict,
            evidence,
        )

    def tasklog(self):
        return (self.peer_dir / "_state" / "tasklog.md").read_text(encoding="utf-8")

    def test_note_requires_no_handback_file(self):
        self.start()
        self.assertFalse(self.answer.exists())
        out = self.note()
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertFalse(self.answer.exists())
        s = self.status()
        self.assertEqual(s["state"], "idle")
        self.assertEqual(s["last_task"], "001")
        self.assertEqual(s["last_answer_summary"], "did the thing -> exit 0")

    def test_note_appends_one_tasklog_line(self):
        self.start()
        self.note(evidence="first -> ok")
        self.note(evidence="second -> ok")
        lines = [l for l in self.tasklog().splitlines() if l and not l.startswith("#") and not l.startswith(">")]
        self.assertEqual(len(lines), 2)
        self.assertEqual(lines[0].split("|")[0].strip(), "001")
        self.assertEqual(lines[0].split("|")[1].strip(), "CONFIRM")
        self.assertIn("first -> ok", lines[0])

    def test_note_sends_the_pathless_done_callback(self):
        self.start()
        self.note(verdict="PARTIAL", evidence="needs a human call")
        sent = self.send_log.read_text(encoding="utf-8")
        self.assertIn("target=Lead", sent)
        self.assertIn("[DONE] xp-peer: #001 PARTIAL — needs a human call", sent)

    def test_note_rejects_an_invalid_verdict(self):
        self.start()
        out = self.note(verdict="MAYBE")
        self.assertNotEqual(out.returncode, 0)
        self.assertFalse((self.peer_dir / "_state" / "tasklog.md").exists())

    def test_note_rejects_the_tasklog_separator(self):
        self.start()
        out = self.note(evidence="a | b")
        self.assertNotEqual(out.returncode, 0)

    def test_note_reports_a_transport_failure_without_losing_state(self):
        self.start()
        self._write_send_stub(exit_code=1)
        out = self.note()
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("State updated", out.stderr)
        self.assertEqual(self.status()["state"], "idle")


class SlpSendArtifactTests(unittest.TestCase):
    """`slp-send.sh request|answer` — canonical artifact creation, shared by both sides."""

    SEND_SRC = SKILLS / "slp-collab" / "scripts" / "slp-send.sh"
    TASKCTL_SRC = SKILLS / "slp-collab" / "scripts" / "taskctl.sh"

    def setUp(self):
        if shutil.which("bash") is None:
            raise unittest.SkipTest("bash not available")
        for tool in ("jq", "python3"):
            if shutil.which(tool) is None:
                raise unittest.SkipTest(f"{tool} not available")
        import tempfile

        self.tmp = Path(tempfile.mkdtemp(prefix="artifact-test-"))
        scripts = self.tmp / ".agents" / "skills" / "slp-collab" / "scripts"
        scripts.mkdir(parents=True)
        for src in (self.SEND_SRC, self.TASKCTL_SRC):
            shutil.copy2(src, scripts / src.name)
        self.send = scripts / "slp-send.sh"
        self.taskctl = scripts / "taskctl.sh"

        ctx = self.tmp / "herdr-context"
        (ctx / "_registry").mkdir(parents=True)
        (ctx / "_registry" / "peers.json").write_text(
            json.dumps(
                {
                    "schema_version": 1,
                    "Lead": {"logical_name": "Lead", "pane_id": "w1:p1"},
                    "peers": {
                        "engineer-pi": {
                            "logical_name": "engineer-pi",
                            "role": "engineer",
                            "pane_id": "w1:p2",
                        }
                    },
                }
            ),
            encoding="utf-8",
        )
        self.ctx = ctx
        self.peer_dir = ctx / "engineer-pi"
        self.peer_dir.mkdir(parents=True)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def send_run(self, *args, stdin=None, check=True):
        out = run("bash", self.send, *args, cwd=self.tmp, input=stdin)
        if check:
            self.assertEqual(out.returncode, 0, f"{args}: {out.stderr}")
        return out

    def tc(self, *args):
        return run("env", "CONTEXT_DIR=herdr-context", "bash", self.taskctl, *args, cwd=self.tmp)

    def task(self, task_id):
        db = self.ctx / "_tasks" / "tasks.json"
        return json.loads(db.read_text(encoding="utf-8"))["tasks"][task_id]

    def artifacts(self):
        return sorted(p.name for p in self.peer_dir.glob("*.md"))

    # ---------- naming ----------

    def test_request_name_is_canonical_with_local_date_and_ascii_slug(self):
        out = self.send_run(
            "request", "engineer-pi", "auto", "Mở suy ngẫm cùng Lumi",
            "--lane=standard", "--lease=write: a.swift", "--origin=Human",
            stdin="## Outcome\n- x\n",
        )
        rel = out.stdout.strip().splitlines()[0]
        name = Path(rel).name
        self.assertEqual(
            name,
            f"001-request-{datetime.date.today().isoformat()}-mo-suy-ngam-cung-lumi.md",
        )
        self.assertNotIn(":", name)   # never a `date -u +%T` timestamp
        self.assertNotIn("T", name.replace("-", ""))

    def test_request_header_and_stdin_body(self):
        self.send_run(
            "request", "engineer-pi", "005", "Ship the thing",
            "--lane=full", "--lease=no-write", "--origin=Human",
            stdin="## Outcome\n- do the thing\n",
        )
        text = (self.peer_dir / self.artifacts()[0]).read_text(encoding="utf-8")
        self.assertIn("# 005 — Ship the thing", text)
        self.assertIn("Lane: FULL · lease: no-write · origin: Human", text)
        self.assertIn("- do the thing", text)

    def test_request_without_stdin_writes_the_section_skeleton(self):
        self.send_run("request", "engineer-pi", "006", "Skeleton", "--lane=standard", stdin=None)
        text = (self.peer_dir / self.artifacts()[0]).read_text(encoding="utf-8")
        for section in ("## Outcome", "## Scope", "## Knowledge", "## Verify", "## Done"):
            self.assertIn(section, text)

    # ---------- refusals ----------

    def test_request_refuses_the_no_file_lanes(self):
        for lane in ("notice", "micro"):
            out = self.send_run(
                "request", "engineer-pi", "auto", "X", f"--lane={lane}", stdin="", check=False
            )
            self.assertNotEqual(out.returncode, 0)
            self.assertIn("update_state.sh note", out.stderr)
            self.assertEqual(self.artifacts(), [])

    def test_request_refuses_to_clobber(self):
        self.send_run("request", "engineer-pi", "001", "Same", "--lane=standard", stdin="")
        out = self.send_run(
            "request", "engineer-pi", "001", "Same", "--lane=standard", stdin="", check=False
        )
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("already exists", out.stderr)
        self.send_run("request", "engineer-pi", "001", "Same", "--lane=standard",
                      "--force", stdin="")   # --force is the escape hatch

    def test_request_needs_an_explicit_lane_when_the_task_does_not_exist(self):
        out = self.send_run("request", "engineer-pi", "009", "No lane", stdin="", check=False)
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("--lane", out.stderr)

    # ---------- answer ----------

    def _standard_task(self, task_id="020", title="Review list view", lane="standard"):
        self.tc("new", "engineer-pi", title, f"--lane={lane}", f"--id={task_id}")
        return task_id

    def test_answer_uses_the_ledger_title_and_appends_the_sentinel(self):
        self._standard_task()
        out = self.send_run("answer", "engineer-pi", "020", "PARTIAL", stdin="## Scope actually handled\n- a\n")
        rel = out.stdout.strip().splitlines()[0]
        self.assertEqual(Path(rel).name, f"020-answer-{datetime.date.today().isoformat()}-review-list-view.md")
        text = (self.peer_dir / Path(rel).name).read_text(encoding="utf-8")
        self.assertIn("# HANDBACK 020 — Review list view", text)
        self.assertIn("**Disposition:** PARTIAL", text)
        self.assertIn("## Terminal sentinel", text)
        # the printed finish line must carry the very path that was created
        self.assertIn(rel, out.stderr)

    def test_answer_refuses_a_no_file_lane(self):
        self._standard_task(task_id="021", title="Ack", lane="notice")
        out = self.send_run("answer", "engineer-pi", "021", "CONFIRM", stdin="", check=False)
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("update_state.sh note", out.stderr)

    def test_answer_rejects_an_invalid_verdict(self):
        self._standard_task(task_id="022")
        for bad in ("MAYBE", "PENDING", "CONFIRM|REJECT"):
            out = self.send_run("answer", "engineer-pi", "022", bad, stdin="", check=False)
            self.assertNotEqual(out.returncode, 0, bad)

    # ---------- shapes / contracts ----------

    def test_request_prints_the_taskctl_binding_line(self):
        out = self.send_run("request", "engineer-pi", "auto", "Jump", "--lane=standard", stdin="")
        self.assertIn("taskctl.sh new engineer-pi", out.stderr)
        self.assertIn("--id=001 --lane=standard", out.stderr)

    def test_auto_id_is_the_next_free_number(self):
        self.tc("new", "engineer-pi", "first", "--lane=standard", "--id=001")
        out = self.send_run("request", "engineer-pi", "auto", "Second", "--lane=standard", stdin="")
        self.assertEqual(Path(out.stdout.strip().splitlines()[0]).name.split("-")[0], "002")

    def test_taskctl_new_autobinds_the_tool_named_file(self):
        out = self.send_run("request", "engineer-pi", "auto", "Bind me", "--lane=standard", stdin="")
        rel = out.stdout.strip().splitlines()[0]
        created = self.tc("new", "engineer-pi", "Bind me", "--lane=standard")
        task_id = created.stdout.strip().splitlines()[-1].strip()
        self.assertEqual(self.task(task_id)["request_path"], rel)

    def test_artifact_subcommands_come_before_the_transport_preconditions(self):
        """They must not need herdr, the registry or the lock (a Peer runs them)."""
        body = self.SEND_SRC.read_text(encoding="utf-8")
        branch = body.index("request|answer)")
        for guard in ('command -v herdr', 'REGISTRY="$SLP_ROOT'):
            self.assertGreater(body.index(guard), branch, guard)

    def test_docs_point_at_the_tool_instead_of_hand_named_files(self):
        lead = (SKILLS / "slp-lead" / "SKILL.md").read_text(encoding="utf-8")
        peer = (SKILLS / "slp-peer" / "SKILL.md").read_text(encoding="utf-8")
        collab = (SKILLS / "slp-collab" / "SKILL.md").read_text(encoding="utf-8")
        for doc in (lead, peer, collab):
            self.assertIn("slp-send.sh", doc)
            self.assertIn("date -u", doc)  # the warning not to use it for filenames
        self.assertIn("slp-send.sh request", lead)
        self.assertIn("slp-send.sh answer", peer)
        self.assertIn("Never hand-name", collab)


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

    # ---------- completion semantics: callback / verify (one event, verdict->status) ----------

    def db_path(self):
        return self.tmp / "herdr-context" / "_tasks" / "tasks.json"

    def events_for(self, task_id):
        return [e for e in self.tasks()["events"] if e.get("task_id") == task_id]

    def _dispatched(self, task_id):
        (self.peer_dir / f"{task_id}-request-2026-01-01-r.md").write_text("# req\n", encoding="utf-8")
        self.tc("new", "engineer-x", "t", f"--id={task_id}")
        self.tc("dispatch", task_id)

    def _answer(self, task_id, disposition):
        return self.peer_dir / f"{task_id}-answer-2026-01-02-a.md"

    def _write_answer(self, task_id, disposition):
        f = self._answer(task_id, disposition)
        f.write_text(
            f"# HANDBACK {task_id}\n\n**Disposition:** {disposition}\n\n## Terminal sentinel\n- `TASK_COMPLETE`\n",
            encoding="utf-8",
        )
        return f

    def _rel(self, task_id):
        return f"herdr-context/engineer-x/{task_id}-answer-2026-01-02-a.md"

    def test_callback_records_exactly_one_event(self):
        self._dispatched("001")
        self._write_answer("001", "CONFIRM")
        self.tc("callback", "engineer-x", self._rel("001"), "CONFIRM")
        types = [e["type"] for e in self.events_for("001")]
        self.assertEqual(types.count("task.completed"), 1)
        self.assertEqual(types.count("task.verified"), 0)

    def test_callback_canonicalizes_absolute_path_to_workspace_relative(self):
        self._dispatched("001")
        ans = self._write_answer("001", "CONFIRM")
        self.tc("callback", "engineer-x", str(ans.resolve()), "CONFIRM")
        self.assertEqual(self.task("001")["answer_path"], self._rel("001"))

    def test_completion_verdicts_finish_the_task_and_keep_the_peer_verdict(self):
        # A handback is the peer saying "I am done"; a PARTIAL review is a
        # finished task, not a blocked one. Rework goes through `reopen`.
        for i, verdict in enumerate(("PARTIAL", "CHALLENGE", "REJECT"), start=1):
            task_id = f"{i:03d}"
            self._dispatched(task_id)
            self._write_answer(task_id, verdict)
            self.tc("callback", "engineer-x", self._rel(task_id), verdict)
            t = self.task(task_id)
            self.assertEqual(t["status"], "done", verdict)
            self.assertEqual(t["verdict"], verdict)
            self.assertIsNotNone(t["completed_at"], verdict)

    def test_reopen_returns_a_closed_task_to_pending_and_stays_dispatchable(self):
        self._dispatched("001")
        self._write_answer("001", "REJECT")
        self.tc("callback", "engineer-x", self._rel("001"), "REJECT")
        self.assertEqual(self.task("001")["status"], "done")
        self.tc("reopen", "001")
        t = self.task("001")
        self.assertEqual(t["status"], "pending")
        self.assertIsNone(t["completed_at"])
        self.assertEqual(t["verdict"], "REJECT")  # history kept
        self.tc("dispatch", "001")
        self.assertEqual(self.task("001")["status"], "dispatched")

    def test_reopen_refuses_an_open_task(self):
        self._dispatched("001")
        out = self.tc("reopen", "001", check=False)
        self.assertNotEqual(out.returncode, 0)
        self.assertEqual(self.task("001")["status"], "dispatched")

    def test_blocked_handback_closes_as_blocked(self):
        self._dispatched("001")
        (self.peer_dir / "001-answer-2026-01-02-a.md").write_text(
            "**Disposition:** BLOCKED\n", encoding="utf-8"
        )
        self.tc("sync")
        t = self.task("001")
        self.assertEqual(t["status"], "blocked")
        self.assertIsNone(t["completed_at"])

    def test_verify_never_overwrites_the_peer_verdict(self):
        """The live defect: a PARTIAL review showed as CONFIRM after acceptance."""
        self._dispatched("001")
        self._write_answer("001", "PARTIAL")
        self.tc("callback", "engineer-x", self._rel("001"), "PARTIAL")
        self.tc("verify", "001", "CONFIRM")
        t = self.task("001")
        self.assertEqual(t["verdict"], "PARTIAL")   # the peer's assessment
        self.assertEqual(t["acceptance"], "CONFIRM")  # Lead's ruling
        self.assertEqual(t["status"], "done")
        self.assertIsNotNone(t["accepted_at"])

    def test_verify_accepts_every_completion_verdict(self):
        for i, verdict in enumerate(
            ("CONFIRM", "CONFIRM_WITH_FIXES", "PARTIAL", "CHALLENGE", "REJECT"), start=1
        ):
            task_id = f"{i:03d}"
            self._dispatched(task_id)
            self.tc("verify", task_id, verdict)
            self.assertEqual(self.task(task_id)["acceptance"], verdict)

    def test_sync_restores_a_verdict_overwritten_by_an_earlier_tool(self):
        """Self-heal: the handback owns `.verdict`; acceptance must not lose it.

        Mirrors the live record: answer_path bound, status done, and a verdict
        that an earlier tool overwrote.
        """
        self._dispatched("001")
        self._write_answer("001", "PARTIAL")
        data = json.loads(self.db_path().read_text(encoding="utf-8"))
        data["tasks"]["001"]["status"] = "done"
        data["tasks"]["001"]["completed_at"] = "2026-01-02T00:00:00Z"
        data["tasks"]["001"]["answer_path"] = self._rel("001")
        data["tasks"]["001"]["callback_recorded"] = True
        data["tasks"]["001"]["verdict"] = "CONFIRM"  # as clobbered before the fix
        self.db_path().write_text(json.dumps(data), encoding="utf-8")
        self.tc("sync")
        self.assertEqual(self.task("001")["verdict"], "PARTIAL")

    def test_sync_preserves_the_original_completion_time(self):
        self._dispatched("001")
        self._write_answer("001", "CONFIRM")
        self.tc("callback", "engineer-x", self._rel("001"), "CONFIRM")
        first = self.task("001")["completed_at"]
        self.assertIsNotNone(first)
        self.tc("sync")  # a repair pass must not move the completion time
        self.assertEqual(self.task("001")["completed_at"], first)

    def test_dashboard_separates_peer_verdict_from_acceptance(self):
        self._dispatched("001")
        self._write_answer("001", "PARTIAL")
        self.tc("callback", "engineer-x", self._rel("001"), "PARTIAL")
        self.tc("verify", "001", "CONFIRM")
        self.tc("dashboard")
        md = (self.tmp / "herdr-context" / "_tasks" / "DASHBOARD.md").read_text(encoding="utf-8")
        self.assertIn("| Verdict (peer) | Accepted |", md)
        row = [l for l in md.splitlines() if l.startswith("| 001 ")]
        self.assertTrue(row, md)
        self.assertIn("| PARTIAL | CONFIRM |", row[0])

    def test_verify_is_idempotent(self):
        self._dispatched("001")
        self._write_answer("001", "CONFIRM")
        self.tc("callback", "engineer-x", self._rel("001"), "CONFIRM")
        self.tc("verify", "001", "CONFIRM")
        before = self.events_for("001")
        out = self.tc("verify", "001", "CONFIRM")
        self.assertIn("unchanged", out.stdout)
        self.assertEqual(self.events_for("001"), before)

    def test_callback_plus_acceptance_is_exactly_four_events(self):
        self._dispatched("001")
        self._write_answer("001", "CONFIRM")
        self.tc("callback", "engineer-x", self._rel("001"), "CONFIRM")
        self.tc("verify", "001", "CONFIRM")
        types = [e["type"] for e in self.events_for("001")]
        self.assertEqual(
            types, ["task.new", "task.dispatched", "task.completed", "task.verified"]
        )

    def test_sync_resolves_absolute_answer_with_relative_request(self):
        """The shape callback used to write: absolute answer_path + relative request_path."""
        ans = self.peer_dir / "001-answer-2026-01-02-a.md"
        ans.write_text("**Disposition:** CONFIRM\n", encoding="utf-8")
        (self.peer_dir / "001-request-2026-01-01-r.md").write_text("# req\n", encoding="utf-8")
        self.tc("new", "engineer-x", "t", "--id=001",
                "--request=herdr-context/engineer-x/001-request-2026-01-01-r.md")
        self.tc("dispatch", "001")
        data = json.loads(self.db_path().read_text(encoding="utf-8"))
        data["tasks"]["001"]["answer_path"] = str(ans.resolve())
        self.db_path().write_text(json.dumps(data), encoding="utf-8")
        self.tc("sync")
        t = self.task("001")
        self.assertEqual(t["status"], "done")
        self.assertEqual(t["answer_path"], "herdr-context/engineer-x/001-answer-2026-01-02-a.md")

    def test_dashboard_relativizes_absolute_artifact_paths(self):
        self.tc("new", "engineer-x", "t", "--id=001")
        data = json.loads(self.db_path().read_text(encoding="utf-8"))
        data["tasks"]["001"]["status"] = "done"
        data["tasks"]["001"]["completed_at"] = "2026-01-02T00:00:00Z"
        data["tasks"]["001"]["answer_path"] = (
            "/abs/prefix/herdr-context/engineer-x/001-answer-2026-01-02-a.md"
        )
        self.db_path().write_text(json.dumps(data), encoding="utf-8")
        self.tc("dashboard")
        md = (self.tmp / "herdr-context" / "_tasks" / "DASHBOARD.md").read_text(encoding="utf-8")
        self.assertIn("../engineer-x/001-answer-2026-01-02-a.md", md)
        self.assertNotIn("/abs/prefix", md)


class SlpOpenRoleResolutionTests(unittest.TestCase):
    """slp-open.sh must resolve a VALID role, never a silent 'generalist'."""

    OPEN_SRC = SKILLS / "slp-collab" / "scripts" / "slp-open.sh"

    def setUp(self):
        if shutil.which("bash") is None:
            raise unittest.SkipTest("bash not available")
        for tool in ("jq",):
            if shutil.which(tool) is None:
                raise unittest.SkipTest(f"{tool} not available")
        import tempfile

        self.tmp = Path(tempfile.mkdtemp(prefix="slp-open-test-"))

        # Mirror the installed layout: slp-open derives SLP_ROOT as
        # <root>/.agents/skills/slp-collab/scripts/../../../..
        scripts = self.tmp / ".agents" / "skills" / "slp-collab" / "scripts"
        scripts.mkdir(parents=True)
        shutil.copy2(self.OPEN_SRC, scripts / "slp-open.sh")
        state_scripts = self.tmp / ".agents" / "skills" / "slp-state" / "scripts"
        state_scripts.mkdir(parents=True)
        for src in STATE_SCRIPTS.glob("*.sh"):
            shutil.copy2(src, state_scripts / src.name)
        self.open_script = scripts / "slp-open.sh"

        # Stub herdr: no live tabs, create returns a pane, agents "starting"
        # (so no bootstrap injection path is exercised).
        bindir = self.tmp / "bin"
        bindir.mkdir()
        stub = bindir / "herdr"
        stub.write_text(
            "#!/usr/bin/env bash\n"
            'case "$1 $2" in\n'
            '  "tab list")   echo \'{"result":{"tabs":[]}}\' ;;\n'
            '  "pane list")  echo \'{"result":{"panes":[]}}\' ;;\n'
            '  "tab create") echo \'{"result":{"root_pane":{"pane_id":"w9:p1"}}}\' ;;\n'
            '  "agent list") echo \'{"result":{"agents":[{"pane_id":"w9:p1","workspace_id":"w9","agent_status":"starting"}]}}\' ;;\n'
            "  *) exit 0 ;;\n"
            "esac\n",
            encoding="utf-8",
        )
        stub.chmod(0o755)
        self.path_prefix = str(bindir)

        ctx = self.tmp / "herdr-context"
        (ctx / "_registry").mkdir(parents=True)
        self.registry_path = ctx / "_registry" / "peers.json"
        self.registry_path.write_text(
            json.dumps(
                {
                    "schema_version": 1,
                    "updated_at": "2026-01-01T00:00:00Z",
                    "Lead": {"logical_name": "Lead", "pane_id": "w1:p1"},
                    "peers": {},
                }
            ),
            encoding="utf-8",
        )
        self.ctx = ctx

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def open_peer(self, peer, *extra):
        return run(
            "env",
            f"PATH={self.path_prefix}:{os.environ.get('PATH', '')}",
            "bash",
            self.open_script,
            peer,
            "--auto-resume",
            "no",
            *extra,
            cwd=self.tmp,
        )

    def registry_role(self, peer):
        reg = json.loads(self.registry_path.read_text(encoding="utf-8"))
        return (reg["peers"].get(peer) or {}).get("role")

    def set_registry(self, peer, **fields):
        reg = json.loads(self.registry_path.read_text(encoding="utf-8"))
        reg["peers"].setdefault(peer, {"logical_name": peer}).update(fields)
        self.registry_path.write_text(json.dumps(reg), encoding="utf-8")

    def compact(self, peer):
        path = self.ctx / peer / "_state" / "context-compact.md"
        return path.read_text(encoding="utf-8") if path.is_file() else ""

    def compact_role(self, peer):
        m = re.search(r"^- Role: (\S+)$", self.compact(peer), re.MULTILINE)
        return m.group(1) if m else None

    # ---------- happy paths ----------

    def test_role_derived_from_name_for_each_valid_prefix(self):
        for peer, expected in (
            ("designer-opencode", "designer"),
            ("engineer-pi", "engineer"),
            ("scout-omp", "scout"),
            ("reviewer-pi", "reviewer"),
        ):
            out = self.open_peer(peer)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual(self.registry_role(peer), expected)
            self.assertEqual(self.compact_role(peer), expected)

    def test_prompt_never_claims_missing_baseline(self):
        # The reported bug's signature: a peer told it has no primary baseline.
        self.open_peer("designer-opencode")
        self.assertNotIn("no primary baseline", self.compact("designer-opencode"))

    def test_explicit_role_wins(self):
        self.open_peer("ui-opencode", "--role", "reviewer")
        self.assertEqual(self.registry_role("ui-opencode"), "reviewer")

    # ---------- fail-closed ----------

    def test_invalid_flag_role_fails_closed(self):
        out = self.open_peer("scout-x", "--role", "desginer")
        self.assertEqual(out.returncode, 2, out.stdout)
        self.assertIn("invalid role", out.stderr)
        self.assertIsNone(self.registry_role("scout-x"))

    def test_name_without_role_prefix_fails_closed(self):
        out = self.open_peer("opencode2")
        self.assertEqual(out.returncode, 2, out.stdout)
        self.assertIn("valid roles", out.stderr)
        self.assertIn("no \"generalist\" fallback", out.stderr)
        self.assertIsNone(self.registry_role("opencode2"))

    # ---------- registry drift is repaired, never self-perpetuated ----------

    def test_invalid_registry_role_is_ignored_and_repaired(self):
        self.set_registry("designer-opencode", role="generalist", engine="opencode")
        out = self.open_peer("designer-opencode")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("not one of", out.stderr)
        self.assertEqual(self.registry_role("designer-opencode"), "designer")
        self.assertEqual(self.compact_role("designer-opencode"), "designer")

    def test_valid_but_conflicting_registry_role_warns(self):
        self.set_registry("engineer-pi", role="reviewer", engine="pi")
        out = self.open_peer("engineer-pi")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("disagrees with the peer name", out.stderr)

    # ---------- live peer: reconcile on the no-op path ----------

    def test_live_peer_reconciles_stale_compact_without_clobbering(self):
        self.set_registry(
            "designer-opencode", role="generalist", engine="opencode",
            pane_id="w9:p1", status="open",
        )
        compact = self.ctx / "designer-opencode" / "_state" / "context-compact.md"
        compact.parent.mkdir(parents=True)
        compact.write_text(
            "## Identity\n- Name: designer-opencode\n- Role: generalist\n- Engine: opencode\n"
            "\n## Recent Handbacks\n- **009** [CONFIRM] keep me\n",
            encoding="utf-8",
        )
        out = self.open_peer("designer-opencode")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("reconciling", out.stderr)
        self.assertEqual(self.registry_role("designer-opencode"), "designer")
        body = compact.read_text(encoding="utf-8")
        self.assertIn("- Role: designer", body)
        self.assertIn("keep me", body, "reconcile must not clobber other compact content")

    def test_reopen_closed_session_repairs_role(self):
        # The next-day flow: a closed peer is reopened through the main path.
        self.set_registry(
            "designer-opencode", role="generalist", engine="opencode",
            pane_id=None, status="closed_session",
        )
        out = self.open_peer("designer-opencode", "--restored")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(self.registry_role("designer-opencode"), "designer")
        self.assertEqual(self.compact_role("designer-opencode"), "designer")
        record = json.loads(self.registry_path.read_text(encoding="utf-8"))["peers"]["designer-opencode"]
        self.assertNotIn("closed_session", json.dumps(record))

    def test_compiled_compact_is_left_alone(self):
        # compile_compact.sh output has no `## Identity` block.
        self.set_registry(
            "reviewer-opencode2", role="reviewer", engine="opencode2",
            pane_id="w9:p2", status="open",
        )
        compact = self.ctx / "reviewer-opencode2" / "_state" / "context-compact.md"
        compact.parent.mkdir(parents=True)
        original = (
            "# Peer Compact — reviewer-opencode2\n**Generated:** 2026-01-02T00:00:00Z\n"
            "\n## Current State\n- last_completed: 043\n"
        )
        compact.write_text(original, encoding="utf-8")
        self.open_peer("reviewer-opencode2")
        self.assertEqual(compact.read_text(encoding="utf-8"), original)


class RoleContractTests(unittest.TestCase):
    def read(self, relative_path: str) -> str:
        return (CONTENT / relative_path).read_text(encoding="utf-8")

    def test_role_validation_documented_across_layers(self):
        init = self.read("skills/slp-init/SKILL.md")
        collab = self.read("skills/slp-collab/SKILL.md")
        knowledge = self.read("skills/slp-peer-knowledge/SKILL.md")
        for doc in (init, collab, knowledge):
            self.assertIn("scout", doc)
        self.assertIn("no `generalist` fallback", init)
        self.assertIn("fails closed", collab)
        self.assertIn("SPK-22", knowledge)
        self.assertIn("no `generalist` role", knowledge)

    def test_no_generalist_fallback_survives_in_shipped_code(self):
        # The regression signature: a silent generalist role assignment.
        opener = self.read("skills/slp-collab/scripts/slp-open.sh")
        for pattern in ('ROLE="generalist"', ":-generalist}"):
            self.assertNotIn(pattern, opener)
        # ...and it must fail closed instead of falling back.
        self.assertIn("require_valid_role", opener)
        self.assertIn('VALID_ROLES="scout engineer reviewer designer"', opener)

    def test_every_valid_role_has_a_baseline_file(self):
        refs = SKILLS / "slp-peer-knowledge" / "references"
        for role in ("SCOUT", "ENGINEER", "REVIEWER", "DESIGNER"):
            self.assertTrue(
                (refs / f"{role}-BASELINE.md").is_file(),
                f"missing {role}-BASELINE.md (slp-open maps every valid role to one)",
            )


class RequestAnswerContractTests(unittest.TestCase):
    """The envelope/handback contract: 2-line header, lanes, no hand-written callback."""

    def read(self, relative_path: str) -> str:
        return (CONTENT / relative_path).read_text(encoding="utf-8")

    def test_envelope_drops_the_identity_block_and_the_hand_written_callback(self):
        authoring = self.read("skills/slp-lead/references/ENVELOPE-AUTHORING.md")
        lead = self.read("skills/slp-lead/SKILL.md")
        for doc in (authoring, lead):
            self.assertNotIn("## Identity", doc)
            self.assertNotIn("Assignment ID:", doc)
            # No template may instruct the peer to hand-write the callback:
            # `finish` builds it. These are the literal command signatures the
            # old templates carried.
            self.assertNotIn("[DONE] <peer>: <answer-path> — CONFIRM", doc)
            self.assertNotIn("NNN-answer-YYYY-MM-DD-<topic>.md — CONFIRM", doc)
        self.assertIn("it builds the `[DONE]` callback", authoring)

    def test_headers_are_two_lines_for_b_and_c(self):
        authoring = self.read("skills/slp-lead/references/ENVELOPE-AUTHORING.md")
        self.assertIn("Lane: <STANDARD|FULL> · lease:", authoring)
        self.assertIn("**Header rule:**", authoring)

    def test_the_four_lanes_and_their_ceremony(self):
        """Lane identity is the NAME everywhere; A/B/C is not part of the vocabulary."""
        authoring = self.read("skills/slp-lead/references/ENVELOPE-AUTHORING.md")
        lead = self.read("skills/slp-lead/SKILL.md")
        group = "no files: `NOTICE`/`MICRO` · file: `STANDARD` · council: `FULL`"
        for doc in (authoring, lead):
            self.assertIn(group, doc)
        self.assertIn("four lanes", lead)
        for lane in ("NOTICE", "MICRO", "STANDARD", "FULL"):
            self.assertIn(lane, lead)
        self.assertIn("## 3. MICRO (write", authoring)
        self.assertIn("## 4. NOTICE (no file mutation", authoring)
        self.assertIn("## 5. FULL (architecture", authoring)

    def test_no_group_letters_remain_anywhere(self):
        """The A/B/C shorthand was removed: `--lane=`, the ledger, the dashboard and the
        escalation strings all use the four lane names."""
        for path in ("skills/slp-lead/SKILL.md",
                     "skills/slp-lead/references/ENVELOPE-AUTHORING.md",
                     "skills/slp-peer/SKILL.md",
                     "skills/slp-peer/references/HANDBACK_EXAMPLES.md",
                     "skills/slp-peer-knowledge/SKILL.md",
                     "skills/slp-peer-knowledge/references/COMMON-BASELINE.md",
                     "skills/slp-collab/SKILL.md",
                     "skills/slp-state/SKILL.md"):
            doc = self.read(path)
            for banned in ("Lane A", "Lane B", "Lane C", "A = chat", "A/micro", "A/notice", "needs B", "needs C"):
                self.assertNotIn(banned, doc, f"{banned!r} still in {path}")
        taskctl = self.read("skills/slp-collab/scripts/taskctl.sh")
        self.assertIn('notice|micro|standard|full', taskctl)

    def test_the_no_file_lanes_are_message_only_with_widened_gates(self):
        authoring = self.read("skills/slp-lead/references/ENVELOPE-AUTHORING.md")
        peer = self.read("skills/slp-peer/SKILL.md")
        lead = self.read("skills/slp-lead/SKILL.md")
        self.assertIn("MESSAGE ONLY", authoring)
        self.assertIn("≤3 files", authoring)
        self.assertIn("risk-bearing lines ≤15", authoring)
        self.assertNotIn("1 file only", authoring)
        # the no-file lanes write no files
        self.assertIn("write NO file", lead)
        self.assertIn("`NOTICE` / `MICRO` completion — NO handback file", peer)
        self.assertIn("update_state.sh note", peer)

    def test_escalation_is_defined_for_every_lane(self):
        peer = self.read("skills/slp-peer/SKILL.md")
        authoring = self.read("skills/slp-lead/references/ENVELOPE-AUTHORING.md")
        for doc in (peer, authoring):
            self.assertIn("needs STANDARD", doc)
            self.assertIn("needs FULL", doc)
        self.assertIn("never silently expand", peer)

    def test_the_no_file_completion_is_documented_across_layers(self):
        peer = self.read("skills/slp-peer/SKILL.md")
        common = self.read("skills/slp-peer-knowledge/references/COMMON-BASELINE.md")
        collab = self.read("skills/slp-collab/SKILL.md")
        state = self.read("skills/slp-state/SKILL.md")
        for doc in (peer, common, collab, state):
            self.assertIn("tasklog.md", doc)
            self.assertIn("note", doc)
        self.assertIn("`taskctl complete", collab.replace("taskctl.sh complete", "taskctl complete"))
        self.assertIn("sync", collab)

    def test_verify_acceptance_and_verdict_status_are_documented(self):
        lead = self.read("skills/slp-lead/SKILL.md")
        self.assertIn("never overwrites `.verdict`", lead)
        self.assertIn("Re-accepting with the same verdict is a no-op", lead)
        self.assertIn("Rework is `reopen`, never `blocked`", lead)

    def test_candidate_pin_requires_a_digest(self):
        authoring = self.read("skills/slp-lead/references/ENVELOPE-AUTHORING.md")
        lead = self.read("skills/slp-lead/SKILL.md")
        for doc in (authoring, lead):
            self.assertIn("shasum -a 256", doc)
        self.assertIn("Pin:", authoring)

    def test_no_write_lease_excepts_peer_state(self):
        authoring = self.read("skills/slp-lead/references/ENVELOPE-AUTHORING.md")
        self.assertIn("except the peer's OWN `_state/`", authoring)

    def test_verdict_set_is_unified_across_the_layers(self):
        five = ["CONFIRM", "CONFIRM_WITH_FIXES", "PARTIAL", "CHALLENGE", "REJECT"]
        reviewer = self.read("skills/slp-peer-knowledge/references/REVIEWER-BASELINE.md")
        examples = self.read("skills/slp-peer/references/HANDBACK_EXAMPLES.md")
        peer = self.read("skills/slp-peer/SKILL.md")
        for doc in (reviewer, examples, peer):
            for verdict in five:
                self.assertIn(verdict, doc)
        # BLOCKED is a task outcome, not a completion verdict.
        self.assertIn("`BLOCKED` is **not** a verdict", reviewer)
        self.assertIn("`BLOCKED` is not among them", examples)

    def test_acceptance_and_reopen_are_documented_as_the_rework_path(self):
        lead = self.read("skills/slp-lead/SKILL.md")
        for doc in (lead, self.read("skills/slp-collab/SKILL.md")):
            self.assertIn("reopen", doc)
        self.assertIn("never overwrites `.verdict`", lead)


if __name__ == "__main__":
    unittest.main()
