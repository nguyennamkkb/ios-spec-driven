#!/usr/bin/env python3
"""Stage 3 -> Stage 4 handoff gate.

Blocks Step 5 when a Feature Screen file silently breaks the Stage-3 handoff.
Every check exists because the failure was observed in a real run; three of them
(the token boundary, the two-phase trace, the acceptance bound) already pass on
that run and are here to lock the behaviour in.

Run:   python3 scripts/validate_handoff.py <spec-dir>
Exit:  0 clean · 1 failures, printed as "<file> <FS-id> <check>"
       A spec whose feature-screens/ yields no screen heading is a failure, never
       a pass — an empty set is not evidence.
Phase: run after Stage 4, before Stage 5. Once Stage 6 back-fills `WF-XXX` into
       FS §1 the forward-read check no longer applies — pass --allow-backfill.

Deliberately NOT checked: geometric constants. The baseline ergonomics numbers
belong to the command skill's QC checklist, and 350pt on a 390pt device with
20pt margins is a legitimate derivation — a gate that fires on those would be
ignored, and an ignored gate is worse than none.
"""

import re
import sys
from pathlib import Path

HEX = re.compile(r"#[0-9A-Fa-f]{6}")
MOTION = re.compile(r"stiffness|damping|\b\d{2,3}ms\b")
EI = re.compile(r"\bEI-\d{3}\b")
FORWARD = re.compile(r"\bWF-\d{3}\b|\bFR-\d{3}\b|wireframes/")
ACCEPT = re.compile(r"^\s*\d+\.\s+Given\b", re.M)
NO_TABBAR = re.compile(r"không tab bar|no tab bar|không có tab bar", re.I)
IMMEDIATE = re.compile(r"\|\s*`?IMMEDIATE`?\s*\|")
# The template writes `# Feature Screen — `FS-XXX` [Name]`; runs also emit the
# bare `# FS-001`. Accept both, or the gate silently inspects nothing.
HEAD = re.compile(r"^#{1,2}\s*(?:Feature Screen\s*[—–-]\s*)?`?(FS-\d{3})`?", re.M)


def screens(fs_dir: Path):
    """Yield (file, FS-id, block) for every screen heading in the group files."""
    if not fs_dir.is_dir():
        return
    for f in sorted(fs_dir.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        marks = list(HEAD.finditer(text))
        for i, m in enumerate(marks):
            end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
            yield f, m.group(1), text[m.start():end]


def section(block: str, start: str, end: str) -> str:
    """Slice between two headings. The `§` is optional in practice — the template
    writes `## §8.`, runs write `## 8.`, so compare with it stripped."""
    b, s, e = (x.replace("§", "") for x in (block, start, end))
    i, j = b.find(s), b.find(e)
    return b[i:j] if i >= 0 and j > i else ""


def main(spec: Path, allow_backfill: bool) -> int:
    def read(rel: str) -> str:
        p = spec / rel
        return p.read_text(encoding="utf-8") if p.exists() else ""

    dd = read("Design_Direction.md")

    # EI rows in the §2 EI Annex: an EI must resolve to a VD.
    ei_rows = {
        m.group(1): row
        for row in dd.splitlines()
        for m in [re.search(r"`(EI-\d{3})`", row)]
        if m
    }
    ei_with_vd = {k for k, row in ei_rows.items() if re.search(r"VD-\d{3}", row)}
    stage3_bans_tabbar = bool(NO_TABBAR.search(dd))

    fails = []
    found = list(screens(spec / "feature-screens"))
    if not found:
        print(f"no screens found under {spec / 'feature-screens'} — refusing to report a pass")
        return 1

    for f, sid, body in found:
        def fail(check: str) -> None:
            fails.append(f"{f.name} {sid} {check}")

        if not EI.search(body):
            fail("no-EI-trace (Stage 4 must cite >=1 EI-XXX from Design_Direction §2)")
        for ei in sorted(set(EI.findall(body))):
            if ei not in ei_rows:
                fail(f"EI-undefined {ei} (not in Design_Direction §2 EI Annex)")
            elif ei not in ei_with_vd:
                fail(f"EI-without-VD {ei} (annex row names no VD)")

        for pat, name in ((HEX, "hex-colour"), (MOTION, "motion-param")):
            hit = pat.search(body)
            if hit:
                fail(f"token-leak {name} ({hit.group(0)})")

        imm = len(IMMEDIATE.findall(section(body, "## §8", "## §9")))
        if imm > 1:
            fail(f"immediate-x{imm} (at most one IMMEDIATE per screen)")

        if not allow_backfill:
            forward = FORWARD.search(body)
            if forward:
                fail(f"forward-read {forward.group(0)} (two-phase trace forbids it)")

        if stage3_bans_tabbar and re.search(r"tab bar", body, re.I) and "PDR-" not in body:
            fail("nav-override-without-PDR (Stage 3 bans tab bar; PRD §7.2 wins until a PDR- lands)")

        n = len(ACCEPT.findall(section(body, "## §9", "## §10")))
        if not 3 <= n <= 6:
            fail(f"acceptance-x{n} (bound 3-6)")

    for line in fails:
        print(line)
    print(f"\n{len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(Path(args[0] if args else "."), "--allow-backfill" in sys.argv))
