#!/usr/bin/env python3
"""Stage 3 design-direction gate.

Blocks Step 4 when a Design Direction set claims completeness it does not
have: a missing concept archive, fewer than three concept directions, a
missing Identity Statement, EI cites in §5 that resolve to no EI Annex
row, or an EI thesis that names a concrete screen.

Run:   python3 scripts/validate_design_direction.py <spec-dir>
Exit:  0 clean · 1 failures, printed as "<file> <check>"
Phase: run after Stage 3, before Stage 4. The gate record lands in
       state.validator_runs with stage 3 on pass.

Not checked: semantic quality of concept prose, Identity character, or
VD token values. The gate verifies structure and traceability — that the
required sections exist, the direction count holds, and every EI cite
resolves — not whether a direction is good. A gate that judges taste
would be argued with, and an argued gate is worse than none.

Checked because a run cannot fake it: a concept heading either exists or
it does not; an EI cite either resolves to the annex or it dangles; a
screen name either appears in a thesis that must stay screen-agnostic or
it does not.
"""

import json
import re
import sys
from pathlib import Path

EI = re.compile(r"\bEI-\d{3}\b")
UC = re.compile(r"\bUC-\d{3}\b")
VISREF = re.compile(r"visual-research/[A-Za-z0-9_.\-/]+")
CONCEPT = re.compile(r"^###\s*Concept-([A-Z])", re.M)
H2 = re.compile(r"^##(?!#)")
H3 = re.compile(r"^#{1,4}\s")


def section(lines: list, num: int) -> list:
    """Body lines under the `## §<num>` heading, up to the next `## ` head.

    `## §2A` / `## §2B` never match `num=2`: the character after the digit
    must be a space, dot, or colon — never a letter.
    """
    head = re.compile(rf"^##\s*§?\s*{num}[\s.:]")
    start = next(
        (i for i, line in enumerate(lines) if head.search(line.strip())), -1
    )
    if start < 0:
        return []
    end = next(
        (i for i, line in enumerate(lines[start + 1 :], start + 1)
         if H2.search(line.strip())),
        len(lines),
    )
    return lines[start + 1 : end]


def annex_lines(lines: list) -> list:
    """Body lines under the `EI Annex` heading, up to the next heading."""
    start = next(
        (i for i, line in enumerate(lines)
         if re.search(r"^#{1,4}\s*EI Annex\b", line.strip())),
        -1,
    )
    if start < 0:
        return []
    end = next(
        (i for i, line in enumerate(lines[start + 1 :], start + 1)
         if H3.search(line.strip())),
        len(lines),
    )
    return lines[start + 1 : end]


_VR_KEEP_CARD = re.compile(r"^#{1,4}\s*KEEP\s+\d+\s*[-—–:|]\s*(\S+)", re.M)
_VR_GROUPING = re.compile(r"^#{1,4}\s*GROUPING\b", re.M | re.I)
_VR_GROUP_LINE = re.compile(r"^\s*(?:[-*]|\d+\.)\s*Group\s+([A-Za-z0-9]+)\b", re.M | re.I)
_VR_VERDICT = re.compile(r"^[>\s\-*]*Verdict\*?\*?\s*:(.*)$", re.M | re.I)
_VR_INFORMS = re.compile(r"informs\s*:(.*)", re.I)
_VR_SEP = re.compile(r"^:?-+:?$")
_VR_IMG_SUFFIXES = (".jpg", ".jpeg", ".png", ".webp")
_VR_PLACEHOLDER = frozenset({"", "...", "…", "..", "XXX", "[..]", "[...]", "—", "-", "–", "TBD", "TODO", "n/a"})


def check_visual_style_cards(batch_dir: Path, keeps: list[str]) -> list[str]:
    """One STYLE-CARD per keep (blueprint §3.3)."""
    label = batch_dir.name
    analysis = batch_dir / "ANALYSIS.md"
    if not analysis.is_file():
        return [f"visual-analysis-missing ({label}/ANALYSIS.md is missing — "
                "every keep needs exactly one STYLE-CARD, see "
                "references/_visual-research.md §4)"]
    try:
        text = analysis.read_text(encoding="utf-8")
    except OSError:
        return [f"visual-analysis-missing ({label}/ANALYSIS.md is unreadable — "
                "every keep needs exactly one STYLE-CARD)"]
    counts: dict[str, int] = {}
    for m in _VR_KEEP_CARD.finditer(text):
        stem = Path(m.group(1).strip("`'\"").rstrip(",;)")).stem.lower()
        counts[stem] = counts.get(stem, 0) + 1
    for keep in sorted({Path(k).stem.lower() for k in keeps}):
        if counts.get(keep, 0) != 1:
            return [f"visual-analysis-missing ({label}: keep '{keep}' has "
                    f"{counts.get(keep, 0)} STYLE-CARD(s) in ANALYSIS.md — "
                    "exactly one card per keep, see "
                    "references/_visual-research.md §4)"]
    return []


def check_visual_grouping(batch_dir: Path) -> list[str]:
    """GROUPING block with 2-4 groups + Verdict (blueprint §3.3)."""
    label = batch_dir.name
    analysis = batch_dir / "ANALYSIS.md"
    if not analysis.is_file():
        return [f"visual-grouping-missing ({label}/ANALYSIS.md is missing — "
                "the closing GROUPING block with 2-4 groups + Verdict is "
                "required, see references/_visual-research.md §4)"]
    try:
        text = analysis.read_text(encoding="utf-8")
    except OSError:
        return [f"visual-grouping-missing ({label}/ANALYSIS.md is unreadable — "
                "the GROUPING block + Verdict is required)"]
    g = _VR_GROUPING.search(text)
    if not g:
        return [f"visual-grouping-missing ({label}/ANALYSIS.md has no GROUPING "
                "heading — close ANALYSIS.md with 2-4 groups + Verdict, see "
                "references/_visual-research.md §4)"]
    tail = text[g.start():]
    labels = {m.group(1).lower() for m in _VR_GROUP_LINE.finditer(tail)}
    if not 2 <= len(labels) <= 4:
        return [f"visual-grouping-missing ({label}: GROUPING names "
                f"{len(labels)} group(s) — 2-4 groups by thesis, see "
                "references/_visual-research.md §4)"]
    v = _VR_VERDICT.search(tail)
    verdict = v.group(1).strip() if v else ""
    if verdict.strip("`'\" -—–:|").lower() in _VR_PLACEHOLDER:
        return [f"visual-grouping-missing ({label}: GROUPING has no Verdict "
                "line — a verdict naming the chosen group is mandatory, see "
                "references/_visual-research.md §4)"]
    low = verdict.lower()
    if "group" not in low and not any(lab in low for lab in labels):
        return [f"visual-grouping-missing ({label}: Verdict names no group — "
                "state the chosen group and what is taken, see "
                "references/_visual-research.md §4)"]
    return []


def check_visual_informs(selection_path: Path) -> list[str]:
    """Every KEEP/MAYBE row carries a non-empty informs cell (blueprint §3.3).

    Columns are matched by header NAME (file/pin_url/collected/informs/verdict),
    never by position. Header-less fixtures (trigger only, no table) hold zero
    KEEP rows and pass vacuously. Legacy tables without an informs column fall
    back to an inline `informs:` cell scan.
    """
    try:
        text = selection_path.read_text(encoding="utf-8")
    except OSError:
        return [f"visual-informs-missing ({selection_path.parent.name}/"
                "SELECTION.md is unreadable — every KEEP/MAYBE row needs "
                "a non-empty `informs` cell)"]
    rows: list[list[str]] = []
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if not cells or all(
                _VR_SEP.fullmatch(c.strip("` ")) or not c for c in cells):
            continue
        rows.append(cells)
    if not rows:
        return []

    def _head(c: str) -> str:
        return c.strip("` *_").lower().rstrip(":")

    header_idx = next((i for i, r in enumerate(rows)
                       if "verdict" in [_head(c) for c in r]), -1)
    if header_idx < 0:
        return []
    heads = [_head(c) for c in rows[header_idx]]
    v_idx = heads.index("verdict")
    i_idx = heads.index("informs") if "informs" in heads else -1
    bad: list[str] = []
    for cells in rows[header_idx + 1:]:
        if v_idx >= len(cells):
            continue
        verdict = cells[v_idx].strip("` *").upper()
        if verdict not in ("KEEP", "MAYBE"):
            continue
        val = ""
        if 0 <= i_idx < len(cells):
            val = cells[i_idx].strip().strip("`\"' -—–:|").strip()
        if not val or val.lower() in _VR_PLACEHOLDER:
            hit = next((c for c in cells if _VR_INFORMS.search(c)), "")
            m = _VR_INFORMS.search(hit)
            val2 = (m.group(1) if m else "").strip().strip("`\"' -—–:|").strip()
            if not val2 or val2.lower() in _VR_PLACEHOLDER:
                bad.append(cells[0].strip("` *") or "?")
    if bad:
        return [f"visual-informs-missing ({selection_path.parent.name}/"
                f"SELECTION.md: KEEP/MAYBE row(s) "
                f"{', '.join(sorted(set(bad))[:3])} carry no `informs` value "
                "— every KEEP/MAYBE row states what it informs, see "
                "references/_visual-research.md §4)"]
    return []


def run_visual_structure_checks(spec_dir: Path) -> list[str]:
    """Per-batch structural gates: cards + grouping + informs (blueprint §3.3)."""
    vr_dir = spec_dir / "references" / "visual-research"
    batches = sorted(p.parent for p in vr_dir.glob("*/SELECTION.md")) \
        if vr_dir.is_dir() else []
    if not batches:
        return ["visual-research-missing (no references/visual-research batch "
                "— the Stage-3 visual hook always runs, see "
                "references/_visual-research.md fence 6)"]
    out: list[str] = []
    for batch in batches:
        keeps: list[str] = []
        for pat in ("*_keep.*", "*_maybe.*"):
            keeps.extend(p.name for p in batch.rglob(pat)
                         if p.is_file() and p.suffix.lower() in _VR_IMG_SUFFIXES)
        out.extend(check_visual_style_cards(batch, keeps))
        out.extend(check_visual_grouping(batch))
        out.extend(check_visual_informs(batch / "SELECTION.md"))
    return list(dict.fromkeys(out))

def main(spec: Path) -> int:
    fails: list[str] = []

    def report() -> int:
        for line in fails:
            print(line)
        print(f"\n{len(fails)} failure(s)")
        return 1 if fails else 0

    dd_path = spec / "Design_Direction.md"
    if not dd_path.exists():
        fails.append("no-design-direction (Design_Direction.md is missing — "
                     "refusing to report a pass)")
        return report()
    try:
        text = dd_path.read_text(encoding="utf-8")
    except OSError:
        fails.append("no-design-direction (Design_Direction.md is unreadable — "
                     "refusing to report a pass)")
        return report()
    lines = text.splitlines()

    # --- the archive must exist: §1 directions + §3 rejections ---------------
    s1 = section(lines, 1)
    s3 = section(lines, 3)
    if not s1 or not s3:
        missing = " and ".join(
            n for n, body in (("§1 Concept Directions", s1),
                              ("§3 Rejected-Directions Archive", s3))
            if not body
        )
        fails.append(f"no-concept-archive ({missing} missing — "
                     "refusing to report a pass)")
        return report()

    # --- at least three directions, pre- or post-prune --------------------------
    # Post-selection pruning keeps only the winner's full body in §1 and moves
    # losers to one-line §3 rows — so directions are counted across both.
    concepts = set(CONCEPT.findall("\n".join(s1)))
    concepts.update(
        m for line in s3 for m in re.findall(r"Concept-([A-Z])", line)
    )
    if len(concepts) < 3:
        fails.append(f"concept-count (only {len(concepts)} direction(s) "
                     "evidenced — at least 3 structurally distinct directions, "
                     "in §1 bodies or §3 archive rows)")

    # --- Identity Statement must exist and say something -------------------------
    s2 = section(lines, 2)
    if not s2 or not any(line.strip().strip("># ") for line in s2):
        fails.append("no-identity (§2 Identity Statement is missing or empty — "
                     "every direction needs its recorded character)")

    # --- §5 EI cites must resolve to the §2 EI Annex ----------------------------
    annex = annex_lines(lines)
    annex_eis = set()
    thesis_rows: list = []
    for line in annex:
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or all(
                re.fullmatch(r":?-+:?", c.strip("` ")) or not c for c in cells):
            continue
        ids = EI.findall(cells[0] if cells else "")
        if not ids or "XXX" in cells[0]:
            continue
        annex_eis.update(ids)
        thesis_rows.append((ids[0], cells[1] if len(cells) > 1 else ""))
    s5 = section(lines, 5)
    for eid in sorted(set(EI.findall("\n".join(s5))) - annex_eis):
        fails.append(f"Design_Direction.md ei-unresolved {eid} (§5 cites an EI "
                     "with no row in the §2 EI Annex — every cited EI must "
                     "be allocated there)")

    # --- EI theses stay screen-agnostic -------------------------------------------
    # Screen names come from the PRD §8 inventory (the only screen list the
    # chain agrees on). A thesis naming one is that screen's description,
    # not a perceptual rule.
    screens: set[str] = set()
    prd = spec / "PRD.md"
    if prd.exists():
        try:
            in8 = section(prd.read_text(encoding="utf-8").splitlines(), 8)
        except OSError:
            in8 = []
        for line in in8:
            if not line.strip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 2:
                continue
            name = cells[1].strip("` ")
            if name and not re.fullmatch(r"\[.*\]|\.\.\.|…|XXX", name) \
                    and len(name) >= 3:
                screens.add(name)
    for eid, thesis in thesis_rows:
        hit = next((s for s in screens
                    if re.search(rf"\b{re.escape(s)}\b", thesis, re.I)), None)
        if hit:
            fails.append(f"Design_Direction.md {eid} ei-names-screen (thesis "
                         f"names '{hit}' — an EI is a perceptual rule, not a "
                         "screen description)")
    # --- visual-research cites resolve to manifest keeps ----------------------
    # Presence-conditional: a direction record without cites skips both checks.
    for cite in sorted(set(VISREF.findall("\n".join(s1 + s3)))):
        clean = cite.rstrip("`.,;)\"'")
        batch = clean.split("visual-research/", 1)[1].split("/")[0]
        if not (spec / "references" / "visual-research" / batch / "SELECTION.md").exists():
            fails.append(f"Design_Direction.md visual-ref-no-manifest ({clean} cited but references/visual-research/{batch}/SELECTION.md is missing — see references/_visual-research.md §3)")
        elif not (spec / "references" / clean).exists():
            fails.append(f"Design_Direction.md visual-ref-dangling ({clean} cited but absent under references/ — every visual cite resolves or it is invention)")
    # --- visual research is required: ≥1 batch with SELECTION + ≥1 keep -----
    vr_dir = spec / "references" / "visual-research"
    vr_ok = False
    if vr_dir.is_dir():
        for sel in sorted(vr_dir.glob("*/SELECTION.md")):
            keeps = [p for p in sel.parent.rglob("*_keep.*")
                     if p.is_file() and p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")]
            if keeps:
                vr_ok = True
                break
    if not vr_ok:
        fails.append("Design_Direction.md visual-research-missing (no references/visual-research batch with SELECTION.md + ≥1 keep image — the Stage-3 visual hook always runs, see references/_visual-research.md fence 6)")

    # --- visual structure: cards + grouping + informs (3-batch upgrade) ----
    # Append-only: the presence check above is untouched. Guarded by vr_ok so
    # the zero-batch case keeps its single existing failure line (blueprint
    # §3.3 run_visual_structure_checks step 2 still covers direct calls).
    if vr_ok:
        fails.extend(run_visual_structure_checks(spec))

    # --- the gate must have run: its own record is the only proof ------------
    # (Appended by the skill/orchestrator after a run — see the bootstrap protocol
    # in `project-docs-workflow` §State writes: the first run on a clean set still
    # reports `gate-not-recorded`; the agent appends a pass entry ONLY when the
    # content checks are clean, then re-runs to exit 0. The script itself never
    # writes state — a gate that marks its own homework is not a gate. A
    # missing state file fails closed: no record, no pass. A well-formed pass
    # carries non-empty `engine` + `run-id` — hand-written records without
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
                  if r.get("stage") == 3
                  and r.get("script") == "validate_design_direction.py"]
        good = [r for r in staged
                if r.get("result") == "pass"
                and isinstance(r.get("engine"), str) and r["engine"].strip()
                and isinstance(r.get("run-id"), str) and r["run-id"].strip()]
        if not good:
            if staged:
                fails.append("record-incomplete (state.validator_runs has a "
                             "validate_design_direction.py stage-3 record but no well-formed pass: "
                             "need result=pass + non-empty engine + non-empty run-id — "
                             "hand-written records without provenance do not count)")
            else:
                fails.append("gate-not-recorded (state.validator_runs has no "
                             "validate_design_direction.py stage-3 pass)")

    return report()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(Path(args[0] if args else ".")))
