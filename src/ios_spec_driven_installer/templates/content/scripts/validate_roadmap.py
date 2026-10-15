#!/usr/bin/env python3
"""Roadmap ID-linkage gate.

Validates the machine-checkable linkage matrix at `roadmap/_id-matrix.md`
against the per-domain `roadmap/0N-*.md` files and upstream stages:

- every edge endpoint is inventoried (§1), no phantom IDs;
- no banned edges (WF->FR direct, FR-derives-WF, PRD minting WF, non-stage-3 minting EI/VD);
- no required-edge gaps (FR derives, WF covers/realizes/traces, UC covers,
  Flow visits, Spec lands-in);
- no depends-on cycle (real topological sort);
- at most 3 specs per phase;
- per-domain §F cross-domain tables agree with the matrix depends-on edges.

Usage: python3 validate_roadmap.py <spec-dir>
Exit 0 iff zero FAILs. Stdlib only.
"""

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

SPEC = re.compile(r"\bSpec-\d+\b")
PHASE = re.compile(r"\bPhase-\d+\b")
STAGE = re.compile(r"[Ss]tage\s*-?\s*(\d+)")
ARROW = re.compile(r"\b(Spec-\d+)\b\s*(?:->|-->|→)\s*\b(Spec-\d+)\b")
# Any non-stage-3 home for an EI/VD node: it may only be minted in stage 3
# (Design_Direction). Stage-3 itself is matched separately and passes.
OTHER_STAGE_HOME = re.compile(
    r"PRD|functional-requirements|wireframes|ux-flows|"
    r"feature-screen|roadmap|ux_flow", re.I)
FLOW_PREFIX = ("Flow", "TF", "SF")  # TF-/SF- are deprecated aliases of Flow-
# Canonical vocabulary. `blocks` is derived, never stored — ignore it here.
VOCAB = {"groups", "derives", "inspires", "serves", "realizes", "traces",
         "covers", "visits", "depends-on", "lands-in", "constrained-by"}


def canon_rel(rel: str) -> str:
    """Normalize a Rel cell: `depends on` / `depends_on` -> `depends-on`."""
    return re.sub(r"[\s_]+", "-", rel.strip().strip("`").lower())


def prefix(id_: str) -> str:
    m = re.match(r"([A-Za-z]+)-\d+$", id_.strip().strip("`"))
    return m.group(1) if m else ""


def is_example(cells: list) -> bool:
    """Clearly-marked example rows never fail: they name the pattern, not data."""
    text = " ".join(cells)
    return bool(re.search(r"example", text, re.I)
                or re.search(r"\bXXX\b|\.\.\.|…", text))


def tables(lines: list, base: int) -> list:
    """Split section lines into (header, [(lineno, cells)]) tables."""
    out, block = [], []
    for i, line in enumerate(lines):
        if line.strip().startswith("|"):
            block.append((base + i + 1, line))
        elif block:
            out.append(block)
            block = []
    if block:
        out.append(block)
    parsed = []
    for block in out:
        rows = []
        for lineno, line in block:
            cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
            if cells and not re.search(r"[A-Za-z0-9]", " ".join(cells)):
                continue  # `|---|---|` separator
            rows.append((lineno, cells))
        if rows:
            parsed.append((rows[0][1], rows[1:]))
    return parsed


def col(header: list, *names: str) -> int:
    want = {n.lower() for n in names}
    for i, h in enumerate(header):
        if h.strip().lower() in want:
            return i
    return -1


def section(lines: list, num: int) -> tuple:
    """Slice the `§<num>` section: (start_lineno, body_lines)."""
    head = re.compile(rf"^#{{1,4}}\s*(?:§\s*)?{num}[\s.:]")
    start = next((i for i, l in enumerate(lines) if head.search(l.strip())), -1)
    if start < 0:
        return -1, []
    nxt = re.compile(r"^#{1,4}\s*(?:§\s*)?\S")
    end = next((i for i in range(start + 1, len(lines)) if nxt.search(lines[i].strip())),
               len(lines))
    return start + 1, lines[start + 1:end]


def check_gate_record(spec: Path, stage: int = 8) -> list[str]:
    """The roadmap state contract — same semantics as the WF gate.
    Step 1: state_path = spec / ".project-docs-state.json". Step 2: missing
    → ["no-state …"] (fail-closed: no record, no pass). Step 3: parse JSON,
    take "validator_runs"; parse/OSError → []. Step 4: pass iff a well-formed run
    has stage == 8, script == "validate_roadmap.py", result == "pass" with
    non-empty engine + run-id (bootstrap protocol: first run on a clean set still
    reports gate-not-recorded — the agent appends a pass entry ONLY when content
    checks are clean, then re-runs to exit 0; see `project-docs-workflow`
    §State writes). Step 5: a stage-8 record that is not a well-formed pass
    → ["record-incomplete …"] (hand-written records without provenance do not
    count); no stage-8 record at all → ["gate-not-recorded …"]. Step 6: never
    write state — a gate that marks its own homework is not a gate."""
    state_path = spec / ".project-docs-state.json"
    if not state_path.exists():
        return ["no-state (.project-docs-state.json is missing — the gate "
                "is fail-closed: no record, no pass)"]
    try:
        runs = json.loads(state_path.read_text(
            encoding="utf-8")).get("validator_runs") or []
    except (json.JSONDecodeError, OSError):
        runs = []
    staged = [r for r in runs
              if r.get("stage") == stage
              and r.get("script") == "validate_roadmap.py"]
    good = [r for r in staged
            if r.get("result") == "pass"
            and isinstance(r.get("engine"), str) and r["engine"].strip()
            and isinstance(r.get("run-id"), str) and r["run-id"].strip()]
    if good:
        return []
    if staged:
        return ["record-incomplete (state.validator_runs has a "
                "validate_roadmap.py stage-8 record but no well-formed pass: "
                "need result=pass + non-empty engine + non-empty run-id — "
                "hand-written records without provenance do not count)"]
    return ["gate-not-recorded (state.validator_runs has no "
            "validate_roadmap.py stage-8 pass)"]


def main(spec: Path) -> int:
    fails: list = []

    def fail(rel: str, line: int, rule: str) -> None:
        fails.append(f"FAIL {rel}:{line} {rule}")

    matrix = spec / "roadmap" / "_id-matrix.md"
    rel = "roadmap/_id-matrix.md"
    if not matrix.exists():
        fail(rel, 0, "missing-matrix (roadmap/_id-matrix.md is absent — "
             "the linkage gate has nothing to check)")
        nodes, edges = {}, []
        text_lines: list = []
    else:
        text_lines = matrix.read_text(encoding="utf-8").splitlines()
        n1, body1 = section(text_lines, 1)
        n2, body2 = section(text_lines, 2)
        if n1 < 0:
            fail(rel, 1, "no-section-1 (§1 node inventory is missing)")
            body1 = []
        if n2 < 0:
            fail(rel, 1, "no-section-2 (§2 edge table is missing)")
            body2 = []
        nodes, edges = {}, []
        for header, rows in tables(body1, n1):
            ih, it, in_, im, ist = (col(header, "id"), col(header, "type"),
                                    col(header, "name"), col(header, "home"),
                                    col(header, "status"))
            if ih < 0:
                continue
            for lineno, cells in rows:
                if is_example(cells) or ih >= len(cells):
                    continue
                nid = cells[ih].strip()
                if not nid or not re.match(r"[A-Za-z]+-\d+$", nid):
                    continue
                nodes[nid] = {
                    "type": cells[it] if 0 <= it < len(cells) else "",
                    "home": cells[im] if 0 <= im < len(cells) else "",
                    "line": lineno,
                }
        for header, rows in tables(body2, n2):
            ff, fr, ft, fe = (col(header, "from"), col(header, "rel"),
                              col(header, "to"), col(header, "evidence"))
            if ff < 0 or fr < 0 or ft < 0:
                continue
            for lineno, cells in rows:
                if is_example(cells):
                    continue
                frm = cells[ff].strip() if ff < len(cells) else ""
                to = cells[ft].strip() if ft < len(cells) else ""
                if not frm or not to or "XXX" in frm + to:
                    continue
                edges.append({
                    "from": frm, "rel": canon_rel(cells[fr]),
                    "to": to,
                    "evidence": cells[fe] if 0 <= fe < len(cells) else "",
                    "line": lineno,
                })
    sec2 = next((i + 1 for i, l in enumerate(text_lines)
                 if re.search(r"^#{1,4}\s*(?:§\s*)?2[\s.:]", l.strip())), 1)

    def is_file(ref: str) -> bool:
        return "/" in ref or ref.endswith((".md", ".swift", ".kt"))

    # Phantom endpoints. File paths (file->FR via Covers) and structural
    # Phase tags are not inventory nodes, so they are exempt here.
    for e in edges:
        for side in ("from", "to"):
            v = e[side]
            if (v not in nodes and not is_file(v)
                    and not PHASE.fullmatch(v) and e["rel"] in VOCAB):
                fail(rel, e["line"], f"phantom-endpoint '{v}' "
                     f"({e['from']} {e['rel']} {e['to']} — not in §1 inventory)")

    # Banned edges. WF->FR is a forward edge (WF is frozen at Stage 5, before
    # FR exists at Stage 6); FR-derives-WF inverts the behavior source (FR must
    # derive via UC from PRD/FS — Layout Leakage). FR-traces/covers-WF design
    # evidence cites are legal and pass.
    for e in edges:
        if (prefix(e["from"]) == "WF" and prefix(e["to"]) == "FR"
                and e["rel"] in {"covers", "traces", "derives"}):
            fail(rel, e["line"], f"wf-to-fr-direct ({e['from']} {e['rel']} "
                 f"{e['to']} — WF must trace via UC, never straight to FR)")
        if (prefix(e["from"]) == "FR" and prefix(e["to"]) == "WF"
                and e["rel"] == "derives"):
            fail(rel, e["line"], f"fr-to-wf-derives ({e['from']} {e['rel']} "
                 f"{e['to']} — FR must derive via UC, never straight from WF)")
        if prefix(e["from"]) in {"EI", "VD"} or prefix(e["to"]) in {"EI", "VD"}:
            m = STAGE.search(e["evidence"])
            if m and m.group(1) != "3":
                fail(rel, e["line"], f"stage-mints-ei-vd ({e['from']} {e['rel']} "
                     f"{e['to']} — Evidence cites stage {m.group(1)}, EI-/VD- "
                     "are minted in stage 3 only)")
    for nid, n in nodes.items():
        p = prefix(nid)
        if p == "WF" and re.search(r"PRD", n["home"]):
            fail(rel, n["line"], f"prd-mints-wf ({nid} Home cites PRD — "
                 "screens are minted in wireframes/ux-flows, never PRD)")
        if p in {"EI", "VD"} and n["home"]:
            m = STAGE.search(n["home"])
            if ((m and m.group(1) != "3")
                    or (not m and OTHER_STAGE_HOME.search(n["home"]))):
                fail(rel, n["line"], f"stage-mints-ei-vd ({nid} Home "
                     f"'{n['home']}' is not stage 3 — EI-/VD- live in "
                     "Design_Direction)")

    frs = [i for i in nodes if prefix(i) == "FR"]
    wfs = [i for i in nodes if prefix(i) == "WF"]
    ucs = [i for i in nodes if prefix(i) == "UC"]
    flows = [i for i in nodes if prefix(i) in FLOW_PREFIX]
    specs = [i for i in nodes if prefix(i) == "Spec"]

    def ins(to: str, r: str, from_prefix: str = "") -> list:
        return [e for e in edges if e["to"] == to and e["rel"] == r
                and (not from_prefix or prefix(e["from"]) == from_prefix)]

    def outs(frm: str, r: str) -> list:
        return [e for e in edges if e["from"] == frm and e["rel"] == r]

    # Required-edge gaps. Each class below is one LINKAGE REPORT row; the
    # (satisfied, total) pairs feed the score, so keep them in one place.
    cov: dict = {}

    def gap(ids: list, ok, name: str, hint: str) -> None:
        good = sum(1 for i in ids if ok(i))
        cov[name] = (good, len(ids))
        for i in ids:
            if not ok(i):
                fail(rel, nodes[i]["line"], f"{name}-gap {i} ({hint})")

    def cover(ids: list, ok, name: str) -> None:
        """Coverage without FAIL — informational rows only."""
        cov[name] = (sum(1 for i in ids if ok(i)), len(ids))

    gap(frs, lambda i: len(ins(i, "derives")) >= 1, "fr-derives",
        "no UC derives edge into it — every FR derives from a UC")
    gap(wfs, lambda i: len(ins(i, "covers", "Spec")) == 1, "wf-covers",
        "needs exactly 1 covers-from-Spec edge")
    gap(wfs, lambda i: len(outs(i, "realizes")) >= 1, "wf-realizes",
        "no realizes edge to an EI — every screen realizes one")
    gap(wfs, lambda i: len(outs(i, "traces")) >= 1, "wf-traces",
        "no traces edge to a UC — every screen traces one")
    gap(ucs, lambda i: len(ins(i, "covers", "Spec")) >= 1, "uc-covers",
        "no covers-from-Spec edge — every UC lands in a spec")
    gap(flows, lambda i: len(outs(i, "visits")) >= 1, "flow-visits",
        "no visits edge to a WF — every Flow visits a screen")
    gap(specs, lambda i: len(outs(i, "lands-in")) == 1, "spec-lands-in",
        "needs exactly 1 lands-in edge to a Phase")
    cover(ucs, lambda i: len(outs(i, "inspires")) >= 1, "uc-inspires")
    # depends-on cycle — Kahn's topological sort; whatever remains is cyclic.
    dep = [(e["from"], e["to"]) for e in edges
           if e["rel"] == "depends-on" and SPEC.fullmatch(e["from"])
           and SPEC.fullmatch(e["to"])]
    adj: dict = defaultdict(set)
    indeg: dict = defaultdict(int)
    for a, b in dep:
        if b not in adj[a]:
            adj[a].add(b)
            indeg[b] += 1
        indeg.setdefault(a, indeg.get(a, 0))
    queue = sorted([n for n, d in indeg.items() if d == 0])
    while queue:
        cur = queue.pop(0)
        for n in sorted(adj.pop(cur, ())):
            indeg[n] -= 1
            if indeg[n] == 0:
                queue.append(n)
        queue.sort()
    if adj:
        # Walk one cycle for the report.
        start = sorted(adj)[0]
        path, seen = [start], {start}
        while True:
            nxt = sorted(adj[path[-1]])[0]
            path.append(nxt)
            if nxt in seen:
                path = path[path.index(nxt):]
                break
            seen.add(nxt)
        eline = next((e["line"] for e in edges
                      if e["rel"] == "depends-on" and e["from"] == path[0]
                      and e["to"] == path[1]), sec2)
        fail(rel, eline, "depends-on-cycle {} (topological sort failed — "
             "break the loop)".format(" -> ".join(path)))

    # At most 3 specs per phase (counted from lands-in edges).
    per_phase: dict = defaultdict(set)
    for e in edges:
        if (e["rel"] == "lands-in" and SPEC.fullmatch(e["from"])
                and PHASE.fullmatch(e["to"])):
            per_phase[e["to"]].add(e["from"])
    for ph in sorted(per_phase):
        if len(per_phase[ph]) > 3:
            fail(rel, sec2, f"phase-overload {ph} has {len(per_phase[ph])} specs "
                 f"({', '.join(sorted(per_phase[ph]))} — max 3 per phase)")

    # §F cross-domain tables vs matrix depends-on edges, both directions.
    # §F Blocks rows are converted to depends-on direction first, so the
    # derived `blocks` direction is never compared as such.
    domain_files = sorted((spec / "roadmap").glob("0*.md")) \
        if (spec / "roadmap").exists() else []
    f_pairs: set = set()
    domain_of: dict = {}
    for f in domain_files:
        lines = f.read_text(encoding="utf-8").splitlines()
        fi = next((i for i, l in enumerate(lines)
                   if re.match(r"^#{1,4}\s*F[\s.:]", l.strip())), len(lines))
        pre, secf = "\n".join(lines[:fi]), lines[fi:]
        locals_ = set(SPEC.findall(pre)) or set(SPEC.findall("\n".join(lines)))
        for s in locals_:
            domain_of.setdefault(s, f.name)
        # names the same edges the §F table repeats — collect both.
        cur_spec = ""
        for l in lines:
            m = re.match(r"^#{2,4}\s*B\.\d+\s*(Spec-\d+)", l.strip())
            if m:
                cur_spec = m.group(1)
                continue
            if re.match(r"^#{1,4}\s", l.strip()):
                cur_spec = ""
            d = re.search(r"\*\*Depends on\*\*:\s*(.+)", l)
            if d and cur_spec:
                for dep_spec in SPEC.findall(d.group(1)):
                    if dep_spec != cur_spec:
                        f_pairs.add((cur_spec, dep_spec))
        cur = ""  # depends | blocks, from the §F table heading
        for tbl_lines in [b for b in "\n".join(secf).split("\n\n")
                          if "|" in b]:
            rows = [l for l in tbl_lines.splitlines() if l.strip().startswith("|")]
            if len(rows) < 2:
                continue
            head = rows[0].lower()
            if "depend" in head:
                cur = "depends"
            elif "block" in head:
                cur = "blocks"
            else:
                continue
            for row in rows[1:]:
                cells = [c.strip() for c in row.strip().strip("|").split("|")]
                if cells and not re.search(r"[A-Za-z0-9]", " ".join(cells)):
                    continue
                if is_example(cells):
                    continue
                in_row = set(SPEC.findall(" ".join(cells)))
                arrows = set()
                for a, b in ARROW.findall(" ".join(cells)):
                    arrows.add((a, b))
                if arrows:
                    pairs = arrows
                else:
                    in_local = in_row & locals_
                    ext = in_row - locals_ or (in_row - in_local)
                    base = in_local or locals_
                    if cur == "depends":
                        pairs = {(l_, e) for l_ in base for e in ext}
                    else:
                        pairs = {(e, l_) for l_ in base for e in ext}
                f_pairs |= pairs
    # Same-domain pairs are not cross-domain: filter both sides identically.
    # With no domain files, domains are unknowable — skip the comparison.
    if domain_files:
        f_pairs = {(a, b) for a, b in f_pairs
                   if domain_of.get(a, a) != domain_of.get(b, b)}
        m_pairs = {(a, b) for a, b in dep
                   if domain_of.get(a, a) != domain_of.get(b, b)}
    else:
        m_pairs = set()
    for a, b in sorted(m_pairs - f_pairs):
        fail(rel, sec2,
             f"sectionF-mismatch {a} depends-on {b} (matrix edge has no §F row)")
    for a, b in sorted(f_pairs - m_pairs):
        fail(rel, sec2,
             f"sectionF-mismatch {a} depends-on {b} (§F row has no matrix edge)")

    # State contract (stage 8): the gate's own run must be on record. Same
    # list, same exit code — no second exit path; the linkage report below
    # still prints unchanged. Extended before the FAIL print loop so the
    # failure is visible in the FAIL list, not just counted.
    fails.extend(check_gate_record(spec))
    for line in fails:
        print(line)
    print("\nLINKAGE REPORT")
    sat = tot = 0
    for name in ("fr-derives", "wf-covers", "wf-realizes", "wf-traces",
                 "uc-covers", "flow-visits", "spec-lands-in"):
        s, t = cov.get(name, (0, 0))
        sat, tot = sat + s, tot + t
        pct = 100.0 * s / t if t else 100.0
        print(f"{name}: {s}/{t} ({pct:.0f}%)")
    score = round(100 * sat / tot) if tot else 100
    print(f"linkage score: {score}/100")
    # Informational only (never FAILs): UC→EI inspiration coverage.
    # Every UC should inspire ≥1 EI, but the contract requires EI only
    # per-FS — so a gap here is a Tech-Lead review hint, not a hold.
    for name in ("uc-inspires",):
        s, t = cov.get(name, (0, 0))
        if t:
            pct = 100.0 * s / t
            print(f"{name}: {s}/{t} ({pct:.0f}%) [info only]")
    print(f"\n{len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(Path(args[0] if args else ".")))
