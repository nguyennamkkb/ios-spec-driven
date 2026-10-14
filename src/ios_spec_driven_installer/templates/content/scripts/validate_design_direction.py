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

    # --- the gate must have run: its own record is the only proof ------------
    # (Recorded by the orchestrator after a clean run; the script itself never
    # writes state — a gate that marks its own homework is not a gate. A
    # missing state file fails closed: no record, no pass.)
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
        if not any(r.get("stage") == 3
                   and r.get("script") == "validate_design_direction.py"
                   and r.get("result") == "pass" for r in runs):
            fails.append("gate-not-recorded (state.validator_runs has no "
                         "validate_design_direction.py stage-3 pass)")

    return report()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(Path(args[0] if args else ".")))
