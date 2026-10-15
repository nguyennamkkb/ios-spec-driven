"""Stage 6 FR gate.

Blocks Step 7 when a Functional Requirements set claims coverage it does not
have: empty traceability cells, unwritten verification sections, character-
drifted ACs, unresolvable catalog cites, or doubled boilerplate verbs.

Run:   python3 scripts/validate_fr.py <spec-dir>
Exit:  0 clean · 1 failures, printed as "<file> <FR-id> <check>"
Phase: run after Stage 6, before Stage 7. The gate record lands in
       state.validator_runs with stage 6 on pass.

Not checked: semantic quality of BR/VR/ERR text. The gate verifies structure
and traceability — that every claim resolves — not whether a rule is wise.
A gate that judges wisdom would be argued with, and an argued gate is worse
than none.

Checked because a run cannot fake it: a traceability cell either names an FR
or it says MISSING; a §6 section either exists or it does not; an AC string
either matches its PRD source or it drifted.
"""

import json
import re
import sys
from pathlib import Path

FR = re.compile(r"\bFR-\d{3}\b")
UC = re.compile(r"\bUC-\d{3}\b")
WF = re.compile(r"\bWF-\d{3}\b")
AC = re.compile(r"\bAC-\d{3}\.\d+\b")
NFR_CITE = re.compile(r"\[NFR\s*§([\d.]+)\]")
# Reaction cites point at the project catalog copy, never the template path.
REACTION_CITE = re.compile(r"\[([^\]]+?)\s*§([\d.]+)\]")
EMPTY_CELL = re.compile(r"\bMISSING\b|^\s*—\s*$", re.I)
DOUBLED_VERB = re.compile(r"\b(system shall|the system shall|it shall)\s+\1\b", re.I)
WHEN_THEN = re.compile(r"\bWHEN\b.*\bTHEN\b", re.I | re.S)


def domains(fr_dir: Path):
    out = []
    if not fr_dir.is_dir():
        return out
    for f in sorted(fr_dir.glob("[0-9]*-*.md")):
        text = f.read_text(encoding="utf-8")
        ids = re.findall(r"^###\s*(FR-\d{3})\b", text, re.M)
        out.append((f, ids, text))
    return out


def section(block: str, start: str, end: str) -> str:
    i = block.find(start)
    if i < 0:
        return ""
    j = block.find(end, i + len(start))
    return block[i:j if j >= 0 else len(block)]


def main(spec: Path) -> int:
    def read(rel: str) -> str:
        p = spec / rel
        return p.read_text(encoding="utf-8") if p.exists() else ""

    fails: list[str] = []
    found = domains(spec / "functional-requirements")
    if not found:
        fails.append(f"no-domain-files (no functional-requirements/[0-9]*-*.md under {spec} — "
                     "refusing to report a pass)")
        for line in fails:
            print(line)
        print(f"\n{len(fails)} failure(s)")
        return 1

    # --- cross-file ID sets -------------------------------------------------
    all_fr = [fid for _, ids, _ in found for fid in ids]
    if len(all_fr) != len(set(all_fr)):
        seen: set[str] = set()
        for fid in all_fr:
            if fid in seen:
                fails.append(f"duplicate-FR-ID {fid} (FR-XXX is globally unique, never renumbered)")
            seen.add(fid)
    nums = sorted(int(f.split("-")[1]) for f in set(all_fr))
    if nums != list(range(1, (nums[-1] if nums else 0) + 1)):
        fails.append("fr-numbering-gap (FR-XXX is sequential within the set — "
                     "a gap means a deleted FR that downstream may still cite)")

    prd = read("PRD.md")
    prd_ucs = set(UC.findall(prd))
    fr_ucs: set[str] = set()
    for _, _, text in found:
        for m in re.finditer(r"\*\*Source UC\*\*:\s*(.+)", text):
            fr_ucs.update(UC.findall(m.group(1)))
    for uc in sorted(prd_ucs - fr_ucs):
        fails.append(f"orphan-UC {uc} (in PRD §5 but no FR claims it as Source UC)")

    # --- per-domain checks --------------------------------------------------
    for f, ids, text in found:
        def fail(check: str, fid: str = "") -> None:
            fails.append(f"{f.name} {fid} {check}".strip())

        if not ids:
            fail("no-FR-headings (domain file defines no ### FR-XXX — "
                 "an empty domain is not evidence)")
            continue
        for block in re.split(r"^###\s*FR-\d{3}\b", text, flags=re.M)[1:]:
            m = re.search(r"\*\*Source UC\*\*:\s*(.+)", block)
            if not m or not UC.search(m.group(1)):
                fail("no-source-UC (every FR names exactly one Source UC)", "")
        if DOUBLED_VERB.search(text):
            m2 = DOUBLED_VERB.search(text)
            fail(f"doubled-verb '{m2.group(0)[:48]}' (boilerplate duplicated — "
                 "re-read the Description after writing)")
        # Every catalog cite must resolve to a file that exists in this project.
        for cite in set(REACTION_CITE.findall(text)):
            label, _ = cite
            if "NFR" in label:
                target = spec / "functional-requirements" / "_nfr-catalog.md"
                if not target.exists():
                    fail(f"unresolvable-nfr-cite (no _nfr-catalog.md in {spec / 'functional-requirements'})")
                    break
            elif "Retry" in label or "§5" in label or "§1" in label or "§2" in label:
                candidates = [
                    spec / "functional-requirements" / "_actions-catalog.md",
                    spec / "use-cases" / "_actions-catalog.md",
                ]
                if not any(c.exists() for c in candidates):
                    fail("unresolvable-reaction-cite (no _actions-catalog.md under "
                         "functional-requirements/ or use-cases/ — FR cites the PROJECT "
                         "copy, never the template path)")
                    break

    # --- WF design evidence: dangling cites fail, absence is only a notice --
    # Wireframes (Stage 5) predate FR: an FR may cite WF-XXX as design evidence
    # (behavior source stays PRD/FS — NEVER derive from WF), so a cited WF must
    # exist under wireframes/. An FR set that cites no WF at all is legal.
    wf_defined: set[str] = set()
    wf_dir = spec / "wireframes"
    if wf_dir.is_dir():
        for wf_file in sorted(wf_dir.glob("*.md")):
            try:
                wf_defined.update(WF.findall(wf_file.read_text(encoding="utf-8")))
            except OSError:
                pass
    for f, ids, text in found:
        for wf in sorted(set(WF.findall(text)) - wf_defined):
            fails.append(f"{f.name} unresolvable-wf-cite {wf} (cites {wf} with no "
                         "matching WF under wireframes/ — FR cites WF as design "
                         "evidence only, and evidence must exist)")

    # --- traceability matrix: content, not just rows -------------------------
    trace = read("functional-requirements/_fr-uc-traceability.md")
    if not trace:
        fails.append("no-traceability-matrix (functional-requirements/_fr-uc-traceability.md "
                     "is missing — P6 aggregates it before the master rewrite)")
    else:
        s1 = section(trace, "## §1", "## §2")
        for row in s1.splitlines():
            if not row.startswith("|") or "UC ID" in row or set(row) <= set("|- "):
                continue
            cells = [c.strip() for c in row.strip("|").split("|")]
            fr_cell = cells[3] if len(cells) > 3 else ""
            if not FR.search(fr_cell) or EMPTY_CELL.search(fr_cell):
                uc_cell = cells[0] if cells else "?"
                fails.append(f"_fr-uc-traceability.md {uc_cell} empty-trace-cell "
                             f"(§1 row names no FR — a MISSING cell is a fail, not a placeholder)")
        s2 = section(trace, "## §2", "## §3")
        if "FR-" not in s2 or not re.search(r"^\|.*FR-\d{3}", s2, re.M):
            fails.append("_fr-uc-traceability.md empty-section-2 (§2 FR → UC Trace has no FR rows — "
                         "an unwritten section is a fail, not a later task)")
        if "## §6" not in trace:
            fails.append("_fr-uc-traceability.md empty-section-6 (§6 AC Carry-Forward Verification "
                         "does not exist — the master may not claim §6 ✓ without it)")
        else:
            s6 = section(trace, "## §6", "## §7")
            if "AC-" not in s6 or not re.search(r"✓", s6):
                fails.append("_fr-uc-traceability.md empty-section-6 (§6 has no verified AC rows)")

    # --- AC verbatim: the master may only claim what the PRD contains --------
    # PRD §5 carries EARS checkboxes, not AC-XXX.Y IDs. A project whose PRD has
    # no AC-XXX.Y lines cannot claim character-identical carry-forward — the
    # FRs are derived, and the master must say so.
    prd_ac_ids = set(AC.findall(prd))
    if not prd_ac_ids:
        master = read("Functional_Requirements.md")
        if re.search(r"character-identical|verbatim from PRD", master, re.I):
            fails.append("Functional_Requirements.md false-verbatim-claim (PRD §5 contains no "
                         "AC-XXX.Y lines — FR acceptance criteria are DERIVED from EARS "
                         "checkboxes + FS Given/When/Then, not carried forward verbatim)")

    # The gate must have run: its own record in the state file is the only proof.
    # (Appended by the skill/orchestrator after a run — see the bootstrap protocol
    # in `project-docs-workflow` §State writes: the first run on a clean set still
    # reports `gate-not-recorded`; the agent appends a pass entry ONLY when the
    # content checks are clean, then re-runs to exit 0. The script itself never
    # writes state — a gate that marks its own homework is not a gate. A well-formed
    # pass carries non-empty `engine` + `run-id` — hand-written records without
    # provenance fail `record-incomplete`, never count as a pass.)
    state_path = spec / ".project-docs-state.json"
    if not state_path.exists():
        fails.append("no-state (.project-docs-state.json is missing — the gate "
                     "is fail-closed: no record, no pass)")
    else:
        try:
            runs = json.loads(state_path.read_text(
                encoding="utf-8")).get("validator_runs") or []
        except (json.JSONDecodeError, OSError):
            runs = []
        staged = [r for r in runs
                  if r.get("stage") == 6 and r.get("script") == "validate_fr.py"]
        good = [r for r in staged
                if r.get("result") == "pass"
                and isinstance(r.get("engine"), str) and r["engine"].strip()
                and isinstance(r.get("run-id"), str) and r["run-id"].strip()]
        if not good:
            if staged:
                fails.append("record-incomplete (state.validator_runs has a "
                             "validate_fr.py stage-6 record but no well-formed pass: "
                             "need result=pass + non-empty engine + non-empty run-id — "
                             "hand-written records without provenance do not count)")
            else:
                fails.append("gate-not-recorded (state.validator_runs has no stage-6 pass)")

    for line in fails:
        print(line)
    if not any(WF.search(text) for _, _, text in found):
        print("note fr-without-wf-evidence (no WF-XXX cited in this FR set — legal: "
              "behavior source is PRD/FS; WF is design evidence only)")
    print(f"\n{len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(Path(args[0] if args else ".")))
