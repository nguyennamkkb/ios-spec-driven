"""State contract shared by the five machine gates (`project-docs-workflow` §State writes).

One home for three things:

* **State shape — `no-state` / `state-schema-unknown`.** Missing file fails
  closed. A file that is not a JSON object, or that carries a
  `$schema_version` other than the current one, fails closed with a clear
  code. A file *without* `$schema_version` is a pre-v5 spec and stays valid:
  migrating it means adding `"$schema_version": "project-docs-state-v5"`
  (no key renames — see CHANGELOG).
* **The record hinge.** A pass counts only when it names this gate
  (`stage` + `script`, `result: pass`, non-empty `engine` + `run-id`).
* **The issued run-id.** On a content-clean run the gate prints the run-id
  and `at` it computed (hash of content + timestamp), so the runner records
  what the gate produced instead of inventing one. When a record carries
  `at`, its `run-id` must equal `sha256(script + at + content)[:12]`;
  a record with no `at` is pre-run-id (`<script>-t1`) and is accepted as
  legacy, so old specs keep gating.

The gate never writes state: a gate that marks its own homework is not a gate.
"""

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

STATE_FILE = ".project-docs-state.json"
SCHEMA_VERSION = "project-docs-state-v5"

# A run-id in the form this module issues: "<script>-<12 hex>".
ISSUED_ID = re.compile(r"^validate_[a-z_]+\.py-[0-9a-f]{12}$")

_NOT_JSON = ("state-schema-unknown (.project-docs-state.json is not valid JSON — "
             "expected an object with \"$schema_version\": \"{version}\")")
_NOT_OBJECT = ("state-schema-unknown (.project-docs-state.json is a {kind}, not "
               "an object — expected an object with \"$schema_version\": "
               "\"{version}\")")
_WRONG_VERSION = ("state-schema-unknown (.project-docs-state.json declares "
                  "\"$schema_version\": {found!r}, expected {version!r} — "
                  "migrate the file by setting the field to {version!r}; "
                  "pre-v5 specs without the field are accepted as-is)")
_BAD_RUNS = ("state-schema-unknown (.project-docs-state.json has "
             "\"validator_runs\": {kind} — expected a list of run records)")
_NO_STATE = ("no-state (.project-docs-state.json is missing — the gate "
             "is fail-closed: no record, no pass)")
_RECORD_INCOMPLETE = ("record-incomplete (state.validator_runs has a {script} "
                      "stage-{stage} record but no well-formed pass: need "
                      "result=pass + non-empty engine + the run-id this gate "
                      "issued (printed as `run-id:` with its `at` on a clean "
                      "run) — hand-written or stale records do not count)")
_NOT_RECORDED = ("gate-not-recorded (state.validator_runs has no {script} "
                 "stage-{stage} pass)")


def _shape_failures(spec: Path):
    """[] when the state file exists and is a recognised shape."""
    state_path = spec / STATE_FILE
    if not state_path.exists():
        return [_NO_STATE]
    try:
        payload = json.loads(state_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return [_NOT_JSON.format(version=SCHEMA_VERSION)]
    if not isinstance(payload, dict):
        return [_NOT_OBJECT.format(kind=type(payload).__name__,
                                   version=SCHEMA_VERSION)]
    version = payload.get("$schema_version")
    if version is not None and version != SCHEMA_VERSION:
        return [_WRONG_VERSION.format(found=version, version=SCHEMA_VERSION)]
    runs = payload.get("validator_runs")
    if runs is not None and not isinstance(runs, list):
        return [_BAD_RUNS.format(kind=type(runs).__name__)]
    if runs and any(not isinstance(r, dict) for r in runs):
        return [_BAD_RUNS.format(kind="a list with non-object entries")]
    return []


def content_fingerprint(spec: Path) -> str:
    """sha256 over the gated content, excluding the state file itself."""
    digest = hashlib.sha256()
    for path in sorted(p for p in spec.rglob("*") if p.is_file()):
        if path.name == STATE_FILE:
            continue
        digest.update(str(path.relative_to(spec)).encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def issued_run_id(script: str, spec: Path, at: str) -> str:
    """The run-id this gate issues for `script` at `at` over `spec`'s content."""
    seed = f"{script}\n{at}\n{content_fingerprint(spec)}"
    return f"{script}-{hashlib.sha256(seed.encode('utf-8')).hexdigest()[:12]}"


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _well_formed(record, script: str, spec: Path) -> bool:
    if record.get("result") != "pass":
        return False
    engine = record.get("engine")
    if not (isinstance(engine, str) and engine.strip()):
        return False
    run_id = record.get("run-id")
    if not (isinstance(run_id, str) and run_id.strip()):
        return False
    run_id = run_id.strip()
    at = record.get("at")
    if isinstance(at, str) and at.strip():
        return run_id == issued_run_id(script, spec, at.strip())
    # No `at`: a pre-run-id record. Free-form ids are accepted (legacy specs
    # keep gating); a hash-shaped id without the `at` it was issued for is not.
    return not ISSUED_ID.match(run_id)


def record_failures(spec: Path, stage: int, script: str, content_clean: bool):
    """The record hinge, plus the issued run-id printout on a clean content run.

    `content_clean` is whether the gate found no content failure: only then
    does it issue a run-id, so the id can never be obtained for a dirty set.
    """
    fails = _shape_failures(spec)
    if fails:
        return fails

    runs = json.loads((spec / STATE_FILE).read_text(
        encoding="utf-8")).get("validator_runs") or []
    staged = [r for r in runs
              if r.get("stage") == stage and r.get("script") == script]
    good = [r for r in staged if _well_formed(r, script, spec)]

    if content_clean:
        at = now_iso()
        print(f"run-id: {issued_run_id(script, spec, at)}")
        print(f"at: {at}")

    if good:
        return []
    if staged:
        return [_RECORD_INCOMPLETE.format(script=script, stage=stage)]
    return [_NOT_RECORDED.format(script=script, stage=stage)]
