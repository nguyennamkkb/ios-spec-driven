#!/usr/bin/env python3
"""Stage 3 -> Stage 4 handoff gate.

Blocks Step 5 when a Feature Screen file silently breaks the Stage-3 handoff, or
when a number the direction states about itself does not hold up.

Run:   python3 scripts/validate_handoff.py <spec-dir>
Exit:  0 clean · 1 failures, printed as "<file> <FS-id> <check>"
       A spec whose feature-screens/ yields no screen heading is a failure, never
       a pass — an empty set is not evidence.
Phase: run after Stage 4, before Stage 5. Once Stage 5 back-fills `WF-XXX` into
       FS §1 the forward-read check no longer applies — pass --allow-backfill.

Not checked: geometric constants. The baseline ergonomics numbers belong to the
command skill's QC checklist, and 350pt on a 390pt device with 20pt margins is a
legitimate derivation — a gate that fires on those would be ignored, and an
ignored gate is worse than none.

Checked because a run cannot fake it: a contrast ratio is stated next to both its
hex and its surface, so it can be recomputed. A direction that names its own
numbers is the one place a gate can hold it to them.
"""

import json
import re
import sys
from pathlib import Path

HEX = re.compile(r"#[0-9A-Fa-f]{6}")
# An EI thesis that names one screen is that screen's, not a reusable category.
RANGE = re.compile(r"UC-\d{3}\s*(?:to|–|—|-|~)\s*UC-\d{3}", re.I)
EI = re.compile(r"\bEI-\d{3}\b")
UC = re.compile(r"\bUC-\d{3}\b")
FORWARD = re.compile(r"\bWF-\d{3}\b|\bFR-\d{3}\b|wireframes/")
VISREF = re.compile(r"visual-research/[A-Za-z0-9_.\-/]+")
F = re.compile(r"\bF-\d{3}\b")
FSS = re.compile(r"\bFS-\d{3}\b")
PUSH_WORD = re.compile(r"\bpush(?:ed|es)?\b(?!\s+notifications?\b)", re.I)
OTHER_ENTRY = re.compile(
    r"deeplinks?|deep[-\s]links?|universal\s+links?|tab\s*bars?|tabbars?|"
    r"tabviews?|\btabs?\b|notifications?|widgets?|shortcuts?|\bqr\b|"
    r"spotlight|siri|schemes?", re.I)
OVERLAY_KIND = re.compile(
    r"\b(sheets?|modals?|dialogs?|popovers?|alerts?|tooltips?|accordions?)\b",
    re.I)

NECESSITY = re.compile(r"Necessity.{0,30}?\b(distinct-goal|focus-task|distinct-object|entry-point|persistent-state|decision-complexity|top-level-area)\b", re.I)
ACCEPT = re.compile(r"^\s*\d+\.\s+Given\b", re.M)
NO_TABBAR = re.compile(r"không tab bar|no tab bar|không có tab bar", re.I)
CLASSES = ("IMMEDIATE", "CONTEXTUAL", "PROGRESSIVE", "SECONDARY", "RARE")
CLASS_TOKEN = re.compile(r"^`?(" + "|".join(CLASSES) + r")`?$")
VALUE_WORD = re.compile(r"\bvalue|task|grant|payoff|comprehension|decision|conver|evidence|motive|retention\b", re.I)
PROOF_TOKEN = re.compile(r"preview|testimonial|social proof|live demo|interactive demo", re.I)
# §2..§9 — the sections a screen file is made of, in order.
SECTIONS = [(f"## §{n}", f"## §{n + 1}") for n in range(2, 10)]
# The template writes `# Feature Screen — `FS-XXX` [Name]`; runs also emit the
# bare `# FS-001`. Accept both, or the gate silently inspects nothing.
HEAD = re.compile(r"^#{1,2}\s*(?:Feature Screen\s*[—–-]\s*)?`?(FS-\d{3})`?", re.M)

# FS §6 canonical vocabulary (source: skills/project-docs-feature-screens/references/Feature_Screen.md §6).
# WF uses 7 terms; the bridge is the State Crosswalk (Feature_Screen.md §6.1).
FS_STATES = (
    ("loading", re.compile(r"\bloading\b", re.I)),
    ("content", re.compile(r"\bcontent\b", re.I)),
    ("empty", re.compile(r"\bempty\b", re.I)),
    ("error", re.compile(r"\berror\b", re.I)),
    ("offline", re.compile(r"\boffline\b", re.I)),
    ("permission-denied", re.compile(r"\bpermission-denied\b", re.I)),
)

# `stiffness`/`damping` are unambiguous motion parameters. A bare `500ms` is not:
# an acceptance criterion may budget latency ("success state in <500ms"), which is
# a performance number, not a motion curve. Flag ms only beside motion vocabulary.
MOTION_PARAM = re.compile(r"stiffness|damping", re.I)
MS = re.compile(r"\b\d{2,3}ms\b")
MOTION_WORD = re.compile(r"spring|ease|curve|animation|transition|duration|fade|motion", re.I)
# `15.9:1 on \`#FFFFFF\`` or `15.2:1 on \`paper-bg\` light` — the surface may be a
# hex or a token name, and a run that names a token must not thereby dodge the
# check. Both forms are resolved to a hex before recomputing.
RATIO = re.compile(
    r"(\d{1,2}[.,]\d)\s*:\s*1[^\n#]{0,16}?(#[0-9A-Fa-f]{6}|`[a-z][\w-]*`)\s*(light|dark)?",
    re.I)
NONTEXT_LABEL = re.compile(
    r"\b(icons?|controls?|focus|indicators?|inputs?|borders?|buttons?|"
    r"components?|graphical|non-?text)\b", re.I)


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

def check_fs_state_vocab(text: str) -> list[str]:
    """The FS master index must name all 6 canonical §6 states.
    Step 1: slice the §6 body with the existing section() helper (no new
    slicer). Step 2: fall back to the whole text when no §6 heading exists.
    Step 3: absent terms yield one fs-state-vocab failure naming the FS/WF
    split and the crosswalk location. Step 4: [] when complete."""
    body = section(text, "## §6", "## §7")
    scope = body if body.strip() else text
    absent = [name for name, pat in FS_STATES if not pat.search(scope)]
    if absent:
        return [f"fs-state-vocab {', '.join(absent)} (the FS master index "
                "names no canonical §6 term for these — FS uses 6 terms "
                "loading/content/empty/error/offline/permission-denied, WF "
                "uses 7; the bridge is the State Crosswalk at "
                "Feature_Screen.md §6.1)"]
    return []


def motion_leaks(body: str):
    for line in body.splitlines():
        m = MOTION_PARAM.search(line)
        if m:
            yield m.group(0)
        elif MS.search(line) and MOTION_WORD.search(line):
            yield MS.search(line).group(0)


def _lum(colour: str) -> float:
    c = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a: str, b: str) -> float:
    la, lb = _lum(a), _lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def surface_map(dd: str) -> dict:
    """Token name → {light, dark} hex, from the direction's own token table.

    `| `background` (`paper-bg`) | #FFFCF5 | #171512 | — |` maps both names. A ratio
    stated against a token is checkable exactly as far as one stated against a hex.
    """
    out: dict[str, dict[str, str]] = {}
    for row in dd.splitlines():
        if not row.startswith("|"):
            continue
        cells = row.split("|")
        hexes = HEX.findall(row)
        if len(cells) < 2 or len(hexes) < 2:
            continue
        for name in re.findall(r"`([a-z][\w-]*)`", cells[1]):
            out.setdefault(name.lower(), {"light": hexes[0], "dark": hexes[1]})
    return out


def contrast_fails(dd: str):
    """Every stated ratio must match a hex named on its own line. Rows labelled
    as UI components or graphical objects must additionally claim ≥3:1
    (SC 1.4.11 non-text floor).

    Only rows carrying both a ratio and a foreground hex are checked: a ratio with
    no surface beside it cannot be recomputed, and guessing which surface was meant
    would invent the defect rather than find it.
    """
    tokens = surface_map(dd)
    for row in dd.splitlines():
        if not row.startswith("|"):
            continue
        hexes = HEX.findall(row)
        if not hexes:
            continue
        for claim, raw_surface, mode in RATIO.findall(row):
            if raw_surface.startswith("#"):
                surface = raw_surface
            else:
                pair = tokens.get(raw_surface.strip("`").lower())
                surface = pair.get((mode or "light").lower()) if pair else None
            if not surface:
                continue
            want = float(claim.replace(",", "."))
            # SC 1.4.11 floor (U3): a row labelled as a UI component or
            # graphical object must claim ≥3:1. Text rows keep the old
            # honesty-only behavior — a low text claim is judged solely by
            # whether it recomputes, never by a floor.
            if want < 3.0 and NONTEXT_LABEL.search(row):
                yield (f"nontext-contrast {want:.1f}:1 below 3:1 floor "
                       "(SC 1.4.11 non-text: icons, controls, borders)")
            # The surface itself is not a candidate: a foreground colour must sit on
            # this row too, or the claim cannot be recomputed and is skipped.
            candidates = [h for h in hexes if h.lower() != surface.lower()]
            if not candidates:
                continue
            if all(abs(contrast(h, surface) - want) > 0.2 for h in candidates):
                got = ", ".join(f"{contrast(h, surface):.2f}" for h in candidates)
                yield f"contrast-claim {want:.1f}:1 on {surface} (recomputed: {got})"


def _signature(item: str) -> str:
    """The stable opening of a checklist item — long enough to be unique, short
    enough to survive the `{{IDE_CONFIG_DIR}}` substitution a run writes into it."""
    return re.split(r"`|\{\{| — | \(", item)[0].strip()[:60]


CHECKLIST_ITEM = re.compile(r"^- \[[ x]\] \*\*\[REQUIRED\]\*\* (.+)$", re.M)


def required_items(text: str):
    return [m.strip() for m in CHECKLIST_ITEM.findall(text)]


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

    dd = read("Design_Direction.md")

    # An EI must be defined in the §2 EI Annex and resolve to a VD somewhere. Every
    # row naming an EI is collected, because the First Glance Preservation table
    # also names them: keeping only the last match let that later table erase the
    # annex row and reported all six EIs as unrealized.
    ei_rows: dict[str, list[str]] = {}
    for row in dd.splitlines():
        for ei in re.findall(r"`(EI-\d{3})`", row):
            ei_rows.setdefault(ei, []).append(row)
    ei_with_vd = {ei for ei, rows in ei_rows.items()
                  if any(re.search(r"VD-\d{3}", r) for r in rows)}
    stage3_bans_tabbar = bool(NO_TABBAR.search(dd))

    fails = list(contrast_fails(dd))
    found = list(screens(spec / "feature-screens"))
    if not found:
        # Teach at the point of failure: name the layout, and say which mistake it is.
        # Report the direction-level findings too — they do not depend on screens,
        # and swallowing them here hid seven fabricated ratios.
        inline = re.findall(r"^#{1,2}\s*Feature Screen\s*[—–-]\s*`?(FS-\d{3})`?",
                            read("Feature_Screen.md"), re.M)
        if inline:
            fails.append(f"monolithic Feature_Screen.md ({len(inline)} screen headings inline: "
                         f"{', '.join(inline[:3])}…) — the master index is an index; each screen "
                         "is its own file under feature-screens/FS-NNN-[slug].md")
        else:
            fails.append(f"no screens found under {spec / 'feature-screens'} — refusing to report a pass")
            fails.append("expected layout: Feature_Screen.md (master index) "
                         "+ feature-screens/FS-NNN-[slug].md (one file per screen)")
        for line in fails:
            print(line)
        print(f"\n{len(fails)} failure(s)")
        return 1
    # Step 4 mints F-XXX in feature-screens/_function-map.md, frozen after. A
    # missing map, or a function no screen claims, fails here — like the master
    # index, the map is located by name by Stage 5, so a missing one breaks it
    # silently. Placeholder rows (F-XXX, no digits) never match F-\d{3} and are
    # out of scope by construction.
    fmap = spec / "feature-screens" / "_function-map.md"
    f_ids: set[str] = set()
    f_prio: dict[str, str] = {}
    if not fmap.exists():
        fails.append("no-function-map (feature-screens/_function-map.md is missing — "
                     "Step 4 mints F-XXX there, frozen after)")
    else:
        for line in fmap.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|") or "example" in line.lower():
                continue
            ids = F.findall(line)
            if not ids:
                continue
            f_ids.update(ids)
            m_prio = re.search(r"\bP([0-3])\b", line)
            if m_prio:
                for fid in ids:
                    f_prio.setdefault(fid, "P" + m_prio.group(1))
            if not re.search(r"\bFS-\d{3}\b", line):
                for fid in ids:
                    fails.append(f"orphan-function {fid} (no screen claims it — "
                                 "the Screen column is empty in _function-map.md)")


    for f, sid, body in found:
        def fail(check: str) -> None:
            fails.append(f"{f.name} {sid} {check}")

        if not EI.search(body):
            fail("no-EI-trace (Stage 4 must cite >=1 EI-XXX from Design_Direction §2)")
        missing = [f"§{n}" for n in range(1, 11)
                   if not re.search(rf"^##\s*§?{n}\.", body, re.M)]
        if missing:
            fail(f"missing-sections {' '.join(missing)} (the template defines §1–§10; "
                 "a section the gate cannot find is a section it cannot check)")
        for ei in sorted(set(EI.findall(body))):
            if ei not in ei_rows:
                fail(f"EI-undefined {ei} (not in Design_Direction §2 EI Annex)")
            elif ei not in ei_with_vd:
                fail(f"EI-without-VD {ei} (annex row names no VD)")

        if not NECESSITY.search(body):
            fail("missing-necessity (every FS states one Necessity: distinct-goal, "
                 "focus-task, distinct-object, entry-point, persistent-state, "
                 "decision-complexity, or top-level-area)")

        # §5 holds the action contract; each action row cites exactly one F-XXX
        # from the function map, or it is unmapped work.
        s5 = section(body, "## §5", "## §6")
        action_rows = [row for row in s5.splitlines()
                       if row.startswith("|")
                       and not ("Action" in row and "Trigger" in row)
                       and not set(row) <= set("|- ")]
        for row in action_rows:
            cited = F.findall(row)
            if len(cited) != 1 or cited[0] not in f_ids:
                fail(f"unmapped-function-action '{row.strip()[:48]}' (§5 actions cite "
                     "exactly one F-XXX from feature-screens/_function-map.md)")

        # U4 screen-inflation: a modal/sheet/dialog/state masquerading as a
        # screen fails ONLY on the conjunction of three individually-weak
        # signals — few actions, push-only entry from another screen, and an
        # overlay kind declared in the entry — so a legitimate one-action
        # detail screen never trips it. The kind is read from §2 only:
        # §7/§9 prose or §1 group names mentioning dialogs are incidental.
        s2 = section(body, "## §2", "## §3")
        parents = [i for i in FSS.findall(s2) if i != sid]
        kind = OVERLAY_KIND.search(s2)
        if (len(action_rows) <= 1 and parents and PUSH_WORD.search(s2)
                and not OTHER_ENTRY.search(s2) and kind):
            fail(f"screen-inflation (≤1 §5 action, entry only by push from "
                 f"{parents[0]}, declares '{kind.group(0).lower()}' — model as "
                 "a UI State of the parent screen, not a separate FS-XXX)")

        for name in motion_leaks(body):
            fail(f"token-leak motion-param ({name})")
        hex_hit = HEX.search(body)
        if hex_hit:
            fail(f"token-leak hex-colour ({hex_hit.group(0)})")

        s8 = section(body, "## §8", "## §9")
        # §8 holds two tables — the visibility matrix and the Counter Hypothesis.
        # Parse only the matrix, or the counter-hypothesis rows read as classes.
        matrix = s8.split("Counter Hypothesis")[0]
        rows = [r for r in matrix.splitlines() if r.startswith("|") and "Visibility" not in r
                and not set(r) <= set("|- ")]
        cells = [[c.strip().strip("`") for c in r.strip("|").split("|")] for r in rows]
        if len(rows) < 2:
            fail(f"visibility-matrix-x{len(rows)} (one row per element; one packed row is not a matrix)")
        else:
            for c in cells:
                if len(c) < 2 or not CLASS_TOKEN.match(c[1]):
                    fail(f"visibility-cell '{c[1][:28] if len(c) > 1 else ''}' "
                         "(the Visibility cell holds exactly one class token)")
        imm = sum(1 for c in cells if len(c) > 1 and c[1] == "IMMEDIATE")
        if imm > 1:
            fail(f"immediate-x{imm} (at most one IMMEDIATE per screen)")
        if "counter hypothesis" not in s8.lower():
            fail("no-counter-hypothesis (§8 must record one — contract rule 16)")
        s3 = section(body, "## §3", "## §4")
        s1 = section(body, "## §1", "## §2")
        s4 = section(body, "## §4", "## §5")
        s5 = section(body, "## §5", "## §6")
        s9 = section(body, "## §9", "## §10")
        m_nec = NECESSITY.search(s1)
        entry_point = bool(m_nec) and m_nec.group(1).lower() == "entry-point"
        no_input = "n/a" in s4.lower()
        auto_advance = bool(re.search(r"process start|auto-advanc|system dismiss|no user action", s5, re.I))
        s5rows = [r for r in s5.splitlines() if r.startswith("|") and not set(r) <= set("|- :")]
        commodity_gate = entry_point and max(0, len(s5rows) - 1) <= 1 and auto_advance
        # Rationale must name value, never taste — lenient: a real reason is
        # rarely under five words unless it names the value outright.
        for c in cells:
            rationale = c[2] if len(c) > 2 else ""
            words = re.findall(r"[A-Za-z']+", rationale)
            if len(words) < 5 and not VALUE_WORD.search(rationale):
                fail(f"rationale-thin '{rationale[:40]}' (name the user value or task "
                     "evidence the classification serves — never taste or a bare assertion)")
                break
        # Narrative screens (entry-point, no inputs, user-advance) persuade: a
        # narrative with nothing to prove is decoration. Sub-second
        # auto-advance gates are exempt — their contract is routing, not proof.
        if entry_point and no_input and not auto_advance:
            if not PROOF_TOKEN.search(s3 + s8):
                fail("narrative-without-proof (§4 n/a + entry-point means this screen "
                     "persuades: §8 needs one value-proof row — preview/testimonial/count "
                     "+ why it is evidence, not decoration)")
        # Onboarding inputs must declare the personalization contract: what is
        # required, what the default is, where the answer pays off, and what
        # skipping does. Scoped to onboarding files only — settings/edit
        # screens answer a different question.
        s4rows = [r for r in s4.splitlines() if r.startswith("|") and not set(r) <= set("|- :")]
        if ("onboarding" in f.name.lower() or "onboard" in s1.lower()) and len(s4rows) >= 2 and not no_input:
            if "default" not in s4.lower():
                fail("personalization-without-default (§4 onboarding inputs must state "
                     "Required? + its default)")
            if "skip" not in (s5 + s9).lower() and "default" not in (s5 + s9).lower():
                fail("personalization-without-skip (§5/§9 must state skip behavior + "
                     "skip defaults)")
        if "onboarding" in f.name.lower() or "onboard" in s1.lower():
            if not re.search(r"role:\s*`?(evidence|illustration)\b", s3, re.I):
                fail("onboarding-hero-missing (§3 carries no hero `imagery:` sub-line with role evidence/illustration — every onboarding screen proves its value moment with a hero image, see references/_onboarding.md §2 Rule 2)")
            if not [c for c in F.findall(matrix) if f_prio.get(c, "") in ("P0", "P1")]:
                fail("onboarding-value-proof (§8 value-proof names no P0/P1 F-XXX from the frozen function map — every onboarding screen proves one high-value function, see references/_onboarding.md §2 Rule 3)")
        for cite in sorted(set(VISREF.findall(body))):
            clean = cite.rstrip("`.,;)\"'")
            batch = clean.split("visual-research/", 1)[1].split("/")[0]
            if not (spec / "references" / "visual-research" / batch / "SELECTION.md").exists():
                fail(f"visual-ref-no-manifest ({clean} cited but references/visual-research/{batch}/SELECTION.md is missing — see references/_visual-research.md §3)")
            elif not (spec / "references" / clean).exists():
                fail(f"visual-ref-dangling ({clean} cited but absent under references/ — every visual cite resolves or it is invention)")

        # §3 items are the composition contract; half a contract is not one.
        # Commodity entry gates (≤1 action, auto-advance) may use a single gate
        # section — the triple-exception essay is not a better contract.
        s3 = section(body, "## §3", "## §4")
        items = re.split(r"(?m)^\s*\d+\.\s", s3)[1:]
        bad = [i + 1 for i, it in enumerate(items)
               if "touch target" not in it.lower() or "safe-area" not in it.lower()]
        if items and bad and not (commodity_gate and len(items) <= 1):
            fail(f"section3-incomplete (item(s) {', '.join(map(str, bad))} lack touch target / "
                 "safe-area notes)")

        if not allow_backfill:
            forward = FORWARD.search(body)
            if forward:
                fail(f"forward-read {forward.group(0)} (two-phase trace forbids it — "
                     "if Stage 5 back-filled this into §1, re-run with --allow-backfill)")

        # The override must be declared in the screen's own content — the checklist
        # item that merely *mentions* `PDR-` must not satisfy it, or every screen
        # passes a check meant to catch exactly one thing.
        pre = body[:body.find("## §10")] if "## §10" in body else body
        if stage3_bans_tabbar and re.search(r"tab bar", pre, re.I) and "PDR-" not in pre:
            fail("nav-override-without-PDR (Stage 3 bans tab bar; PRD §7.2 wins until a PDR- lands)")

        n = len(ACCEPT.findall(section(body, "## §9", "## §10")))
        if not 3 <= n <= 6:
            fail(f"acceptance-x{n} (bound 3-6)")

    # An onboarding set is a first-run argument, not one screen: presence of
    # any onboarding screen obliges ≥6 (concept-approved no-entry sets hold
    # zero, never one — see references/_onboarding.md §2 Rule 1).
    ob = [(ob_f, ob_sid) for ob_f, ob_sid, ob_body in found
          if "onboarding" in ob_f.name.lower()
          or "onboard" in section(ob_body, "## §1", "## §2").lower()]
    if ob and len(ob) < 6:
        fails.append(f"onboarding-min-6 ({len(ob)} onboarding screen(s) — a set with onboarding holds ≥6 distinctly named screens, see references/_onboarding.md §2 Rule 1)")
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
        fails.append("visual-research-missing (no references/visual-research batch with SELECTION.md + ≥1 keep image — the Stage-3 visual hook always runs, see references/_visual-research.md fence 6)")

    # --- visual structure: cards + grouping + informs (3-batch upgrade) ----
    # Append-only: the presence check above is untouched. Guarded by vr_ok so
    # the zero-batch case keeps its single existing failure line (blueprint
    # §3.3 run_visual_structure_checks step 2 still covers direct calls).
    if vr_ok:
        fails.extend(run_visual_structure_checks(spec))

    # A section copied verbatim across screens is boilerplate by construction: a
    # splash screen and a paywall can never share their fields, actions or
    # acceptance. This is the inverse of the per-screen test the template states —
    # if the line would not change when the screen does, it is not a contract.
    copies: dict[tuple[str, str], list[str]] = {}
    for _, sid, body in found:
        for start, end in SECTIONS:
            block = re.sub(r"\b(?:FS|UC|EI|WF|FR|TF|SF|VD|GF)-\d+\b", "ID",
                           section(body, start, end)).strip()
            if block:
                copies.setdefault((start, block), []).append(sid)
    for (start, _), sids in copies.items():
        if len(sids) >= 3:
            fails.append(f"spec-wide {start[3:]} identical across {len(sids)} screens "
                         f"({', '.join(sids[:3])}…) — write it per screen")

    # An EI cited by half the screens is a category, not an anchor — which is what a
    # screen-specific thesis reused everywhere looks like.
    if len(found) >= 4:
        cites: dict[str, int] = {}
        for _, _, body in found:
            for ei in set(EI.findall(body)):
                cites[ei] = cites.get(ei, 0) + 1
        for ei, n in sorted(cites.items()):
            if n * 2 > len(found):
                fails.append(f"ei-overloaded {ei} cited by {n}/{len(found)} screens "
                             "(a perceptual rule may recur; a screen-specific thesis reused may not)")

    # Every UC in Product Truth must reach a screen — a dropped UC is invisible
    prd = read("PRD.md")
    m5 = re.search(r"^##\s*5\.", prd, re.M)
    m6 = re.search(r"^##\s*6\.", prd, re.M)
    if m5 and m6:
        truth = prd[m5.start():m6.start()]
        declared = set(UC.findall(truth))
        covered = set().union(*[set(UC.findall(b)) for _, _, b in found]) if found else set()
        for uc in sorted(declared - covered):
            fails.append(f"PRD §5 {uc} unreachable (no Feature Screen cites it)")
        # A range states that IDs exist without naming them: no stage can trace to the
        # middle ones, and this gate can only see the two endpoints.
        for hit in RANGE.findall(truth):
            fails.append(f"prd-uc-range '{hit}' (list every UC by ID — a range hides the middle ones)")

    # FS-NNN is the screen's position in the PRD §8 inventory, so every §8 screen is
    # either built or explicitly deferred. Two P0 screens once vanished here.
    m8 = re.search(r"^##\s*8\.", prd, re.M)
    m9 = re.search(r"^##\s*9\.", prd, re.M)
    if m8 and m9:
        nums = [int(l.split("|")[1]) for l in prd[m8.start():m9.start()].splitlines()
                if l.startswith("|") and len(l.split("|")) > 3 and l.split("|")[1].strip().isdigit()]
        built = {int(sid[3:]) for _, sid, _ in found}
        index_txt = read("Feature_Screen.md")
        for n in nums:
            if n in built:
                continue
            row = next((l for l in index_txt.splitlines() if re.search(rf"\bFS-0*{n}\b", l)), "")
            if "defer" not in row.lower():
                fails.append(f"PRD §8 #{n} has no FS-{n:03d} and is not recorded deferred "
                             "in Feature_Screen.md")

    # The Stage-4 master index is located by name by every downstream stage, so a
    # missing or partial one breaks Stage 5 silently.
    index = read("Feature_Screen.md")
    if not index:
        fails.append("no-master-index (Feature_Screen.md is missing — Stage 5 locates it by name)")
    else:
        unlisted = [sid for _, sid, _ in found if sid not in index]
        if unlisted:
            fails.append(f"index-missing-rows {' '.join(unlisted[:5])}"
                         f"{'…' if len(unlisted) > 5 else ''} (the index must list every FS)")
        for issue in check_fs_state_vocab(index):
            fails.append(issue)

    # A document's checklist must not drop a REQUIRED item its template defines.
    # The template ships inside its owning skill in every install layout.
    template = (Path(__file__).resolve().parents[1]
                / "skills" / "project-docs-feature-screens"
                / "references" / "Feature_Screen.md")
    if not template.exists():
        fails.append("template-not-found (Feature_Screen.md is missing under "
                     "skills/project-docs-feature-screens/references/ — the "
                     "gate is fail-closed: a missing template is not a pass)")
    else:
        wanted = [_signature(i) for i in required_items(template.read_text(encoding="utf-8"))]
        for f, sid, body in found:
            have = body[body.find("## §10"):] if "## §10" in body else body
            gone = [w for w in wanted if w and w not in have]
            if gone:
                fails.append(f"{f.name} {sid} checklist-item-missing '{gone[0]}' "
                             f"({len(gone)} template item(s) dropped)")

    # The gate must have run: its own record in the state file is the only proof.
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
                  if r.get("stage") == 4 and r.get("script") == "validate_handoff.py"]
        good = [r for r in staged
                if r.get("result") == "pass"
                and isinstance(r.get("engine"), str) and r["engine"].strip()
                and isinstance(r.get("run-id"), str) and r["run-id"].strip()]
        if not good:
            if staged:
                fails.append("record-incomplete (state.validator_runs has a "
                             "validate_handoff.py stage-4 record but no well-formed pass: "
                             "need result=pass + non-empty engine + non-empty run-id — "
                             "hand-written records without provenance do not count)")
            else:
                fails.append("gate-not-recorded (state.validator_runs has no stage-4 pass)")

    for line in fails:
        print(line)
    print(f"\n{len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(Path(args[0] if args else "."), "--allow-backfill" in sys.argv))
