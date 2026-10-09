#!/usr/bin/env python3
"""Stage 5 wireframe gate.

Blocks Step 6 when a Wireframes set claims an alignment it does not have:
a Feature Screen with no WF coverage, a WF pointing at no FS screen,
duplicated or gapped WF numbering, missing or dangling Source UC / Source
EI / Owner F-XXX cites, or a premature FR cite in the back-fill column.

Run:   python3 scripts/validate_wireframe.py <spec-dir> [--allow-backfill]
Exit:  0 clean · 1 failures, printed as "<file> <WF-id> <check>"
Phase: run after Stage 5, before Stage 6. The gate record lands in
       state.validator_runs with stage 5 on pass. Non-zero blocks Stage 6.
       Bare = pre-backfill: any FR-XXX in the `FR (back-fill)` column fails.
       After Stage 6 back-fills FR cites into that column, re-run with
       --allow-backfill.

Not checked: whether Design_Direction §§4–5 / VD tokens were read (not
machine-observable), and the quality of archetype/density judgment. The
gate verifies structure and traceability — that every WF ↔ FS link
resolves — not whether a composition is good. A gate that judges taste
would be argued with, and an argued gate is worse than none.

Checked because a run cannot fake it: an FS screen either has a WF row
with its slug or it does not; a cite either resolves to its source file
or it dangles.
"""

import json
import re
import sys
from pathlib import Path

WF = re.compile(r"\bWF-\d{3}\b")
UC = re.compile(r"\bUC-\d{3}\b")
EI = re.compile(r"\bEI-\d{3}\b")
F = re.compile(r"\bF-\d{3}\b")
FR = re.compile(r"\bFR-\d{3}\b")
EMPTY_CELL = re.compile(r"\bMISSING\b|^\s*—\s*$", re.I)
FS_FILE = re.compile(r"^FS-(\d{3})-(.+)\.md$")
SECTION3 = re.compile(r"^#{1,4}\s*(?:§\s*)?3[\s.:]")
HEADING = re.compile(r"^#{1,4}\s")


def slugify(name: str) -> str:
    """Screen Name → filename slug, mirroring the FS slug rule
    (lowercase, `&`/runs of non-alphanumerics become one `-`)."""
    slug = name.strip().lower().replace("&", "-")
    slug = re.sub(r"[^a-z0-9]+", "-", slug).strip("-")
    return slug


def section3_lines(lines: list) -> list:
    """Body lines under the `§3` heading, up to the next heading."""
    start = next(
        (i for i, line in enumerate(lines) if SECTION3.search(line.strip())),
        -1,
    )
    if start < 0:
        return []
    end = next(
        (i for i, line in enumerate(lines[start + 1 :], start + 1)
         if HEADING.search(line.strip())),
        len(lines),
    )
    return lines[start + 1 : end]


def norm(header: str) -> str:
    return header.strip().strip("`").lower()


def main(spec: Path, allow_backfill: bool) -> int:
    def read(rel: str) -> str:
        p = spec / rel
        return p.read_text(encoding="utf-8") if p.exists() else ""

    fails: list[str] = []

    # --- WF inventory: §3 Screen Inventory Summary ---------------------------
    master = read("Wireframes.md")
    rows: list[dict] = []
    if master:
        body = section3_lines(master.splitlines())
        tables = [ln for ln in body if ln.strip().startswith("|")]
        header_at = next(
            (i for i, ln in enumerate(tables) if "WF-XXX" in ln), -1
        )
        if header_at >= 0:
            heads = [norm(c) for c in tables[header_at].strip("|").split("|")]

            def col(*names: str) -> int:
                for i, head in enumerate(heads):
                    if any(n in head for n in names):
                        return i
                return -1

            i_wf = col("wf")
            i_name = col("screen name")
            i_domain = col("domain")
            i_uc = col("owner uc")
            i_ei = col("owner ei")
            i_f = col("owner f")
            i_fr = col("fr")
            if min(i_wf, i_name, i_domain, i_uc, i_ei, i_f, i_fr) >= 0:
                for ln in tables[header_at + 1 :]:
                    cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                    if not cells or all(
                        re.fullmatch(r":?-+:?", c.strip("` ")) or not c
                        for c in cells
                    ):
                        continue
                    ids = WF.findall(cells[i_wf] if i_wf < len(cells) else "")
                    if not ids or "XXX" in cells[i_wf]:
                        continue

                    def cell(i: int) -> str:
                        return cells[i] if 0 <= i < len(cells) else ""

                    rows.append({
                        "id": ids[0],
                        "name": cell(i_name),
                        "domain": cell(i_domain).strip("` "),
                        "uc": cell(i_uc),
                        "ei": cell(i_ei),
                        "f": cell(i_f),
                        "fr": cell(i_fr),
                    })
    if not rows:
        fails.append("no-inventory (Wireframes.md §3 Screen Inventory Summary "
                     "is missing or names no WF-XXX — refusing to report a pass)")
        for line in fails:
            print(line)
        print(f"\n{len(fails)} failure(s)")
        return 1

    # --- refuse-to-pass: no per-domain wireframe files -----------------------
    domains = sorted((spec / "wireframes").glob("[0-9]*-*.md")) \
        if (spec / "wireframes").is_dir() else []
    if not domains:
        fails.append(f"no-domain-files (no wireframes/[0-9]*-*.md under {spec} — "
                     "refusing to report a pass)")
        for line in fails:
            print(line)
        print(f"\n{len(fails)} failure(s)")
        return 1

    # --- source sets ----------------------------------------------------------
    prd_ucs = set(UC.findall(read("PRD.md")))
    ei_defined = set(
        re.findall(r"`(EI-\d{3})`", read("Design_Direction.md"))
    )
    f_defined: set[str] = set()
    fmap = spec / "feature-screens" / "_function-map.md"
    if fmap.exists():
        for line in fmap.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|") or "example" in line.lower():
                continue
            f_defined.update(F.findall(line))

    # --- WF-XXX uniqueness + numbering ----------------------------------------
    all_wf = [r["id"] for r in rows]
    if len(all_wf) != len(set(all_wf)):
        seen: set[str] = set()
        for wid in all_wf:
            if wid in seen:
                fails.append(f"Wireframes.md {wid} wf-duplicate ({wid} is "
                             "allocated twice — WF-XXX is globally unique, "
                             "never renumbered)")
            seen.add(wid)
    nums = sorted(int(w.split("-")[1]) for w in set(all_wf))
    if nums != list(range(1, (nums[-1] if nums else 0) + 1)):
        fails.append("Wireframes.md wf-numbering-gap (WF-XXX is sequential "
                     "within the set — a gap means a deleted WF that "
                     "downstream may still cite)")

    # --- per-row cites ---------------------------------------------------------
    for r in rows:
        def fail(check: str) -> None:
            fails.append(f"Wireframes.md {r['id']} {check}")

        system = r["domain"].strip().lower() == "(system)"
        ucs = UC.findall(r["uc"])
        eis = EI.findall(r["ei"])
        fs = F.findall(r["f"])
        if not ucs and not system:
            fail("no-source-uc (row names no UC-XXX — every non-system "
                 "screen traces one Source UC)")
        if not eis and not system:
            fail("no-source-ei (row names no EI-XXX — every non-system "
                 "screen realizes one Source EI)")
        if not fs and not system:
            fail("no-owner-f (row names no F-XXX — every non-system screen "
                 "is owned by a frozen function-map entry)")
        for uc in sorted(set(ucs) - prd_ucs):
            fail(f"unresolvable-uc-cite {uc} (not in PRD §5 — "
                 "a Source UC must exist)")
        for ei in sorted(set(eis) - ei_defined):
            fail(f"unresolvable-ei-cite {ei} (not in Design_Direction §2 EI "
                 "Annex — a Source EI must exist)")
        for f in sorted(set(fs) - f_defined):
            fail(f"unresolvable-f-cite {f} (not in "
                 "feature-screens/_function-map.md — an Owner F-XXX must exist)")
        if not allow_backfill:
            frs = FR.findall(r["fr"])
            if frs:
                fail(f"forward-read {frs[0]} (two-phase trace forbids it — "
                     "if Stage 6 back-filled this into the FR column, re-run "
                     "with --allow-backfill)")

    # --- two-way WF ↔ FS alignment ----------------------------------------------
    # FS side: per-screen files (the frozen Step-4 output). WF side: §3 rows
    # joined by screen slug (Screen Name normalized the way FS filenames are
    # built). The `_function-map.md` seed in the same directory is not a screen.
    fs_slugs: dict[str, str] = {}
    fs_dir = spec / "feature-screens"
    if fs_dir.is_dir():
        for f in sorted(fs_dir.glob("FS-*.md")):
            m = FS_FILE.match(f.name)
            if m:
                fs_slugs.setdefault(slugify(m.group(2)), f"FS-{m.group(1)}")
    wf_slugs: dict[str, str] = {}
    for r in rows:
        wf_slugs.setdefault(slugify(r["name"]), r["id"])
    for slug, fsid in sorted(fs_slugs.items()):
        if slug not in wf_slugs:
            fs_file = next(
                (f.name for f in sorted(fs_dir.glob("FS-*.md"))
                 if slugify(FS_FILE.match(f.name).group(2)) == slug),
                f"{fsid}.md",
            ) if fs_dir.is_dir() else f"{fsid}.md"
            fails.append(f"{fs_file} {fsid} fs-screen-uncovered (no WF row "
                         "covers this FS screen — every FS index screen "
                         "needs WF coverage)")
    for slug, wid in sorted(wf_slugs.items()):
        if slug not in fs_slugs:
            fails.append(f"Wireframes.md {wid} wf-not-in-feature-screen "
                         f"(no FS screen named '{slug}' — a WF with no FS "
                         "entry is invented structure)")

    # --- the gate must have run: its own record is the only proof ------------
    # (Recorded by the orchestrator after a clean run; the script itself never
    # writes state — a gate that marks its own homework is not a gate.)
    state = read(".project-docs-state.json")
    if state:
        try:
            runs = json.loads(state).get("validator_runs") or []
        except json.JSONDecodeError:
            runs = []
        if not any(r.get("stage") == 5
                   and r.get("script") == "validate_wireframe.py"
                   and r.get("result") == "pass" for r in runs):
            fails.append("gate-not-recorded (state.validator_runs has no "
                         "validate_wireframe.py stage-5 pass)")

    for line in fails:
        print(line)
    print(f"\n{len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(Path(args[0] if args else "."), "--allow-backfill" in sys.argv))
