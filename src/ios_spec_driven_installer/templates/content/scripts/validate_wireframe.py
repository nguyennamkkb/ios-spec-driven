#!/usr/bin/env python3
"""Stage 5 wireframe gate.

Blocks Step 6 when a Wireframes set claims an alignment it does not have:
a Feature Screen with no WF coverage, a WF pointing at no FS screen, two
WFs sharing one FS screen or one screen name, duplicated or gapped WF
numbering, missing or dangling Source UC / Source EI / Owner F-XXX cites,
an F cite bound to another screen, a premature FR cite, an empty or
heading-only domain file, missing state coverage, a missing back-fill, a
missing stage-5 gate record, an onboarding set with fewer than 6 screens or
missing hero slots, or an image asset (AST-XXX) whose registry row
is missing, uncited, mis-aspect-ratioed, alt-less, prompt-less, or styled
without citing Design_Direction.md §5 and opening its prompt with the §5
Style lock block (`asset-style-drift`).

Run:   python3 scripts/validate_wireframe.py <spec-dir> [--allow-backfill]
Exit:  0 clean · 1 failures, printed as "<file> <WF-id> <check>"
Phase: run after Stage 5, before Stage 6. The gate record lands in
       state.validator_runs with stage 5 on pass. Non-zero blocks Stage 6.
       Bare = pre-backfill: any FR-XXX in the `FR (back-fill)` column or a
       domain body fails. After Stage 6 back-fills FR cites, re-run with
       --allow-backfill (FR cites allowed; NFR-/ERR-/VR-XXX never are —
       no back-fill writes them).

Not checked: whether Design_Direction §§4–5 / VD tokens were read (not
machine-observable), and the quality of archetype/density judgment. The
gate verifies structure and traceability — that every WF ↔ FS link
resolves — not whether a composition is good. A gate that judges taste
would be argued with, and an argued gate is worse than none.

Checked because a run cannot fake it: an FS screen either has a WF row
naming its FS-XXX or it does not; a cite either resolves to its source
file or it dangles; a domain file either carries its §A–§G body or it
is an empty shell.
"""

import re
import sys
from pathlib import Path

from _gate_state import record_failures

WF = re.compile(r"\bWF-\d{3}\b")
UC = re.compile(r"\bUC-\d{3}\b")
EI = re.compile(r"\bEI-\d{3}\b")
F = re.compile(r"\bF-\d{3}\b")
FR = re.compile(r"\bFR-\d{3}\b")
NFR = re.compile(r"\bNFR-\d{3}\b")
ERR = re.compile(r"\bERR-\d{3}\b")
VR = re.compile(r"\bVR-\d{3}\b")
FS = re.compile(r"\bFS-\d{3}\b")
EMPTY_CELL = re.compile(r"\bMISSING\b|^\s*—\s*$", re.I)
FS_FILE = re.compile(r"^FS-(\d{3})-(.+)\.md$")
SECTION3 = re.compile(r"^#{1,4}\s*(?:§\s*)?3[\s.:]")
HEADING = re.compile(r"^#{1,4}\s")
SECTION1 = re.compile(r"^##\s*§?\s*1[\s.:]")
H2 = re.compile(r"^##\s")
STATES = (
    ("First Visit", re.compile(r"first\s+visit", re.I)),
    ("Returning", re.compile(r"\breturning\b", re.I)),
    ("Error", re.compile(r"\berror\b", re.I)),
    ("Loading", re.compile(r"\bloading\b", re.I)),
    ("Empty", re.compile(r"\bempty\b", re.I)),
    ("Success", re.compile(r"\bsuccess\b", re.I)),
    ("Disabled", re.compile(r"\bdisabled\b", re.I)),
)
TOUCH = re.compile(r"touch[-\s]?targets?", re.I)
SECTIONS = "ABCDEFG"


def _g_label(label: str) -> re.Pattern:
    """A §G required-output label as a literal line-anchored regex: markdown
    prefixes (`- `, `**`, `|`, `1. `) and an optional `§G` tag are allowed,
    anything else is not — no fuzzy matching (cf. screen-inflation)."""
    return re.compile(r"^[\s\-*|>0-9.`]*?(?:§G\s*)?" + re.escape(label), re.M)


# The 4 machine-checked §G required-output items (source:
# 12-creative-information-composition §6). Each entry is (failure name,
# human label, literal line-anchored pattern).
G_REQUIRED = (
    ("grouping-map", "Grouping map and relationship type:",
     _g_label("Grouping map and relationship type:")),
    ("container-inventory", "Container inventory with justification:",
     _g_label("Container inventory with justification:")),
    ("vh-order", "Visual Hierarchy #1 → #4 (eye-priority order):",
     _g_label("Visual Hierarchy #1 → #4 (eye-priority order):")),
    ("ascii-layout", "ASCII layout with component references:",
     _g_label("ASCII layout with component references:")),
)
# `**Screen**: `WF-XXX`` — the skeleton's per-screen marker (§5.2). Splits a
# domain file into per-screen scopes for the §G contract and state coverage.
SCREEN_MARKER = re.compile(r"\*\*Screen\*\*:\s*`(WF-\d{3})`")


def slugify(name: str):
    """Screen Name → filename slug, mirroring the FS slug rule
    (lowercase, `&`/runs of non-alphanumerics become one `-`). Used only
    to detect two WF rows sharing one screen name — the WF↔FS join itself
    is by FS-XXX id, never by name."""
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


def section1_body(text: str) -> str:
    """Body under the `## §1` heading, up to the next `## ` heading."""
    lines = text.splitlines()
    start = next(
        (i for i, line in enumerate(lines) if SECTION1.search(line.strip())),
        -1,
    )
    if start < 0:
        return ""
    end = next(
        (i for i, line in enumerate(lines[start + 1 :], start + 1)
         if H2.search(line.strip())),
        len(lines),
    )
    return "\n".join(lines[start + 1 : end])


def has_section(text: str, letter: str) -> bool:
    """A §A–§G section exists as a markdown heading or a bold skeleton
    label (`## §B.` and `**B.` both count — the skill's inline skeleton
    uses the bold form). Presence only; emptiness is caught by the
    state/touch checks."""
    return bool(re.search(
        rf"^#{{1,4}}\s*(?:§\s*)?{letter}[\s.:]|^\*\*{letter}[\s.:]",
        text, re.M))

def section_letter(text: str, letter: str) -> str:
    """Body under a §A–§G heading (`## §D.` and `**D.` both count), up to the
    next letter heading. Empty when the heading is absent."""
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines)
                  if re.search(rf"^(#{{1,4}}\s*(?:§\s*)?{letter}[\s.:]"
                               rf"|\*\*{letter}[\s.:])", line.strip())), -1)
    if start < 0:
        return ""
    end = next((i for i, line in enumerate(lines[start + 1:], start + 1)
                if re.search(r"^(#{1,4}\s*(?:§\s*)?[A-G][\s.:]|\*\*[A-G][\s.:])",
                             line.strip())), len(lines))
    return "\n".join(lines[start + 1:end])

def screen_blocks(text: str) -> list[str]:
    """Split a domain file into per-screen scopes at `**Screen**:` markers.
    Step 1: locate every SCREEN_MARKER. Step 2: fewer than 2 → [] (the gate
    falls back to file scope). Step 3: cut marker i up to marker i+1 (last
    block runs to end of text). Step 4: stripped blocks; no markdown parsing,
    offsets only."""
    marks = list(SCREEN_MARKER.finditer(text))
    if len(marks) < 2:
        return []
    return [text[m.start(): (marks[i + 1].start() if i + 1 < len(marks)
                             else len(text))].strip()
            for i, m in enumerate(marks)]


def check_g_contract(text: str) -> list[str]:
    """The §G required-output block, pure (no I/O). The caller prefixes the
    file/screen tag. Step 1: scopes = screen_blocks(text) or [text]. Step 2:
    §G body via section_letter. Step 3: empty body → no-g-section. Step 4: a
    G_REQUIRED label with no match → no-<name>. Step 5: container-inventory
    also passes on ≥1 `[Component:` cite in the §G body. Step 6: bare issue
    strings; the caller tags them."""
    out: list[str] = []
    for scope in screen_blocks(text) or [text]:
        g_body = section_letter(scope, "G")
        if not g_body.strip():
            out.append("no-g-section (§G has a heading but an empty body — "
                       "the required-output block of "
                       "12-creative-information-composition §6 is missing)")
            continue
        for name, label, pat in G_REQUIRED:
            if pat.search(g_body):
                continue
            if name == "container-inventory" and "[Component:" in g_body:
                continue
            out.append(f"no-{name} (§G lacks '{label}' — the required-output "
                       "block of 12-creative-information-composition §6; a "
                       "grouped prose paragraph is not the block)")
    return out


def check_state_scope(text: str) -> list[str]:
    """Per-screen state coverage (WP5 G12). Step 1: scopes = screen_blocks or
    [whole file]. Step 2: absent STATES per scope. Step 3: file scope keeps
    the original missing-states wording verbatim; block scopes carry the
    screen's WF tag so the failure names the right screen."""
    scopes = screen_blocks(text)
    if not scopes:
        absent = [name for name, pat in STATES if not pat.search(text)]
        if absent:
            return [f"missing-states {', '.join(absent)} (domain file lacks "
                    "state coverage — every screen needs its 7 states present)"]
        return []
    out: list[str] = []
    for blk in scopes:
        m = SCREEN_MARKER.search(blk)
        tag = m.group(1) if m else "screen"
        absent = [name for name, pat in STATES if not pat.search(blk)]
        if absent:
            out.append(f"missing-states {', '.join(absent)} ({tag} lacks "
                       "state coverage — every screen needs its 7 states "
                       "present)")
    return out


def norm(header: str) -> str:
    return header.strip().strip("`").lower()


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

def main(spec: Path, allow_backfill: bool) -> int:
    def read(rel: str) -> str:
        p = spec / rel
        return p.read_text(encoding="utf-8") if p.exists() else ""

    fails: list[str] = []

    def report() -> int:
        for line in fails:
            print(line)
        print(f"\n{len(fails)} failure(s)")
        return 1 if fails else 0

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
            i_wf = next((i for i, h in enumerate(heads) if "wf" in h), -1)
            i_name = next(
                (i for i, h in enumerate(heads) if "screen name" in h), -1)
            i_domain = next(
                (i for i, h in enumerate(heads) if h == "domain"), -1)
            i_fs = next(
                (i for i, h in enumerate(heads) if "owner fs" in h), -1)
            i_uc = next(
                (i for i, h in enumerate(heads)
                 if "owner uc" in h), -1)
            i_ei = next(
                (i for i, h in enumerate(heads)
                 if "owner ei" in h), -1)
            i_f = next(
                (i for i, h in enumerate(heads)
                 if "owner f" in h and "owner fs" not in h), -1)
            i_fr = next((i for i, h in enumerate(heads) if "fr" in h
                         and "owner" not in h), -1)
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
                        "fs": set(FS.findall(cell(i_fs))),
                        "uc": cell(i_uc),
                        "ei": cell(i_ei),
                        "f": cell(i_f),
                        "fr": cell(i_fr),
                    })
    if not rows:
        fails.append("no-inventory (Wireframes.md §3 Screen Inventory Summary "
                     "is missing or names no WF-XXX — refusing to report a pass)")
        return report()

    # --- the Owner FS-XXX column is load-bearing: without it the WF↔FS ---
    # --- join falls back to names, which collapse (L5/L7). Refuse early. ---
    if i_fs < 0:
        fails.append("no-fs-column (Wireframes.md §3 has no 'Owner FS-XXX' "
                     "column — add it between 'Domain' and 'Owner UC'; every "
                     "row must name its FS-XXX, e.g. `| WF-002 | Login | ... "
                     "| 01-demo | FS-002 | UC-001 | ... |`)")
        return report()

    # --- refuse-to-pass: no per-domain wireframe files -----------------------
    domain_files = sorted((spec / "wireframes").glob("[0-9]*-*.md")) \
        if (spec / "wireframes").is_dir() else []
    if not domain_files:
        fails.append(f"no-domain-files (no wireframes/[0-9]*-*.md under {spec} — "
                     "refusing to report a pass)")
        return report()

    # --- source sets ----------------------------------------------------------
    prd_ucs = set(UC.findall(read("PRD.md")))
    ei_defined = set(
        re.findall(r"`(EI-\d{3})`", read("Design_Direction.md"))
    )
    f_defined: set[str] = set()
    f_home: dict[str, set] = {}
    fmap = spec / "feature-screens" / "_function-map.md"
    if fmap.exists():
        for line in fmap.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|") or "example" in line.lower():
                continue
            for fid in F.findall(line):
                f_defined.add(fid)
                f_home.setdefault(fid, set()).update(FS.findall(line))

    # --- deferred FS screens: recorded `deferred` in the FS master index -----
    # (same substring convention as the handoff gate: a row naming an FS-XXX
    # that also says "defer" excludes it from coverage and back-fill.)
    deferred: set[str] = set()
    index = read("Feature_Screen.md")
    if index:
        for line in index.splitlines():
            if "defer" in line.lower():
                deferred.update(FS.findall(line))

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
        is_ob = "onboard" in (r["name"] or "").lower()
        if not r["fs"]:
            fail("no-owner-fs (row names no FS-XXX — every WF maps 1:1 to "
                 "exactly one FS screen, system rows included)")
        if not ucs and not system:
            fail("no-source-uc (row names no UC-XXX — every non-system "
                 "screen traces one Source UC)")
        if not eis and not system:
            fail("no-source-ei (row names no EI-XXX — every non-system "
                 "screen realizes one Source EI)")
        if not fs and not system:
            fail("no-owner-f (row names no F-XXX — every non-system screen "
                 "is owned by a frozen function-map entry)")
        if is_ob and (not ucs or not eis or not fs):
            fail("onboarding-needs-cites (onboarding rows are first-class: Owner FS-XXX + Source UC-XXX + Source EI-XXX + Owner F-XXX — the system cite-exemption does not cover onboarding, see references/_onboarding.md §4)")
        for uc in sorted(set(ucs) - prd_ucs):
            fail(f"unresolvable-uc-cite {uc} (not in PRD §5 — "
                 "a Source UC must exist)")
        for ei in sorted(set(eis) - ei_defined):
            fail(f"unresolvable-ei-cite {ei} (not in Design_Direction §2 EI "
                 "Annex — a Source EI must exist)")
        for f in sorted(set(fs) - f_defined):
            fail(f"unresolvable-f-cite {f} (not in "
                 "feature-screens/_function-map.md — an Owner F-XXX must exist)")
        for f in sorted(set(fs) & set(f_home)):
            if not (r["fs"] & f_home[f]):
                fail(f"f-wrong-screen {f} (bound to "
                     f"{', '.join(sorted(f_home[f])) or 'no screen'} in "
                     "_function-map.md — an Owner F-XXX must belong to this "
                     "row's FS screen)")
        if not allow_backfill:
            frs = FR.findall(r["fr"])
            if frs:
                fail(f"forward-read {frs[0]} (two-phase trace forbids it — "
                     "if Stage 6 back-filled this into the FR column, re-run "
                     "with --allow-backfill)")

    # --- (system) rows are capped: Splash + 6 onboarding + Paywall = 8 --------
    # --- (see references/_onboarding.md §4). More is a run hiding designed ----
    # --- screens behind the cite-exemption. ------------------------------------
    n_system = sum(1 for r in rows if r["domain"].strip().lower() == "(system)")
    if n_system > 8:
        fails.append(f"Wireframes.md system-row-cap ({n_system} (system) rows "
                     "exceed the 8 system screens Splash + 6 onboarding + "
                     "IAP/Paywall — a designed screen may not hide behind the "
                     "system cite-exemption)")
    # --- onboarding is a first-run argument, not one row ----------------------
    # Six distinct onboarding screens minimum (presence-conditional like the
    # handoff gate: a concept-approved no-entry onboarding holds zero rows).
    ob_rows = [r for r in rows if "onboard" in (r["name"] or "").lower()]
    if ob_rows and len(ob_rows) < 6:
        fails.append(f"Wireframes.md onboarding-min-6 ({len(ob_rows)} onboarding row(s) — a set with onboarding holds ≥6 distinct screens, see references/_onboarding.md §2 Rule 1)")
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
        fails.append("Wireframes.md visual-research-missing (no references/visual-research batch with SELECTION.md + ≥1 keep image — the Stage-3 visual hook always runs, see references/_visual-research.md fence 6)")

    # --- visual structure: cards + grouping + informs (3-batch upgrade) ----
    # Append-only: the presence check above is untouched. Guarded by vr_ok so
    # the zero-batch case keeps its single existing failure line (blueprint
    # §3.3 run_visual_structure_checks step 2 still covers direct calls).
    # NOTE: the local VISREF below is reused as-is, not refactored.
    if vr_ok:
        fails.extend(run_visual_structure_checks(spec))

    # --- two-way WF ↔ FS alignment, joined by FS-XXX id -------------------------
    fs_dir = spec / "feature-screens"
    fs_files: dict[str, str] = {}
    if fs_dir.is_dir():
        for f in sorted(fs_dir.glob("FS-*.md")):
            m = FS_FILE.match(f.name)
            if m:
                fs_files.setdefault(f"FS-{m.group(1)}", f.name)
    covered: dict[str, list] = {}
    for r in rows:
        for fsid in r["fs"]:
            covered.setdefault(fsid, []).append(r["id"])
    for fsid in sorted(set(fs_files) - set(covered) - deferred):
        fails.append(f"{fs_files[fsid]} {fsid} fs-screen-uncovered (no WF row "
                     "covers this FS screen — every FS index screen "
                     "needs WF coverage)")
    for fsid in sorted(set(covered) - set(fs_files)):
        for wid in covered[fsid]:
            fails.append(f"Wireframes.md {wid} wf-not-in-feature-screen "
                         f"({fsid} names no feature-screens/FS-*.md file — "
                         "a WF with no FS entry is invented structure)")
    for fsid in sorted(fsid for fsid, wids in covered.items() if len(set(wids)) > 1):
        fails.append(f"Wireframes.md fs-double-covered {fsid} (claimed by "
                     f"{', '.join(sorted(set(covered[fsid])))} — one FS screen "
                     "takes exactly one WF)")
    by_name: dict[str, list] = {}
    for r in rows:
        by_name.setdefault(slugify(r["name"]), []).append(r["id"])
    for slug, wids in sorted(by_name.items()):
        if slug and len(set(wids)) > 1:
            fails.append(f"Wireframes.md wf-name-collision '{slug}' (shared by "
                         f"{', '.join(sorted(set(wids)))} — two WF rows must "
                         "not share one screen name)")

    domain_of = {r["id"]: r["domain"] for r in rows}
    # --- domain bodies: no empty shells, full §A–§G, no forward reads ---------
    for path in domain_files:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        if not text.strip():
            fails.append(f"{path.name} empty-domain-file (0-byte domain file — "
                         "an absent artifact is not evidence)")
            continue
        missing = [L for L in SECTIONS if not has_section(text, L)]
        if missing:
            fails.append(f"{path.name} missing-sections {' '.join(missing)} "
                         "(domain file lacks §A–§G section headings — "
                         "a heading-only shell is not a wireframe)")
        for pat, kind in ((FR, "FR"), (NFR, "NFR"), (ERR, "ERR"), (VR, "VR")):
            hits = pat.findall(text)
            if not hits:
                continue
            if kind == "FR" and allow_backfill:
                continue
            extra = ("if Stage 6 back-filled this into the body, only FR "
                     "cites are covered by --allow-backfill" if kind == "FR"
                     else "NFR-/ERR-/VR-XXX are never citable in Stage-5 "
                     "domain files — no back-fill writes them")
            fails.append(f"{path.name} forward-read {hits[0]} (two-phase trace "
                         f"forbids {kind} cites in domain bodies — {extra})")
            break
        # U2: system screens are exempt from state coverage — Splash/Terms/About
        # have no meaningful Empty/Disabled, and forcing the words breeds dummy
        # text. The exemption holds only when EVERY WF cited in this file maps
        # to a `(system)` §3 row; one normal screen keeps the full check. The
        # system-row cap above stays in force, so this cannot reopen escape L1.
        wfs_in_file = set(WF.findall(text))
        all_system = bool(wfs_in_file) and all(
            domain_of.get(w, "").strip().lower() == "(system)"
            for w in wfs_in_file)
        if not TOUCH.search(text):
            fails.append(f"{path.name} missing-touch-target-row (domain file "
                         "names no touch target — every screen sizes its "
                         "tappables against the ladder)")
        # WP2 §G contract (UC-2): every scope carries the required-output
        # block. All-system files are NOT exempt here — U2 covers states only.
        blocks = screen_blocks(text)
        if blocks:
            markers = [m.group(1) for m in SCREEN_MARKER.finditer(text)]
            for i, blk in enumerate(blocks):
                tag = markers[i] if i < len(markers) else f"block-{i + 1}"
                for issue in check_g_contract(blk):
                    fails.append(f"{path.name} {tag} {issue}")
        else:
            for issue in check_g_contract(text):
                fails.append(f"{path.name} {issue}")
        # WP5 G12: per-screen state scope; single-screen files keep the exact
        # old wording via check_state_scope.
        if not all_system:
            for issue in check_state_scope(text):
                fails.append(f"{path.name} {issue}")
        # U12: every navigation target named in §D must resolve to an
        # allocated WF — a dangling target is a dead-end Stage-7 flow.
        # (Replaces the proposed AI-agent simulation: deterministic instead.)
        d_body = section_letter(text, "D")
        if d_body:
            allocated = {r["id"] for r in rows}
            for target in sorted(set(WF.findall(d_body)) - allocated):
                fails.append(f"{path.name} unresolvable-nav-target {target} "
                             "(§D navigates to a WF with no §3 row — "
                             "a dead-end target breaks Stage-7 flows)")

    # --- asset registry ↔ image slots (AST-XXX) --------------------------------
    # The wireframe stage mints AST-XXX (image briefs) in the app-wide
    # `wireframes/_asset-registry.md`. Every AST-XXX cited in a domain body must
    # have exactly one row; every row must be cited (or be `app-wide`) and carry
    # a valid aspect (∈ the Design_Direction §5 set), an alt-or-decorative value,
    # and a Design_Direction §5 style cite. The registry is a text doc-artifact,
    # never a render.
    ASSET = re.compile(r"\bAST-\d{3}\b")
    AST_ID = re.compile(r"^AST-\d{3}$")
    VISREF = re.compile(r"visual-research/[A-Za-z0-9_.\-/]+")

    cited_assets: dict = {}
    for path in domain_files:
        try:
            body = path.read_text(encoding="utf-8")
        except OSError:
            continue
        for aid in sorted(set(ASSET.findall(body))):
            cited_assets.setdefault(aid, path.name)

    registry = spec / "wireframes" / "_asset-registry.md"
    if cited_assets and not registry.exists():
        fails.append("wireframes/_asset-registry.md asset-registry-missing (a "
                     "domain body cites AST-XXX but the registry is missing — "
                     "mint the image briefs at Stage 5)")

    # allowed aspect set = the Design_Direction §5 declaration, else the canon
    dd_text = read("Design_Direction.md")
    m = re.search(r"aspect\s*∈\s*\{([^}]*)\}", dd_text)
    allowed = ({c.strip() for c in re.split(r"[,·]", m.group(1)) if c.strip()}
               if m else set()) or {"3:4", "4:3", "16:9", "9:16", "1:1"}
    # D1: the DD §5 Style lock block — every prompt opens with it verbatim.
    lock = re.search(r"\*\*Style lock block\*\*.*?```text\n(.*?)```",
                     dd_text, re.S)
    style_lock = re.sub(r"\s+", " ", lock.group(1)).strip() if lock else ""
    # D2: the palette values the DD declared. A prompt may only carry these
    # (an invented hex is style drift) and must state a background at all.
    DD_HEX = set(re.findall(r"#[0-9A-Fa-f]{6}\b", dd_text))
    PROMPT_HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
    INLINE_NEGATIVE = re.compile(r"\b(?:no|not|without|never)\b", re.I)
    UI_WORD = re.compile(r"\b(?:screen|button|navbar|headline|label|caption)\b",
                         re.I)
    # A UI word may only appear bound to a textless shape (lesson 1).
    UI_BOUND = re.compile(r"(?:shape|bars|blocks|silhouette|redacted)", re.I)
    BLEND = re.compile(r"^(?:edge-to-edge|tone-match #[0-9A-Fa-f]{6})$")

    reg_rows: list = []
    if registry.exists():
        lines, in_fence = [], False
        for ln in registry.read_text(encoding="utf-8").splitlines():
            if ln.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if not in_fence and ln.strip().startswith("|"):
                lines.append(ln)
        hi = next((i for i, ln in enumerate(lines)
                   if "asset" in ln.lower() and "aspect" in ln.lower()), -1)
        if hi >= 0:
            heads = [norm(c) for c in lines[hi].strip().strip("|").split("|")]

            def col(*names: str) -> int:
                return next((i for i, h in enumerate(heads)
                             if any(n in h for n in names)), -1)

            i_sc, i_ro, i_p, i_pr, i_ng, i_asp, i_alt, i_sty = (
                col("screen"), col("role"), col("placed"), col("prompt"),
                col("negative"), col("aspect"), col("alt"), col("style"))
            for ln in lines[hi + 1:]:
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                if not cells or all(
                    re.fullmatch(r":?-+:?", c.strip("` ")) or not c
                    for c in cells
                ):
                    continue
                aid = next((c.strip("` ") for c in cells
                            if AST_ID.match(c.strip("` "))), "")
                if not aid:
                    continue

                def cell(i: int) -> str:
                    return cells[i] if 0 <= i < len(cells) else ""

                reg_rows.append({"id": aid, "placed": cell(i_p),
                                 "screen": cell(i_sc).strip("` "),
                                 "role": cell(i_ro).strip("` ").lower(),
                                 "prompt": cell(i_pr).strip("` "),
                                 "negative": cell(i_ng).strip("` "),
                                 "aspect": cell(i_asp).strip("` "),
                                 "alt": cell(i_alt).strip("` "),
                                 "style": cell(i_sty)})
    if registry.exists():
        text = registry.read_text(encoding="utf-8")
        in_fence2 = False
        cur: dict = {}
        multi: str = ""

        def flush() -> None:
            if cur.get("id"):
                reg_rows.append({
                    "id": cur.get("id", ""),
                    "placed": cur.get("placed-on", cur.get("placed", "")),
                    "screen": cur.get("screen", ""),
                    "role": cur.get("role", "").lower(),
                    "prompt": cur.get("prompt", ""),
                    "negative": cur.get("negative", ""),
                    "aspect": cur.get("aspect", ""),
                    "alt": cur.get("alt", ""),
                    "placement": cur.get("placement", ""),
                    "blend": cur.get("blend", ""),
                    "style": cur.get("style source", cur.get("style", ""))})

        for ln in text.splitlines():
            if ln.lstrip().startswith("```"):
                in_fence2 = not in_fence2
                continue
            if in_fence2:
                continue
            m = re.match(r"^##\s+(AST-\d{3})\b", ln.strip())
            if m:
                flush()
                cur, multi = {"id": m.group(1)}, ""
                continue
            if not cur:
                continue
            fm = re.match(r"^([A-Za-z][A-Za-z \-]*):(.*)$", ln.strip())
            if fm and not ln.startswith((" ", "\t")):
                multi = fm.group(1).strip().lower()
                val = fm.group(2).strip().strip("` ")
                cur[multi] = val
            elif multi and ln.strip():
                cur[multi] = (cur.get(multi, "") + " "
                              + ln.strip()).strip()
        flush()

    reg_ids = {r["id"] for r in reg_rows}
    for aid, fname in sorted(cited_assets.items()):
        if aid not in reg_ids:
            fails.append(f"{fname} {aid} asset-orphan (§C/§D cites an image "
                         "asset with no block in wireframes/_asset-registry.md)")
    for r in reg_rows:
        if r["id"] not in cited_assets and "app-wide" not in r["placed"].lower():
            fails.append(f"wireframes/_asset-registry.md {r['id']} "
                         "asset-missing-row (block is cited by no domain body "
                         "and is not `app-wide`)")
        if r["aspect"] not in allowed:
            fails.append(f"wireframes/_asset-registry.md {r['id']} "
                         f"asset-aspect-invalid ({r['aspect'] or '∅'} ∉ "
                         f"{' · '.join(sorted(allowed))})")
        if not r["alt"] or r["alt"] == "[..]":
            fails.append(f"wireframes/_asset-registry.md {r['id']} asset-no-alt "
                         "(row carries neither alt text nor `decorative`)")
        if not r["prompt"] or r["prompt"] == "[..]":
            fails.append(f"wireframes/_asset-registry.md {r['id']} "
                         "asset-no-prompt (row has no produce-ready prompt — "
                         "see the prompt-authoring anatomy)")
        elif not style_lock:
            fails.append(f"wireframes/_asset-registry.md {r['id']} "
                         "asset-style-drift (Design_Direction.md §5 carries no "
                         "Style lock block — declare the 3–5 literal style "
                         "lines there, then open the prompt with them)")
        elif style_lock not in re.sub(r"\s+", " ", r["prompt"]):
            fails.append(f"wireframes/_asset-registry.md {r['id']} "
                         "asset-style-drift (prompt does not carry the "
                         "Design_Direction.md §5 Style lock block verbatim — "
                         "the block opens every prompt)")
        if r["prompt"] and r["prompt"] != "[..]":
            prompt_hex = set(PROMPT_HEX.findall(r["prompt"]))
            if not prompt_hex:
                fails.append(f"wireframes/_asset-registry.md {r['id']} "
                             "asset-prompt-no-background (prompt states no "
                             "background colour — write the concrete #hex "
                             "the DD §5 palette declares)")
            bad_neg = INLINE_NEGATIVE.search(r["prompt"])
            if bad_neg:
                fails.append(f"wireframes/_asset-registry.md {r['id']} "
                             f"asset-inline-negative ({bad_neg.group(0)!r} in "
                             "the prompt — exclusions belong in the `negative` "
                             "field; the prompt stays all-affirmative)")
            for uw in UI_WORD.finditer(r["prompt"]):
                tail = r["prompt"][uw.end():uw.end() + 40]
                if not UI_BOUND.search(tail):
                    fails.append(f"wireframes/_asset-registry.md {r['id']} "
                                 f"asset-ui-leak ({uw.group(0)!r} names UI "
                                 "in the prompt — bind it to a textless "
                                 "shape or drop the word)")
                    break
        blend = r.get("blend", "").strip()
        if not BLEND.match(blend):
            fails.append(f"wireframes/_asset-registry.md {r['id']} "
                         "asset-no-blend (blend must be `edge-to-edge` or "
                         "`tone-match #hex` — background blend is a "
                         "pre-decision)")
        elif blend.startswith("tone-match") and blend.split()[-1] not in DD_HEX:
            fails.append(f"wireframes/_asset-registry.md {r['id']} "
                         f"asset-blend-drift (tone-match {blend.split()[-1]} "
                         "is not a Design_Direction.md §5 tone — the app "
                         "background is immutable, an image never drags it)")
        if not r["negative"] or r["negative"] == "[..]":
            fails.append(f"wireframes/_asset-registry.md {r['id']} "
                         "asset-no-negative (row has no negative prompt — "
                         "exclusions must be isolated in the `negative` column, "
                         "never inline in `prompt`)")
        if "§5" not in r["style"]:
            fails.append(f"wireframes/_asset-registry.md {r['id']} "
                         "asset-no-style-source (row does not cite "
                         "Design_Direction.md §5 imagery)")
        if not r.get("placement"):
            fails.append(f"wireframes/_asset-registry.md {r['id']} "
                         "asset-no-placement (block has no placement math — "
                         "cover-crop or aspect-lock with file dimensions)")
        else:
            placement = r["placement"].strip()
            kind_m = re.match(r"^(cover-crop|aspect-lock)\b", placement)
            dims = [tuple(int(n) for n in pair)
                    for pair in re.findall(r"(\d+)\s*×\s*(\d+)", placement)]
            aspect = r["aspect"]
            dims_m = re.fullmatch(r"(\d+):(\d+)", aspect)
            ratio = (int(dims_m.group(2)) / int(dims_m.group(1))
                     if dims_m else 0)  # slot_h = slot_w × ratio
            variants = r.get("variants", "")
            factor = 2 if ("@2x" in variants and "@3x" not in variants) else 3

            def mismatch(why: str) -> None:
                fails.append(f"wireframes/_asset-registry.md {r['id']} "
                             f"asset-placement-mismatch ({why})")

            if not kind_m or len(dims) < 2 or not ratio:
                mismatch("placement must be `cover-crop <file W>×<file H> → "
                         "<slot W>×<slot H>` or `aspect-lock <slot W>×<slot H>, "
                         "file <file W>×<file H>` — measure the file first")
            elif kind_m.group(1) == "aspect-lock":
                (slot_w, slot_h), (file_w, file_h) = dims[0], dims[1]
                if abs(slot_h - slot_w * ratio) > 0.02 * slot_w * ratio:
                    mismatch(f"slot {slot_w}×{slot_h} is not {aspect} "
                             f"(slot_h = slot_w × {aspect} = "
                             f"{round(slot_w * ratio)})")
                if abs(file_h - file_w * ratio) > 0.02 * file_w * ratio:
                    mismatch(f"file {file_w}×{file_h} is not {aspect}")
                elif file_w < slot_w * factor:
                    fails.append(
                        f"wireframes/_asset-registry.md {r['id']} "
                        f"asset-under-resolution (file {file_w}×{file_h} < "
                        f"{factor}× slot {slot_w} — content slots ship at "
                        f"@{factor}x)")
            else:
                (file_w, file_h), (slot_w, slot_h) = dims[0], dims[1]
                scale = slot_h / file_h if file_h else 0
                if file_w * scale < slot_w * 0.98:
                    mismatch(f"cover-crop {file_w}×{file_h} scaled to "
                             f"{slot_h:.0f}pt covers {file_w * scale:.0f}pt "
                             f"< slot {slot_w}pt — it leaves bands")

    # --- FS image carriers (`source: produced`) must be briefed ---------------
    # A §3 `imagery:` sub-line with `source: produced` (the strict default when
    # `source` is absent) declares an image asset the project must create; Stage
    # 5 must mint its AST-XXX row. Without this the carrier silently produces no
    # brief and no prompt — the gate's former blind spot. `source: in-app`
    # visuals are composed from live data and need no asset.
    CARRIER_ROLE = re.compile(r"role:\s*`?([a-z][a-z-]*)", re.I)
    CARRIER_SRC = re.compile(r"source:\s*`?([a-z][a-z-]*)", re.I)
    if fs_dir.is_dir():
        for f in sorted(fs_dir.glob("FS-*.md")):
            m = FS_FILE.match(f.name)
            if not m:
                continue
            fsid = f"FS-{m.group(1)}"
            try:
                fs_lines = f.read_text(encoding="utf-8").splitlines()
            except OSError:
                continue
            for ln in fs_lines:
                if "imagery:" not in ln:
                    continue
                role_m = CARRIER_ROLE.search(ln)
                src_m = CARRIER_SRC.search(ln)
                role = role_m.group(1).lower() if role_m else ""
                source = src_m.group(1).lower() if src_m else "produced"
                if source != "produced":
                    continue
                briefed = any(r["screen"] == fsid and r["role"] == role
                              for r in reg_rows)
                if not briefed:
                    fails.append(
                        f"{f.name} {fsid} asset-carrier-unbriefed (§3 imagery "
                        f"role={role or '∅'} source=produced has no AST-XXX row "
                        "in wireframes/_asset-registry.md — mint the brief at "
                        "Stage 5)")

    # --- every onboarding screen draws a hero slot citing its AST-XXX --------
    # (scoped by **Screen**: `WF-XXX` marker; marker-less files scope whole).
    ob_ids = {r["id"] for r in rows if "onboard" in (r["name"] or "").lower()}
    if ob_ids:
        hero_scope: dict[str, str] = {}
        for path in domain_files:
            try:
                dtext = path.read_text(encoding="utf-8")
            except OSError:
                continue
            marks = list(SCREEN_MARKER.finditer(dtext))
            if marks:
                for i, m in enumerate(marks):
                    end = marks[i + 1].start() if i + 1 < len(marks) else len(dtext)
                    hero_scope[m.group(1)] = dtext[m.start():end]
            else:
                for wid in WF.findall(dtext):
                    hero_scope.setdefault(wid, dtext)
        for wid in sorted(ob_ids):
            if not re.search(r"\bAST-\d{3}\b", hero_scope.get(wid, "")):
                fails.append(f"Wireframes.md {wid} onboarding-hero-missing (no AST-XXX hero slot in this screen's scope — every onboarding screen carries a hero image brief, see references/_onboarding.md §2 Rule 2)")
    # --- visual-research cites resolve to manifest keeps ----------------------
    # Presence-conditional: domain bodies without cites skip both checks.
    for path in domain_files:
        try:
            dtext = path.read_text(encoding="utf-8")
        except OSError:
            continue
        for cite in sorted(set(VISREF.findall(dtext))):
            clean = cite.rstrip("`.,;)\"'")
            batch = clean.split("visual-research/", 1)[1].split("/")[0]
            if not (spec / "references" / "visual-research" / batch / "SELECTION.md").exists():
                fails.append(f"{path.name} visual-ref-no-manifest ({clean} cited but references/visual-research/{batch}/SELECTION.md is missing — see references/_visual-research.md §3)")
            elif not (spec / "references" / clean).exists():
                fails.append(f"{path.name} visual-ref-dangling ({clean} cited but absent under references/ — every visual cite resolves or it is invention)")
    # --- Stage-5 back-fill must have landed in FS §1 -----------------------------
    # (written by allocation; deferred screens expect none. §1 is located the
    # same way the handoff gate locates numbered sections.)
    if fs_dir.is_dir():
        for f in sorted(fs_dir.glob("FS-*.md")):
            m = FS_FILE.match(f.name)
            if not m:
                continue
            fsid = f"FS-{m.group(1)}"
            if fsid in deferred:
                continue
            try:
                body = section1_body(f.read_text(encoding="utf-8"))
            except OSError:
                continue
            for wid in sorted({w for w, fsids in
                               ((r["id"], r["fs"]) for r in rows)
                               if fsid in fsids}):
                if wid not in body:
                    fails.append(f"{f.name} {fsid} missing-wf-backfill ({wid} "
                                 "not cited in §1 — the Stage-5 back-fill "
                                 "never landed)")

    # --- the gate must have run: its own record is the only proof ------------
    # (Protocol: `project-docs-workflow` §State writes. The shared contract —
    # state shape, record hinge, issued run-id — lives in `_gate_state.py`.)
    fails.extend(record_failures(spec, 5, "validate_wireframe.py",
                                 content_clean=not fails))

    return report()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(Path(args[0] if args else "."), "--allow-backfill" in sys.argv))
