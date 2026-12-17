#!/usr/bin/env python3
"""mobile-trace v1.13 — scan spec/, check ID traceability, write 00-registry.md and 00-matrix.md.

Python 3.8+ standard library only.

Commands:
  trace.py scan [--layer N] [--figma snapshot.json]
                                     scan, check, write registry + matrix (exit 1 on errors);
                                     --figma also verifies every claimed Figma node id exists
  trace.py gate <spec> [<spec> ...]  check that files/folders are approved
  trace.py ready                     go/no-go: is this spec complete enough to build? (exit 1 when not)
  trace.py next-id <TYPE>            next ID: F, SCR, FR, KPI, SCR-05.B, FL-02.E, FR-018.AC, PH-09.T ...
  trace.py context <ID>              related IDs (up/down) with file:line
  trace.py mark-stale                write status: stale into the frontmatter of drifted files

Common option: --spec <spec directory> (default ./spec)
"""
import argparse
import json
import os
import re
import sys
from collections import defaultdict
from datetime import date

# ---------------------------------------------------------------- constants

ID_PATTERN = (r"(?:MKT|KPI|PER|F|NFR|DD|TOK|CMP|SCR|FBK|TIP|WF-SCR|AST|FL|FR|DM|PH|CR)-\d{2,3}"
              r"(?:\.(?:B\d{2}|E\d{2}|T\d{2}|AC\d+|S-[a-z]+(?:-[a-z]+)*))?")
ID_RE = re.compile(r"\b" + ID_PATTERN + r"\b")
DEF_HEADING_RE = re.compile(r"^(#{1,6})\s+`?(" + ID_PATTERN + r")`?\s*·\s*(.+?)\s*$")
LOOSE_DEF_RE = re.compile(r"^(#{1,6})\s+`?(" + ID_PATTERN + r")`?(\s|$)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
FIELD_RE = re.compile(r"^([A-Z][A-Za-z-]*):\s*(.*?)\s*$")

LAYER = {
    "MKT": 1, "KPI": 1, "PER": 1, "F": 1, "NFR": 1,
    "DD": 2, "TOK": 2, "CMP": 2,
    "SCR": 3, "SCR.B": 3, "FBK": 3, "TIP": 3,
    "WF": 3, "WF.S": 3, "AST": 4,
    "FL": 5, "FL.E": 5,
    "FR": 6, "FR.AC": 6, "DM": 6,
    "PH": 7, "PH.T": 7,
    "CR": 0,
}

# Each element is an "at least one of" set; every element must hold (AND of ORs).
TRACE_RULES = {
    "KPI": [{"MKT"}],
    "PER": [{"MKT"}],
    "F": [{"MKT", "PER"}],
    "NFR": [{"F", "PER", "MKT"}],
    "DD": [{"PER", "NFR"}],
    "TOK": [{"DD"}],
    "CMP": [{"DD", "TOK"}],
    "SCR": [{"F", "NFR"}],
    "SCR.B": [{"F", "NFR"}],
    "FBK": [{"SCR", "SCR.B"}],
    "TIP": [{"SCR", "SCR.B"}],
    "WF": [{"SCR"}, {"DD"}],
    "AST": [{"SCR"}],
    "FL": [{"F"}],
    "FR": [{"SCR.B", "FL.E"}],
    "DM": [{"FR"}],
    "PH.T": [{"FR", "SCR", "DM", "TOK", "CMP", "NFR"}],
}

# Without market research (01-prd frontmatter `market: skipped`) there is no MKT to trace to.
TRACE_RULES_NO_MARKET = dict(TRACE_RULES, PER=[], F=[{"PER"}], NFR=[{"F", "PER"}])

KIND_TYPES = {
    "market": {"MKT", "KPI"},
    "prd": {"PER", "F", "NFR"},
    "dd": {"DD", "TOK"},
    "components": {"CMP"},
    "inventory": {"FBK", "TIP"},
    "wireframe": {"SCR", "SCR.B", "WF", "WF.S"},
    "assets": {"AST"},
    "flows": {"FL", "FL.E"},
    "fr": {"FR", "FR.AC"},
    "datamodel": {"DM"},
    "roadmap": {"PH", "PH.T"},
    "cr": {"CR"},
    "figmatodo": set(),
}

KIND_LAYER = {"market": 1, "prd": 1, "dd": 2, "components": 2, "inventory": 3, "wireframe": 3,
              "assets": 4, "flows": 5, "fr": 6, "datamodel": 6, "roadmap": 7, "cr": 0, "figmatodo": 0}
# Kinds without frontmatter: change requests and the Figma to-do list are running logs, not versioned layers.
NO_FRONTMATTER = {"cr", "figmatodo"}

REQUIRED_HEADINGS = {
    "market": ["1. Competitors", "2. Market insights", "3. Business model", "4. Business metrics",
               "Open questions", "Self-check", "Changelog"],
    "prd": ["1. Overview", "2. Target platforms", "3. Personas", "4. Features",
            "5. Non-functional requirements", "6. Release plan", "7. Out of scope",
            "8. Value vocabulary", "9. Success criteria", "Open questions", "Self-check", "Changelog"],
    "dd": ["1. Brand spirit", "2. Visual positioning", "3. Design principles",
           "4. Design tokens", "5. Motion and feedback", "6. Accessibility",
           "Open questions", "Self-check", "Changelog"],
    "inventory": ["Splash and onboarding", "Screen inventory", "F → SCR matrix",
                  "Features without screens", "Self-check", "Changelog"],
    "components": ["Components", "Self-check", "Changelog"],
    "wireframe": ["Goal", "Usage context", "Functional blocks", "Options", "Information grid",
                  "Content slots", "Interactions", "States", "Copy", "Delight moments", "Edge cases",
                  "Adaptivity", "Figma index", "Direction check", "Self-check", "Changelog"],
    "flows": ["1. Entry points", "2. Navigation structure", "3. Flows", "4. Overall map",
              "Self-check", "Changelog"],
    "fr": ["Requirements", "Logic diagram", "Self-check", "Changelog"],
    "datamodel": ["Entities", "Diagram", "Storage", "Self-check", "Changelog"],
    "roadmap": ["1. Overview", "2. Dependency graph", "3. Phases", "4. Risks",
                "Self-check", "Changelog"],
    "assets": ["Changelog"],
    "cr": ["Change requests"],
    "figmatodo": ["To draw"],
}

# Required only when 01-prd declares an optional target (watch, widget, extension:*).
TARGET_HEADINGS = {
    "dd": ["7. Platform targets"],
    "inventory": ["Other targets"],
}

MARKET_MODES = {"researched", "skipped"}
RELEASE_RE = re.compile(r"^(?:MVP|v\d+(?:\.\d+)*)$")

WF_STATES = {"default", "empty", "loading", "error", "success", "offline", "permission",
             "placeholder", "locked"}
CHECK_ONLY_STATES = {"largest-text"}
# ENTRY points the system opens with data the app has to read (deep link, payload) — each needs an FR.
DATA_ENTRY_TERMS = ("notification", "widget", "deeplink", "shortcut", "ongoing-activity", "extension")
# Values that mean "nothing here" in Data: / Condition: fields.
NONE_VALUES = {"", "-", "—", "n/a", "no", "none", "nothing"}
# A logic map (06-logic, conventions 13.7): a ```mermaid block whose every node label carries a spec ID.
MERMAID_FENCE = "mermaid"
MERMAID_RE = re.compile(r"^\s*(flowchart|graph|stateDiagram(?:-v2)?|erDiagram)\b")
# An FR that says Data: none but writes something is a data-model hole in disguise (warning).
PERSIST_RE = re.compile(r"\b(persist\w*|autosave\w*|stored|stores|writing|writes|written|record\w*)\b",
                        re.IGNORECASE)


def have_states(rows):
    return {clean_enum(x.get("state", "")) for x in rows}
STATE_RE = re.compile(r"^[a-z]+(?:-[a-z]+)*$")
APPEARANCES = {"Dark", "Light"}
NODE_RE = re.compile(r"\b\d+:\d+\b")
FIGMA_KEY_RE = re.compile(r"[A-Za-z0-9]{6,}\s*·\s*\S")  # "<file key> · <file name>"
COPY_KEY_RE = re.compile(r"^[a-z][A-Za-z0-9]*(?:\.[a-z][A-Za-z0-9]*){2,}$")
ACCESS_VALUES = ("free", "plus-locked", "plus")
MONETIZATION_VALUES = {"free", "paid", "freemium", "subscription", "iap", "ads"}
PAID_MONETIZATION = {"paid", "freemium", "subscription", "iap"}
FUNNEL_STAGES = ("paywall-view", "purchase")
HAS_NUMBER_RE = re.compile(r"\d")
PRIORITY_VALUES = {"Must", "Should", "Could", "Won't"}
SCR_KINDS = {"main", "home", "splash", "onboarding"}
ONBOARDING_MIN, ONBOARDING_MAX = 7, 13
# One image per asset: a spec line `<aspect> · <size> · SCR-NN`, then copy-ready ```prompt and ```negative blocks.
AST_BLOCKS = ("prompt", "negative")
# Asked in words, generators paint a checkerboard into the pixels; transparency is a generator setting.
TRANSPARENCY_RE = re.compile(r"\b(transparen\w*|alpha|checker\w*)\b", re.IGNORECASE)
# Coverage keeps art filling its slot: a percentage of the frame, or the edges that crop it.
COVERAGE_RE = re.compile(r"\d+\s*(?:%|percent)|\bedges?\b", re.IGNORECASE)
AST_ASPECTS = {"1:1", "3:4", "4:3", "2:3", "3:2", "16:9", "9:16", "9:19.5"}
# Art exported from Figma keeps its frame's own proportions.
FREE_ASPECT_RE = re.compile(r"^\d+(?:\.\d+)?:\d+(?:\.\d+)?$")
HEX_RE = re.compile(r"(?<![\w&/])#(?:[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b")
GROUND_RE = re.compile(r"(?<!dark )\bground\b[\s:]*(#(?:[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3}))\b", re.IGNORECASE)
IMAGE_SLOT_RE = re.compile(r"·\s*image\s*·", re.IGNORECASE)
# Surface codes of the mobile-app-imagery skill (references/surfaces.md); every image slot names one.
SURFACES = {"launch-mark", "onb-hero", "onb-tile", "onb-spot", "paywall-header", "upsell-banner", "unlock-card",
            "store-promo", "empty-state", "success", "milestone-badge", "error-state", "home-header",
            "feature-card", "category-thumb", "insight-art", "avatar-default", "widget-background",
            "notification-attachment", "share-card", "store-screenshot-bg"}
# Design foundations in 02-design-direction.md ## 4: concrete values every later layer builds on.
FOUNDATIONS = ["Color palette", "Type scale", "Spacing scale", "Layout metrics"]
LAYOUT_METRICS = ["Screen margin", "Section gap", "Card padding", "Control height", "Touch target"]
SURFACE_RE = re.compile(r"surface:\s*`?([a-z-]+)", re.IGNORECASE)
FILE_STATUS = {"draft", "review", "approved", "stale"}
CR_STATUS = {"open", "accepted", "rejected"}
MIN_PHASES = 15
PROOF_SCREENS = 3  # step 2 draws three key screens with the new system before approval (conventions 13.6)

VAGUE_WORDS = ["user-friendly", "clean", "modern", "intuitive", "seamless", "sleek",
               "beautiful", "delightful", "smooth", "optimal", "easy to use", "easy-to-use"]
VAGUE_RE = re.compile(r"(?<!\w)(" + "|".join(re.escape(w) for w in VAGUE_WORDS) + r")(?!\w)",
                      re.IGNORECASE)

WF_FORBIDDEN = [
    (re.compile(r"(?<![\w&/])#(?:[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b"), "hex color"),
    (re.compile(r"\brgba?\s*\(", re.IGNORECASE), "rgb color"),
    (re.compile(r"\b\d+(?:\.\d+)?\s?(?:px|pt|dp)\b", re.IGNORECASE), "px size"),
    (re.compile(r"\b(?:x|y)\s*[:=]\s*\d+", re.IGNORECASE), "coordinate"),
    (re.compile(r"\b(?:width|height|frame|padding)\s*[:=(]\s*\d+", re.IGNORECASE), "numeric size"),
    (re.compile(r"[┌┐└┘─│├┤┬┴┼╔╗╚╝═║▢□■]"), "box-drawing character"),
    (re.compile(r"\+[-=]{3,}|[-=]{3,}\+"), "ASCII frame"),
]

GENERATED = {"00-registry.md", "00-matrix.md"}
REFERENCES_DIR = "references"  # reference material (Figma notes) — not spec files


# ---------------------------------------------------------------- ID helpers

def id_type(i):
    if i.startswith("WF-SCR-"):
        return "WF.S" if ".S-" in i else "WF"
    base, _, sub = i.partition(".")
    prefix = base.rsplit("-", 1)[0]
    if not sub:
        return prefix
    if sub.startswith("AC"):
        return "FR.AC"
    return prefix + "." + sub[0]


def id_container(i):
    """Parent ID of a sub-item, or None."""
    if "." in i:
        return i.split(".", 1)[0]
    return None


def id_number(i) -> int:
    """Number of the last ID part: F-07 -> 7, SCR-05.B02 -> 2; 0 when it has none (WF-SCR-05.S-empty)."""
    if "." in i:
        sub = i.split(".", 1)[1]
        m = re.search(r"(\d+)$", sub)
        return int(m.group(1)) if m else 0
    return int(i.rsplit("-", 1)[1])


def width_ok(i):
    base = i.split(".", 1)[0]
    digits = base.rsplit("-", 1)[1]
    return len(digits) == (3 if base.startswith("FR-") else 2)


def parse_version(v):
    try:
        return tuple(int(x) for x in str(v).strip().split("."))
    except ValueError:
        return None


def clean_enum(v):
    return v.split("#", 1)[0].strip().strip("`")


def split_list(v):
    """'iphone, widget' / '[iphone, widget]' -> ['iphone', 'widget']."""
    v = clean_enum(v or "").strip("[]")
    return [x.strip().strip("`") for x in v.split(",") if x.strip()]


def release_rank(v):
    """MVP < v1.1 < v1.2 < v2; None if invalid."""
    v = clean_enum(v or "")
    if not RELEASE_RE.match(v):
        return None
    if v == "MVP":
        return (0,)
    return (1,) + tuple(int(x) for x in v[1:].split("."))


# ---------------------------------------------------------------- model

def contrast_ratio(a, b):
    """WCAG contrast ratio of two hex colours."""
    def lum(h):
        h = h.lstrip("#")
        h = "".join(c * 2 for c in h) if len(h) == 3 else h
        def ch(v):
            v /= 255
            return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
        r_, g, b_ = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        return 0.2126 * ch(r_) + 0.7152 * ch(g) + 0.0722 * ch(b_)
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class Item:
    def __init__(self, iid, title, file, line, level):
        self.id = iid
        self.type = id_type(iid)
        self.title = title
        self.file = file
        self.line = line
        self.level = level
        self.fields = {}
        self.blocks = {}
        self.trace = []
        self.body_refs = set()

    @property
    def status(self):
        return clean_enum(self.fields.get("Status", "active")) or "active"

    @property
    def active(self):
        return self.status != "deprecated"

    @property
    def surface(self):
        return canon_target(clean_enum(self.fields.get("Surface", BASE_TARGET)) or BASE_TARGET,
                            f"{self.file}:{self.line}")

    @property
    def targets(self):
        where = f"{self.file}:{self.line}"
        return [canon_target(x, where) for x in split_list(self.fields.get("Target", ""))] or [BASE_TARGET]


class SpecFile:
    def __init__(self, rel, kind):
        self.rel = rel
        self.kind = kind
        self.fm = {}
        self.built_from = []
        self.headings2 = []
        self.selfcheck_fail = []
        self.lines = []

    @property
    def spec_name(self):
        return self.fm.get("spec", "")

    @property
    def version(self):
        return parse_version(self.fm.get("version", ""))

    @property
    def status(self):
        return clean_enum(self.fm.get("status", ""))


# ---------------------------------------------------------------- vocabulary
# The words of the spec (navigation, entry points, targets, extension kinds, text roles) come from
# glossary.md and profiles/<platform>.md. A legacy spelling is still read, normalised to its term,
# and reported once as "[deprecated]". Selecting platforms: 01-prd frontmatter `platforms:` (default ios).

DEFAULT_PLATFORMS = ["ios"]
VOCAB_KINDS = ("target", "ext-kind", "entry", "nav", "role")


class VocabularyError(Exception):
    pass


def md_rows(text):
    """Rows of every markdown table as dicts keyed by that table's header cells."""
    rows, header = [], None
    for line in text.splitlines():
        if not line.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if set("".join(cells)) <= set("-: "):
            continue
        if header is None:
            header = cells
        else:
            rows.append(dict(zip(header, cells)))
    return rows


def cell_words(cell):
    out = []
    for part in cell.split(","):
        part = part.strip().strip("`").strip()
        if part and part != "—":
            out.append(part)
    return out


def find_vocabulary_file(*rel):
    here = os.path.dirname(os.path.abspath(__file__))
    for base in (here, os.path.join(here, "..", "references")):
        path = os.path.join(base, *rel)
        if os.path.exists(path):
            return path
    raise VocabularyError(f"{os.path.join(*rel)} not found next to trace.py or in ../references/")


def read_platforms(value):
    """'ios, android' / '[android]' -> ['ios', 'android']; empty -> ['ios'] (conventions 4.2)."""
    return split_list(value or "") or list(DEFAULT_PLATFORMS)


class Vocabulary:
    def __init__(self, platforms, glossary_text, profile_texts):
        self.platforms = list(platforms)
        self.terms = {k: set() for k in VOCAB_KINDS}
        self.legacy = {k: {} for k in VOCAB_KINDS}
        for row in md_rows(glossary_text):
            kind = row.get("Kind", "")
            if "Legacy" not in row or kind not in self.terms:
                continue
            term = row["Term"].strip("`")
            self.terms[kind].add(term)
            for old in cell_words(row["Legacy"]):
                self.legacy[kind][old.lower()] = term
        for kind in VOCAB_KINDS:
            for old, new in self.legacy[kind].items():
                if new not in self.terms[kind]:
                    raise VocabularyError(f"glossary: legacy '{old}' points at '{new}', which is not a {kind} term")
        self.base_target = "phone"
        self.extension_kinds = set()
        self.optional_targets = set()
        for name in self.platforms:
            profile = md_rows(profile_texts[name])
            for row in profile:
                if "Kind" in row and not row["Supported"].lower().startswith("no"):
                    self.extension_kinds.add(row["Kind"].strip("`"))
                if "Target" in row and not row["Supported"].lower().startswith("no"):
                    target = row["Target"].strip("`")
                    if target != "extension:<kind>" and target != self.base_target:
                        self.optional_targets.add(target)
        self.optional_targets |= {"extension:" + k for k in self.extension_kinds}
        self.min_touch_target = 0
        for name in self.platforms:
            for row in md_rows(profile_texts[name]):
                if row.get("Parameter", "").strip("`") == "min-touch-target" and row.get("Value", "").isdigit():
                    self.min_touch_target = max(self.min_touch_target, int(row["Value"]))
        if not self.min_touch_target:
            raise VocabularyError("profiles: min-touch-target has no numeric Value")
        self.nav_values = set(self.terms["nav"])
        self.entry_values = set(self.terms["entry"])
        self.data_entries = {e for e in DATA_ENTRY_TERMS if e in self.entry_values}
        self.text_roles = set(self.terms["role"])

    def canonical(self, kind, term):
        """(term used in the spec) -> (glossary term, True when the spelling is deprecated)."""
        key = term.lower() if kind == "role" else term
        if term in self.terms[kind]:
            return term, False
        legacy = self.legacy[kind].get(key.lower())
        if legacy:
            return legacy, True
        if kind == "role" and key in self.terms[kind]:
            return key, False
        return term, False

    def canonical_target(self, term):
        if term.startswith("extension:"):
            new, old = self.canonical("ext-kind", term[len("extension:"):])
            return "extension:" + new, old
        return self.canonical("target", term)


def load_vocabulary(platforms=None):
    platforms = list(platforms or DEFAULT_PLATFORMS)
    with open(find_vocabulary_file("glossary.md"), encoding="utf-8") as fh:
        glossary = fh.read()
    profiles = {}
    for name in platforms:
        try:
            with open(find_vocabulary_file("profiles", name + ".md"), encoding="utf-8") as fh:
                profiles[name] = fh.read()
        except VocabularyError:
            raise VocabularyError(f"platform '{name}' has no profile (profiles/{name}.md)")
    return Vocabulary(platforms, glossary, profiles)


VOCAB = None
DEPRECATED = {}


def use_vocabulary(vocab):
    global VOCAB, BASE_TARGET, OPTIONAL_TARGETS, EXTENSION_TYPES, NAV_VALUES, ENTRY_VALUES, DATA_ENTRIES, TEXT_STYLES
    VOCAB = vocab
    BASE_TARGET = vocab.base_target
    OPTIONAL_TARGETS = vocab.optional_targets
    EXTENSION_TYPES = vocab.extension_kinds
    NAV_VALUES = vocab.nav_values
    ENTRY_VALUES = vocab.entry_values
    DATA_ENTRIES = vocab.data_entries
    TEXT_STYLES = vocab.text_roles
    DEPRECATED.clear()


def note_deprecated(kind, old, new, where):
    DEPRECATED.setdefault((kind, old), (new, where))


def canon(kind, term, where=""):
    new, old = VOCAB.canonical(kind, term)
    if old:
        note_deprecated(kind, term, new, where)
    return new


def canon_target(term, where=""):
    new, old = VOCAB.canonical_target(term)
    if old:
        note_deprecated("target", term, new, where)
    return new


use_vocabulary(load_vocabulary())


class Report:
    def __init__(self, current_layer):
        self.errors = []
        self.warnings = []
        self.current_layer = current_layer
        self.skipped = set()

    def err(self, msg, layer=0):
        if layer and layer > self.current_layer:
            self.skipped.add(layer)
            return
        self.errors.append(msg)

    def warn(self, msg, layer=0):
        if layer and layer > self.current_layer:
            self.skipped.add(layer)
            return
        self.warnings.append(msg)


# ---------------------------------------------------------------- reading files

def classify(rel):
    name = os.path.basename(rel)
    if rel == "00-market.md":
        return "market"
    if rel == "01-prd.md":
        return "prd"
    if rel == "02-design-direction.md":
        return "dd"
    if rel == "02-components.md":
        return "components"
    if rel == "00-figma-todo.md":
        return "figmatodo"
    if rel == "03-wireframes/_inventory.md":
        return "inventory"
    if rel.startswith("03-wireframes/") and re.match(r"WF-SCR-\d{2}", name):
        return "wireframe"
    if rel == "04-screens/_assets.md":
        return "assets"
    if rel == "05-flows.md":
        return "flows"
    if rel == "06-logic/data-model.md":
        return "datamodel"
    if rel.startswith("06-logic/") and name.startswith("FR-"):
        return "fr"
    if rel == "07-roadmap.md":
        return "roadmap"
    if rel == "00-change-requests.md":
        return "cr"
    return None


def parse_frontmatter(lines):
    fm, built, end = {}, [], 0
    if not lines or lines[0].strip() != "---":
        return fm, built, 0
    key = None
    for idx in range(1, len(lines)):
        raw = lines[idx]
        if raw.strip() == "---":
            end = idx + 1
            break
        m = re.match(r"^([A-Za-z_]+):\s*(.*?)\s*$", raw)
        if m:
            key = m.group(1)
            val = m.group(2).split(" #", 1)[0].strip()
            fm[key] = val
            continue
        m = re.match(r"^\s*-\s*(.+?)\s*$", raw)
        if m and key == "built_from":
            built.append(m.group(1).split(" #", 1)[0].strip())
    else:
        end = 0
    return fm, built, end


def load(spec_dir):
    files, items, refs = [], [], []
    for root, _, names in os.walk(spec_dir):
        for n in sorted(names):
            if not n.endswith(".md"):
                continue
            full = os.path.join(root, n)
            rel = os.path.relpath(full, spec_dir).replace(os.sep, "/")
            if rel in GENERATED or rel.startswith(REFERENCES_DIR + "/"):
                continue
            with open(full, encoding="utf-8") as fh:
                lines = fh.read().splitlines()
            sf = SpecFile(rel, classify(rel))
            sf.lines = lines
            sf.fm, sf.built_from, body_start = parse_frontmatter(lines)
            files.append(sf)
            parse_body(sf, body_start, items, refs)
    files.sort(key=lambda f: f.rel)
    return files, items, refs


def parse_body(sf, start, items, refs):
    lines = sf.lines
    in_code = False
    headings = []  # (idx, level, text)
    code_mask = [False] * len(lines)
    for idx in range(start, len(lines)):
        s = lines[idx]
        if s.lstrip().startswith("```"):
            in_code = not in_code
            code_mask[idx] = True
            continue
        code_mask[idx] = in_code
        if in_code:
            continue
        m = HEADING_RE.match(s)
        if m:
            headings.append((idx, len(m.group(1)), m.group(2)))

    def section_end(pos, level):
        for (j, lv, _) in headings:
            if j > pos and lv <= level:
                return j
        return len(lines)

    for (idx, lv, text) in headings:
        if lv == 2:
            sf.headings2.append(text.strip())
            if text.strip() == "Self-check":
                for k in range(idx + 1, section_end(idx, 2)):
                    if "❌" in lines[k] or "⬜" in lines[k]:
                        sf.selfcheck_fail.append(k + 1)

    def_lines = set()
    for (idx, lv, text) in headings:
        line = lines[idx]
        m = DEF_HEADING_RE.match(line)
        if not m:
            if LOOSE_DEF_RE.match(line):
                items.append(("BADHEAD", sf.rel, idx + 1, line.strip()))
            continue
        it = Item(m.group(2), m.group(3), sf.rel, idx + 1, lv)
        def_lines.add(idx)
        end = section_end(idx, lv)
        k = idx + 1
        while k < end and not lines[k].strip():
            k += 1
        while k < end:
            fm_ = FIELD_RE.match(lines[k])
            if not fm_ or code_mask[k]:
                break
            it.fields[fm_.group(1)] = fm_.group(2)
            k += 1
        if it.type == "AST" and k < end and not lines[k].lstrip().startswith(("```", "#")):
            it.fields["Spec"] = lines[k].strip()
            it.trace = ID_RE.findall(lines[k])
        j = idx + 1
        while j < end:
            if not lines[j].lstrip().startswith("```"):
                j += 1
                continue
            info = lines[j].strip()[3:].strip().lower()
            close = j + 1
            while close < end and not lines[close].lstrip().startswith("```"):
                close += 1
            if info in AST_BLOCKS:
                it.blocks[info] = " ".join(x.strip() for x in lines[j + 1:close] if x.strip())
            j = close + 1
        if not it.trace:
            it.trace = ID_RE.findall(it.fields.get("Trace", ""))
        for j in range(idx + 1, end):
            for r in ID_RE.findall(lines[j]):
                if r != it.id:
                    it.body_refs.add(r)
        items.append(it)

    for idx in range(start, len(lines)):
        for mm in ID_RE.finditer(lines[idx]):
            if idx in def_lines and mm.start() < 12 and lines[idx].lstrip("#` ").startswith(mm.group(0)):
                continue
            refs.append((mm.group(0), sf.rel, idx + 1, code_mask[idx]))
    sf.code_mask = code_mask


def read_old_registry(spec_dir):
    path = os.path.join(spec_dir, "00-registry.md")
    old = set()
    if not os.path.exists(path):
        return old
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = re.match(r"^\|\s*`(" + ID_PATTERN + r")`\s*\|", line)
            if m:
                old.add(m.group(1))
    return old


# ---------------------------------------------------------------- analysis

class Model:
    def __init__(self, spec_dir, layer=None, figma_nodes=None):
        self.figma_nodes = {str(n.get("id")): n for n in (figma_nodes or []) if n.get("id")}
        self.spec_dir = spec_dir
        self.files, raw_items, self.refs = load(spec_dir)
        self.bad_heads = [x for x in raw_items if isinstance(x, tuple)]
        self.items_list = [x for x in raw_items if isinstance(x, Item)]
        self.by_id = {}
        self.dupes = defaultdict(list)
        for it in self.items_list:
            if it.id in self.by_id:
                self.dupes[it.id].append(it)
            else:
                self.by_id[it.id] = it
        self.old_ids = read_old_registry(spec_dir)
        present = [KIND_LAYER[f.kind] for f in self.files if f.kind and KIND_LAYER[f.kind] > 0]
        self.max_layer = max(present) if present else 0
        self.layer = layer if layer else self.max_layer
        self.file_by_spec = {f.spec_name: f for f in self.files if f.spec_name}
        self.prd = next((f for f in self.files if f.kind == "prd"), None)
        self.market = next((f for f in self.files if f.kind == "market"), None)
        fm = self.prd.fm if self.prd else {}
        self.market_mode = clean_enum(fm.get("market", "researched")) or "researched"
        self.monetization = (clean_enum(fm.get("monetization", "free")) or "free").lower()
        self.platforms = read_platforms(fm.get("platforms", ""))
        self.vocab_error = ""
        try:
            use_vocabulary(load_vocabulary(self.platforms))
        except VocabularyError as e:
            self.vocab_error = str(e)
            use_vocabulary(load_vocabulary())
        self.targets = [canon_target(x, "01-prd.md") for x in split_list(fm.get("targets", ""))] or [BASE_TARGET]
        # Appearances the product ships (02-design-direction `appearances:`, conventions 13.3):
        # dark, light by default; one value means the product is single-appearance and only that
        # frame set is required — no rule has to be broken to build a light-only app.
        dd = next((f for f in self.files if f.kind == "dd"), None)
        self.appearance_values = split_list((dd.fm.get("appearances", "") if dd else "") or "dark, light")
        valid = [v.strip().title() for v in self.appearance_values if v.strip().title() in APPEARANCES]
        self.appearances = valid or ["Dark", "Light"]
        self.optional_targets = [t for t in self.targets if t != BASE_TARGET]
        self.trace_rules = TRACE_RULES_NO_MARKET if self.market_mode == "skipped" else TRACE_RULES
        self._build_graph()

    def _parents(self, it):
        """Parents by Trace; items without Trace (FL.E, FR.AC, WF.S…) belong to their container."""
        ps = list(it.trace)
        cont = id_container(it.id) if it.type != "WF.S" else it.id.split(".S-")[0]
        if not ps and cont:
            ps.append(cont)
        return ps

    def edges_touching(self, scr):
        out = []
        for e in self.of_type("FL.E", active_only=False):
            frm = e.fields.get("From", "").strip().strip("`")
            to = e.fields.get("To", "").strip().strip("`")
            if scr in (frm, to):
                out.append(e.id)
        return out

    def _build_graph(self):
        self.children = defaultdict(set)
        self.parents = {}
        for it in self.by_id.values():
            ps = self._parents(it)
            self.parents[it.id] = ps
            for p in ps:
                self.children[p].add(it.id)

    def descendants(self, iid):
        seen, stack = set(), [iid]
        while stack:
            cur = stack.pop()
            for c in self.children.get(cur, ()):
                if c not in seen:
                    seen.add(c)
                    stack.append(c)
        return seen

    def ancestors(self, iid):
        seen, stack = set(), [iid]
        while stack:
            cur = stack.pop()
            ps = list(self.parents.get(cur, []))
            cont = id_container(cur)
            if cont:
                ps.append(cont)
            for p in ps:
                if p not in seen:
                    seen.add(p)
                    stack.append(p)
        return seen

    def of_type(self, t, active_only=True):
        return [it for it in self.by_id.values() if it.type == t and (it.active or not active_only)]

    def pin_issues(self):
        """(file, name, declared, current, kind) for every built_from that does not match reality.

        kind 'stale': the upstream moved on since this file was written.
        kind 'ahead': the file claims a version the upstream does not have (a false claim).
        """
        out = []
        for f in self.files:
            for entry in f.built_from:
                name, _, ver = entry.partition("@")
                up = self.file_by_spec.get(name.strip())
                if up is None or not up.version:
                    continue
                rec = parse_version(ver)
                if not rec:
                    continue
                cur = ".".join(map(str, up.version))
                if up.version > rec:
                    out.append((f, name.strip(), ver, cur, "stale"))
                elif up.version < rec:
                    out.append((f, name.strip(), ver, cur, "ahead"))
        return out

    def stale_files(self):
        return [(f, n, v, c) for (f, n, v, c, kind) in self.pin_issues() if kind == "stale"]

    # ------------------------------------------------------------ checks
    def check(self):
        r = Report(self.layer)
        self._check_files(r)
        self._check_prd_meta(r)
        self._check_items(r)
        self._check_refs(r)
        self._check_targets(r)
        self._check_business(r)
        self._check_figma(r)
        self._check_figma_snapshot(r)
        self._check_screen_data(r)
        self._check_direction(r)
        self._check_brief(r)
        self._check_proof(r)
        self._check_foundations(r)
        self._check_naming(r)
        self._check_assets(r)
        self._check_coverage(r)
        self._check_flows(r)
        self._check_logic(r)
        self._check_roadmap(r)
        self._check_fanin(r)
        self._check_cr(r)
        self._check_pin_gate(r)
        for (f, name, ver, cur, kind) in self.pin_issues():
            if kind == "stale":
                r.warn(f"[stale] {f.rel}: written from {name}@{ver}, current is {cur}")
            else:
                r.err(f"[pin] {f.rel}: built_from claims {name}@{ver} but {name} is {cur} — a file cannot be "
                      f"built from a version that does not exist", KIND_LAYER.get(f.kind, 0))
        if self.vocab_error:
            r.err(f"[prd] 01-prd.md: platforms: {self.vocab_error}", 1)
        for (kind, old), (new, where) in sorted(DEPRECATED.items()):
            r.warn(f"[deprecated] {where}: {kind} '{old}' is now '{new}' (glossary.md)")
        return r

    def _check_files(self, r):
        for f in self.files:
            if f.kind is None:
                r.warn(f"[file] {f.rel}: not part of the standard spec/ layout")
                continue
            if f.kind not in NO_FRONTMATTER:
                if not f.fm:
                    r.err(f"[frontmatter] {f.rel}: missing frontmatter")
                else:
                    expect = f.rel[:-3]
                    if f.spec_name != expect:
                        r.err(f"[frontmatter] {f.rel}: spec must be '{expect}' (is '{f.spec_name}')")
                    if not f.version:
                        r.err(f"[frontmatter] {f.rel}: invalid version")
                    if f.status not in FILE_STATUS:
                        r.err(f"[frontmatter] {f.rel}: status must be draft|review|approved|stale")
                    for entry in f.built_from:
                        name = entry.partition("@")[0].strip()
                        if name not in self.file_by_spec:
                            r.warn(f"[frontmatter] {f.rel}: built_from points to missing '{name}'")
            required = list(REQUIRED_HEADINGS[f.kind])
            if f.kind == "prd" and self.monetization in PAID_MONETIZATION:
                required.insert(required.index("Open questions"), "10. Monetization")
            if self.optional_targets:
                required += TARGET_HEADINGS.get(f.kind, [])
            missing = [h for h in required if h not in f.headings2]
            if missing:
                r.err(f"[structure] {f.rel}: missing heading ## " + ", ## ".join(missing))
            for ln in f.selfcheck_fail:
                r.err(f"[self-check] {f.rel}:{ln}: criterion still ❌ or unchecked ⬜")
            self._scan_text(f, r)

    def _check_prd_meta(self, r):
        if not self.prd:
            return
        if self.market_mode not in MARKET_MODES:
            r.err(f"[prd] 01-prd.md: market must be researched|skipped (is '{self.market_mode}')", 1)
        elif self.market_mode == "skipped" and self.market:
            r.err("[prd] 01-prd.md says market: skipped but 00-market.md exists — pick one", 1)
        elif self.market_mode == "researched" and not self.market:
            r.err("[prd] 00-market.md is missing — run the market research step or set market: skipped in 01-prd.md", 1)
        if BASE_TARGET not in self.targets:
            r.err(f"[target] 01-prd.md: targets must include {BASE_TARGET} (is '{', '.join(self.targets)}')", 1)
        for t in self.targets:
            if t != BASE_TARGET and t not in OPTIONAL_TARGETS:
                r.err(f"[target] 01-prd.md: unknown target '{t}' (allowed: {BASE_TARGET}, "
                      + ", ".join(sorted(OPTIONAL_TARGETS)) + ")", 1)
        if len(set(self.targets)) != len(self.targets):
            r.err("[target] 01-prd.md: targets lists a value twice", 1)

    def _scan_text(self, f, r):
        skip = False
        hits = []
        for idx, line in enumerate(f.lines):
            if line.startswith("## "):
                skip = line[3:].strip() in ("Self-check", "Changelog")
            if f.kind == "wireframe":
                for rx, label in WF_FORBIDDEN:
                    if rx.search(line):
                        r.err(f"[wireframe-forbidden] {f.rel}:{idx + 1}: {label} → \"{line.strip()[:60]}\"")
                        break
            if skip or getattr(f, "code_mask", [False] * len(f.lines))[idx]:
                continue
            for m in VAGUE_RE.finditer(line):
                hits.append((idx + 1, m.group(1)))
        if hits:
            sample = ", ".join(f"{w}@{ln}" for ln, w in hits[:5])
            more = f" (+{len(hits) - 5})" if len(hits) > 5 else ""
            r.warn(f"[vague] {f.rel}: {sample}{more} — back it with an ID, a number or an example")

    def _check_items(self, r):
        for (_, rel, ln, text) in self.bad_heads:
            r.err(f"[heading] {rel}:{ln}: heading starts with an ID but does not match 'ID · Title' → {text[:60]}")
        for iid, extra in self.dupes.items():
            locs = ", ".join(f"{x.file}:{x.line}" for x in [self.by_id[iid]] + extra)
            r.err(f"[duplicate] {iid} is defined more than once: {locs}")
        kinds = {f.rel: f.kind for f in self.files}
        for extra in self.dupes.values():
            for it in extra:
                kind = kinds.get(it.file)
                if kind and it.type not in KIND_TYPES.get(kind, set()):
                    r.err(f"[wrong file] {it.file}:{it.line}: {it.id} ({it.type}) cannot be defined in a '{kind}' file")
        for it in self.by_id.values():
            loc = f"{it.file}:{it.line}"
            if not width_ok(it.id):
                r.err(f"[format] {loc}: {it.id} has the wrong digit count (FR uses 3, others 2)")
            kind = kinds.get(it.file)
            if kind and it.type not in KIND_TYPES.get(kind, set()):
                r.err(f"[wrong file] {loc}: {it.id} ({it.type}) cannot be defined in a '{kind}' file")
            cont = id_container(it.id)
            if cont and it.type != "WF.S" and cont not in self.by_id:
                r.err(f"[sub-item] {loc}: {it.id} has no parent {cont}")
            if it.type == "WF.S":
                cont = it.id.split(".S-")[0]
                if cont not in self.by_id:
                    r.err(f"[sub-item] {loc}: {it.id} has no parent {cont}")
                st = it.id.split(".S-")[1]
                if st not in WF_STATES | self.declared_states(cont[3:]):
                    r.err(f"[state] {loc}: S-{st} is neither in the shared state list nor declared for {cont[3:]} in its wireframe document (conventions 3.2)")
            status = it.status
            if it.type == "CR":
                if clean_enum(it.fields.get("Status", "")) not in CR_STATUS:
                    r.err(f"[field] {loc}: CR needs Status: open|accepted|rejected")
                for fld in ("Raised-by", "Affects"):
                    if not it.fields.get(fld):
                        r.err(f"[field] {loc}: CR is missing {fld}:")
                continue
            if status not in ("active", "deprecated"):
                r.err(f"[field] {loc}: Status must be active|deprecated")
            if it.type == "MKT":
                if not it.fields.get("Source"):
                    r.err(f"[field] {loc}: MKT is missing Source:", 1)
                if not re.match(r"^\d{4}-\d{2}-\d{2}$", clean_enum(it.fields.get("Collected", ""))):
                    r.err(f"[field] {loc}: MKT needs Collected: YYYY-MM-DD", 1)
            if it.type == "F":
                self._check_feature_fields(it, r)
            if it.type == "SCR":
                surface = it.surface
                if surface != BASE_TARGET and surface not in OPTIONAL_TARGETS:
                    r.err(f"[field] {loc}: Surface '{surface}' is invalid", 3)
                elif surface not in self.targets:
                    r.err(f"[target] {loc}: Surface '{surface}' is not declared in 01-prd targets", 3)
            if it.type == "PH" and it.active and release_rank(it.fields.get("Release", "")) is None:
                r.err(f"[field] {loc}: PH needs Release: MVP|vN.N", 7)
            if it.type == "FL.E":
                self._check_edge_fields(it, r)
            rules = self.trace_rules.get(it.type)
            if rules:
                if not it.trace:
                    r.err(f"[orphan] {loc}: {it.id} is missing Trace:")
                else:
                    types = {id_type(t) for t in it.trace}
                    for need in rules:
                        if not types & need:
                            r.err(f"[orphan] {loc}: {it.id} must trace to at least one {'/'.join(sorted(need))}")
            for t in it.trace:
                if LAYER.get(id_type(t), 0) > LAYER.get(it.type, 0):
                    r.err(f"[trace direction] {loc}: {it.id} points down to a lower layer ({t})")
            if it.type == "WF":
                scr = it.id[3:]
                if scr not in it.trace:
                    r.err(f"[wireframe] {loc}: {it.id} must trace to {scr}")
        for old in sorted(self.old_ids - set(self.by_id)):
            r.err(f"[vanished] {old} was in the previous registry but is no longer defined — use Status: deprecated instead of deleting")

    def _check_feature_fields(self, it, r):
        loc = f"{it.file}:{it.line}"
        prio = clean_enum(it.fields.get("Priority", ""))
        if prio not in PRIORITY_VALUES:
            r.err(f"[field] {loc}: F needs Priority: Must|Should|Could|Won't", 1)
        rel = clean_enum(it.fields.get("Release", ""))
        if prio == "Won't":
            if rel and rel.lower() not in ("none", "—", "-"):
                r.err(f"[release] {loc}: a Won't feature has no release (use Release: none)", 1)
        elif release_rank(rel) is None:
            r.err(f"[field] {loc}: F needs Release: MVP|vN.N (is '{rel}')", 1)
        elif prio == "Must" and rel != "MVP":
            r.err(f"[release] {loc}: {it.id} is Must but ships in {rel} — Must features ship in MVP", 1)
        for t in it.targets:
            if t not in self.targets:
                r.err(f"[target] {loc}: Target '{t}' is not declared in 01-prd targets", 1)

    def _check_edge_fields(self, it, r):
        loc = f"{it.file}:{it.line}"
        for key in ("From", "To", "Nav"):
            if not it.fields.get(key):
                r.err(f"[field] {loc}: FL.E is missing {key}:", 5)
        frm = it.fields.get("From", "").strip().strip("`")
        to = it.fields.get("To", "").strip().strip("`")
        if frm:
            if frm.startswith("ENTRY:"):
                if canon("entry", frm[6:], f"{loc}") not in ENTRY_VALUES:
                    r.err(f"[field] {loc}: entry point '{frm}' is invalid", 5)
            elif id_type(frm) != "SCR" or not ID_RE.fullmatch(frm):
                r.err(f"[field] {loc}: From must be SCR-NN or ENTRY:<name>", 5)
        if to and (not ID_RE.fullmatch(to) or id_type(to) != "SCR"):
            r.err(f"[field] {loc}: To must be SCR-NN", 5)
        nav = canon("nav", clean_enum(it.fields.get("Nav", "")), loc)
        if nav and nav not in NAV_VALUES:
            r.err(f"[field] {loc}: Nav '{nav}' is invalid", 5)

    def _check_refs(self, r):
        inventory_only = defaultdict(lambda: True)
        locs = defaultdict(list)
        for (rid, rel, ln, _) in self.refs:
            if rid in self.by_id:
                continue
            locs[rid].append(f"{rel}:{ln}")
            if rel != "03-wireframes/_inventory.md":
                inventory_only[rid] = False
        for rid, where in sorted(locs.items()):
            shown = ", ".join(where[:3]) + (f" (+{len(where) - 3})" if len(where) > 3 else "")
            if inventory_only[rid] and id_type(rid) in ("SCR",):
                r.warn(f"[placeholder] {rid} is in the screen inventory but has no file yet", 3)
            else:
                r.err(f"[undefined] {rid} is referenced but never defined: {shown}")
        dep_refs = defaultdict(list)
        for (rid, rel, ln, _) in self.refs:
            it = self.by_id.get(rid)
            if it and not it.active and rel != it.file:
                dep_refs[rid].append(f"{rel}:{ln}")
        for rid, where in sorted(dep_refs.items()):
            r.warn(f"[deprecated] {rid} is deprecated but still referenced: {', '.join(where[:3])}")
        for k in self.of_type("KPI"):
            if not any(k.id in f.body_refs for f in self.of_type("F")):
                r.warn(f"[kpi] {k.id} is not measured by any F (add KPI: {k.id} to a feature)", 1)

    @staticmethod
    def _tables(lines):
        """Every markdown table in `lines` as a list of dict rows, in order."""
        blocks, cur = [], []
        for line in lines:
            if line.strip().startswith("|"):
                cur.append(line)
            elif cur:
                blocks.append(cur)
                cur = []
        if cur:
            blocks.append(cur)
        return [Model._table_dicts(b) for b in blocks]

    def _check_business(self, r):
        """Success criteria per release and, when the product sells something, the value-to-revenue flow (conventions 5.4)."""
        prd = self.prd
        if not prd:
            return
        if self.monetization not in MONETIZATION_VALUES:
            r.err(f"[prd] 01-prd.md: monetization must be {' | '.join(sorted(MONETIZATION_VALUES))} "
                  f"(is '{self.monetization}')", 1)
            return
        releases = sorted({clean_enum(f.fields.get("Release", "")) for f in self.of_type("F")
                           if release_rank(f.fields.get("Release", "")) is not None})
        tables = self._tables(self._section(prd, "9. Success criteria"))
        rows = tables[0] if tables else []
        if "9. Success criteria" in prd.headings2:
            for rel in releases:
                if not [x for x in rows if clean_enum(x.get("release", "")) == rel]:
                    r.err(f"[success] 01-prd.md: 9. Success criteria has no row for release {rel}", 1)
            for x in rows:
                if not x.get("metric") or not HAS_NUMBER_RE.search(x.get("target", "")) or not x.get("window"):
                    r.err(f"[success] 01-prd.md: success criteria row '{x.get('metric') or '—'}' needs a metric, "
                          "a numeric target and a measurement window", 1)
        paid = self.monetization in PAID_MONETIZATION
        plans, unlocked = [], set()
        if paid and "10. Monetization" in prd.headings2:
            mt = self._tables(self._section(prd, "10. Monetization"))
            plans = mt[0] if mt else []
            funnel = mt[1] if len(mt) > 1 else []
            if not plans:
                r.err("[monetization] 01-prd.md: 10. Monetization needs a plan table "
                      "(Plan | Price | Trial | Unlocks | Moment)", 1)
            for x in plans:
                ids = [i for i in ID_RE.findall(x.get("unlocks", "")) if id_type(i) == "F"]
                unlocked.update(ids)
                if not x.get("plan") or not x.get("price") or not x.get("moment") or not ids:
                    r.err(f"[monetization] 01-prd.md: plan '{x.get('plan') or '—'}' needs a price, the F it unlocks "
                          "and the moment the offer is shown", 1)
            stages = list(FUNNEL_STAGES) + (["renewal"] if self.monetization == "subscription" else [])
            have = {clean_enum(x.get("stage", "")): x for x in funnel}
            for st in stages:
                row = have.get(st)
                if not row or not HAS_NUMBER_RE.search(row.get("target", "")) or not row.get("window"):
                    r.err(f"[monetization] 01-prd.md: the funnel table needs a '{st}' row with a numeric target "
                          "and a measurement window", 1)
        for b in self.of_type("SCR.B"):
            access = clean_enum(b.fields.get("Access", ""))
            if not access.startswith(("plus", "plus-locked")):
                continue
            if not paid:
                r.err(f"[monetization] {b.file}:{b.line}: {b.id} has Access: {access.split()[0]} but 01-prd "
                      f"monetization is '{self.monetization}' — set it and describe the plans in 10. Monetization", 3)
                continue
            feats = [x for x in b.trace if id_type(x) == "F"]
            if feats and unlocked and not set(feats) & unlocked:
                r.warn(f"[monetization] {b.file}:{b.line}: {b.id} is paid but its feature {', '.join(feats)} "
                       "is in no plan's Unlocks", 3)

    def _check_targets(self, r):
        for t in self.optional_targets:
            if t not in OPTIONAL_TARGETS:
                continue
            if not [f for f in self.of_type("F") if t in f.targets]:
                r.err(f"[target] '{t}' is declared in 01-prd targets but no F has Target: {t}", 1)
            if self.of_type("SCR", active_only=False) and not [s for s in self.of_type("SCR") if s.surface == t]:
                r.err(f"[target] '{t}' is declared in 01-prd targets but no SCR has Surface: {t}", 3)

    def _read_text(self, path):
        if not os.path.isfile(path):
            return ""
        with open(path, encoding="utf-8") as fh:
            return fh.read()

    def _section(self, f, heading):
        """Lines of the `## heading` section of a spec file (empty when absent)."""
        out, inside = [], False
        for line in f.lines:
            if line.startswith("## "):
                inside = line[3:].strip() == heading
                continue
            if inside:
                out.append(line)
        return out

    @staticmethod
    def _table_dicts(lines):
        """Body rows of the first markdown table in `lines`, as dicts keyed by the lower-cased header cells."""
        rows = [[c.strip() for c in line.strip().strip("|").split("|")]
                for line in lines if line.strip().startswith("|")]
        if not rows:
            return []
        head = [h.strip("`* ").lower() for h in rows[0]]
        body = [r for r in rows[1:] if not all(set(c) <= set("-: ") for c in r)]
        return [dict(zip(head, (c.strip("`") for c in r))) for r in body]

    def _screen_file(self, scr_id):
        it = self.by_id.get(scr_id)
        return next((f for f in self.files if it and f.rel == it.file), None)

    def _wf_states(self, scr_id):
        """The WF.S items of a screen, defined in its wireframe document (03-wireframes/)."""
        pref = "WF-" + scr_id + ".S-"
        return [it for it in self.items_list if it.id.startswith(pref)]

    def declared_states(self, scr_id):
        """States declared for a screen: its WF.S items (largest-text excluded, conventions 3.2)."""
        return self._screen_states(scr_id)

    def inventory_rows(self):
        """Rows of the ## Screen inventory table: (order, SCR id, name), or None when the columns are missing."""
        inv = next((f for f in self.files if f.kind == "inventory"), None)
        if not inv:
            return None
        rows = self._table_dicts(self._section(inv, "Screen inventory"))
        if not rows or "order" not in rows[0] or "name" not in rows[0]:
            return None
        out = []
        for row in rows:
            ids = [i for c in row.values() for i in ID_RE.findall(c) if id_type(i) == "SCR"]
            m = re.match(r"\d+", row.get("order", ""))
            if ids and m:
                out.append((int(m.group(0)), ids[0], row.get("name", "").strip()))
        return out  # file order: the physical order is itself checked (conventions 12)

    def _check_figma(self, r):
        """The design direction and components are read from one Figma file and carry its node and variable ids."""
        dd = next((f for f in self.files if f.kind == "dd"), None)
        if dd and not clean_enum(dd.fm.get("figma", "")):
            r.err("[figma] 02-design-direction.md has no 'figma: <file key> · <file name>' in its frontmatter — "
                  "step 2 draws the product's own Figma file, read from its drawn screens or a reference file "
                  "(conventions 13.1)", 2)
        for key in ("figma", "reference"):
            val = clean_enum(dd.fm.get(key, "")) if dd else ""
            if val and not FIGMA_KEY_RE.match(val):
                r.err(f"[figma] 02-design-direction.md '{key}: {val}' has no Figma file key — the key is the "
                      "<key> part of figma.com/design/<key>/<name>; ask the user for the link, and save a local "
                      "file to the cloud first (conventions 13.4)", 2)
        if dd and dd.fm.get("reference") and not NODE_RE.search(dd.fm.get("reference", "")):
            r.err("[figma] 02-design-direction.md 'reference:' must read "
                  "'<file key> · <file name> · <node ids>' — the reference nodes are the evidence until the "
                  "proof screens draw the principle (conventions 13.6)", 2)
        for d in self.of_type("DD"):
            if len(set(NODE_RE.findall(d.fields.get("Evidence", "")))) < 2:
                r.err(f"[figma] {d.file}:{d.line}: {d.id} needs Evidence: with at least 2 Figma node ids", 2)
        for t in self.of_type("TOK"):
            if t.title.startswith(("color.", "color/")) and "VariableID:" not in t.fields.get("Figma", ""):
                r.err(f"[figma] {t.file}:{t.line}: {t.id} needs Figma: <variable name> · VariableID:<id>", 2)
        for c in self.of_type("CMP"):
            if not NODE_RE.search(c.fields.get("Figma", "")):
                r.err(f"[figma] {c.file}:{c.line}: {c.id} needs Figma: <node id> of its component set", 2)

    def _screen_states(self, sid):
        """States of a screen, from its WF.S items (largest-text excluded: it is a check, not a state)."""
        return {it.id.split(".S-", 1)[1] for it in self._wf_states(sid)} - CHECK_ONLY_STATES - {""}

    def _check_figma_snapshot(self, r):
        """With --figma <snapshot.json>: every node id the spec claims exists in the file, no frame is unclaimed,
        and no node is claimed by two screens (conventions 13.4). Snapshot rows: {id, name, type, section?}."""
        if not self.figma_nodes:
            return
        claimed = {}
        indexed = set()

        def claim(nid, scr_id, loc):
            claimed.setdefault(nid, set()).add(scr_id)
            node = self.figma_nodes.get(nid)
            if not node:
                r.err(f"[figma-map] {loc}: node {nid} is not in the Figma snapshot — re-find the frame by name and re-sync (mobile-screens step 4)", 4)

        for s in self.of_type("SCR"):
            loc = f"{s.file}:{s.line}"
            for nid in NODE_RE.findall(s.fields.get("Figma", "")):
                claim(nid, s.id, loc)
                node = self.figma_nodes.get(nid)
                if node:
                    if node.get("type") and str(node["type"]).upper() != "SECTION":
                        r.err(f"[figma-map] {loc}: {s.id} Figma: {nid} ('{node.get('name', '?')}' {node.get('type')}) is not a section — Figma: must name the screen's section SCR-NN · <Name>", 4)
                    want = f"{s.id} · {s.fields.get('Name', '').strip()}"
                    if node.get("name") and str(node["name"]) != want:
                        r.err(f"[figma-map] {loc}: {s.id} Figma: section is named '{node['name']}', expected '{want}'", 4)
        for w in self.of_type("WF.S"):
            scr_id = w.id.split(".S-")[0][3:]
            for nid in NODE_RE.findall(w.fields.get("Node", "")):
                claim(nid, scr_id, f"{w.file}:{w.line}")
        for f in self.files:
            if f.kind == "wireframe":
                for row in self._table_dicts(self._section(f, "Figma index")):
                    for nid in NODE_RE.findall(" ".join(row.values())):
                        indexed.add(nid)
                        if nid not in self.figma_nodes:
                            r.err(f"[figma-map] {f.rel}: Figma index node {nid} is not in the Figma snapshot — re-find it by name (mobile-screens step 4)", 4)
        for d in self.of_type("DD"):
            for nid in NODE_RE.findall(d.fields.get("Evidence", "")):
                if nid not in self.figma_nodes:
                    r.err(f"[figma-map] {d.file}:{d.line}: {d.id} Evidence node {nid} is not in the Figma snapshot", 4)
        for c in self.of_type("CMP", active_only=False):
            for nid in NODE_RE.findall(c.fields.get("Figma", "")):
                if nid not in self.figma_nodes:
                    r.err(f"[figma-map] {c.file}:{c.line}: {c.id} Figma node {nid} is not in the Figma snapshot", 4)
        dd = next((f for f in self.files if f.kind == "dd"), None)
        if dd:
            for line in self._section(dd, "2. Visual positioning"):
                for nid in NODE_RE.findall(line):
                    if nid not in self.figma_nodes:
                        r.err(f"[figma-map] {dd.rel}: proof/evidence node {nid} is not in the Figma snapshot — the proof screens must exist (conventions 13.6)", 4)
        for nid, scr_ids in claimed.items():
            if len(scr_ids) > 1:
                r.err(f"[figma-map] node {nid} is claimed by {', '.join(sorted(scr_ids))} — one frame belongs to one screen", 4)
        known = set(claimed) | indexed
        for nid, node in self.figma_nodes.items():
            name = str(node.get("name", ""))
            if re.match(r"(?:SCR|FBK|TIP)-\d{2} ·", name) and nid not in known:
                r.err(f"[figma-map] frame '{name}' ({nid}) exists in Figma but no wireframe document claims it — add its state row or remove the frame", 4)
            m = re.match(r"(SCR-\d{2}) ·", name)
            section = str(node.get("section", "") or "")
            if m and section and not section.startswith(m.group(1)):
                r.err(f"[figma-map] frame '{name}' ({nid}) sits in section '{section}' — a screen's frames live in its own SCR-NN section (conventions 13.3)", 4)

    def _check_screen_data(self, r):
        """Screen files carry their standard name, state matrix, copy keys and, once drawn, their Figma frames."""
        plan = {scr: name for (_, scr, name) in (self.inventory_rows() or [])}
        names = defaultdict(list)
        for s in self.of_type("SCR"):
            loc = f"{s.file}:{s.line}"
            name = s.fields.get("Name", "").strip()
            if not name:
                r.err(f"[naming] {loc}: {s.id} needs Name: <standard screen name> (conventions 13.3)", 3)
            else:
                names[name.lower()].append(s.id)
                if s.id in plan and plan[s.id] != name:
                    r.err(f"[naming] {loc}: {s.id} Name '{name}' differs from the inventory ('{plan[s.id]}')", 3)
                if len(name.split()) > 3:
                    r.warn(f"[naming] {loc}: {s.id} Name '{name}' is long — one to three words", 3)
            f = self._screen_file(s.id)
            if not f:
                continue
            wfs = self._wf_states(s.id)
            states = {w.id.split(".S-", 1)[1] for w in wfs}
            posts = " or ".join(self.appearances)
            default_w = next((w for w in wfs if w.id.split(".S-", 1)[1] == "default"), None)
            if not default_w:
                r.err(f"[states] {f.rel}: no WF-{s.id}.S-default (declared appearances: {posts})", 3)
            else:
                have_aps = {a.strip().title() for a in clean_enum(default_w.fields.get("Appearance", "")).split(",")}
                for ap in self.appearances:
                    if ap not in have_aps:
                        r.err(f"[states] {f.rel}: WF-{s.id}.S-default has no frame in {ap} (declared: {posts})", 3)
            for w in wfs:
                st = w.id.split(".S-", 1)[1]
                loc = f"{w.file}:{w.line}"
                if st in CHECK_ONLY_STATES:
                    r.err(f"[states] {loc}: '{st}' is a 4c check, not a state — remove the WF.S; the result goes in the Figma review line (conventions 3.2)", 3)
                    continue
                if not STATE_RE.match(st):
                    r.err(f"[states] {loc}: state '{st}' must be lowercase words joined by '-'", 3)
                aps = [a.strip().title() for a in clean_enum(w.fields.get("Appearance", "")).split(",") if a.strip()]
                if not aps:
                    r.err(f"[states] {loc}: {w.id} needs Appearance: <declared appearances>", 3)
                for ap in aps:
                    if ap not in APPEARANCES:
                        r.err(f"[states] {loc}: appearance '{ap}' must be dark or light", 3)
                    elif ap not in self.appearances:
                        r.err(f"[states] {loc}: appearance '{ap}' is not declared in 02-design-direction.md "
                              f"appearances: {', '.join(self.appearances)}", 3)
                frames = [p.strip() for p in w.fields.get("Frame", "").split("|") if p.strip()]
                prefix = f"{s.id} · {name} · "
                if len(self.appearances) > 1:
                    for ap in self.appearances:
                        if not any(fr.startswith(prefix) and fr.endswith(f" · {ap}") for fr in frames):
                            r.err(f"[figma] {loc}: no frame named '{prefix}<State> · {ap}' for {st}/{ap} (conventions 13.3)", 4)
                elif not any(fr.startswith(prefix) for fr in frames):
                    r.err(f"[figma] {loc}: frame '{' | '.join(frames) or '—'}' for {st} must start '{prefix}<State>' (conventions 13.3)", 4)
                nodes = NODE_RE.findall(w.fields.get("Node", ""))
                if len(nodes) < max(1, len(self.appearances)):
                    r.err(f"[figma] {loc}: {st} has no Figma node id for every declared appearance — sync the frame (mobile-screens step 4)", 4)
            if s.surface == "widget" and "placeholder" not in states:
                r.err(f"[states] {f.rel}: a widget screen needs a WF.S-placeholder (redacted / not yet loaded, conventions 3.2)", 3)
            self._check_capability_states(r, s, f, states)
            for x in self._table_dicts(self._section(f, "Copy")):
                key = x.get("key", "")
                if key and not COPY_KEY_RE.match(key):
                    r.err(f"[copy] {f.rel}: key '{key}' must read area.screen.element", 3)
            if not NODE_RE.search(s.fields.get("Figma", "")):
                r.err(f"[figma] {loc}: {s.id} needs Figma: <node id> of its section", 4)
        for key, ids in names.items():
            if len(ids) > 1:
                r.err(f"[naming] {', '.join(ids)} share the name '{key}' — screen names are unique", 3)
        for b in self.of_type("SCR.B"):
            access = clean_enum(b.fields.get("Access", ""))
            if access and not access.startswith(ACCESS_VALUES):
                r.err(f"[field] {b.file}:{b.line}: Access must be free | plus | plus-locked — <behaviour>", 3)
        for f in self.files:
            if f.kind != "wireframe":
                continue
            rows = self._table_dicts(self._section(f, "Figma index"))
            if not any(NODE_RE.search(" ".join(x.values())) for x in rows):
                r.err(f"[figma] {f.rel}: ## Figma index has no row with a node id — sync it (mobile-screens step 4)", 4)

    def _check_capability_states(self, r, s, f, states):
        """Each declared capability and each functional pattern brings its own states (conventions 3.2)."""
        blocks = [it for it in self.items_list if it.type == "SCR.B" and it.id.startswith(s.id + ".")]
        caps = " ".join(it.fields.get("Capability", "") for it in blocks).lower()
        text = " ".join(self._section(f, "Functional blocks")).lower()

        def has(pred):
            return any(pred(x) for x in states)

        def err(msg):
            r.err(f"[states] {f.rel}: {s.id} {msg}", 3)

        if "camera" in caps and not ("permission" in states or has(lambda x: x.startswith("camera-"))):
            err("declares a camera capability but has no permission or camera-* state")
        if ("photo-library" in caps or "photo library" in caps) \
                and not ("permission" in states or has(lambda x: x.startswith("camera-"))):
            err("declares a photo-library capability but has no permission state")
        if any(k in caps for k in ("storage", "persist", "save")):
            if not has(lambda x: "sav" in x):
                err("declares storage/save but has no saving/saved state")
            elif not ("save-error" in states or "error" in states):
                err("declares storage/save but has no save-error or error state for a failed save")
        if "network" in caps and not ({"offline", "error"} & states):
            err("declares a network capability but has no offline or error state")
        if re.search(r"\bsearch(ing|ed)?\b", text) \
                and not has(lambda x: "no-results" in x or x in ("empty", "no-result")):
            err("has a search block but no no-results or empty state")
        if re.search(r"\b(list|grid|collection|feed|gallery|results)\b", text) \
                and not {"loading", "empty", "error"} <= states:
            err("has a list/grid block but is missing loading, empty or error state")

    def _check_direction(self, r):
        """Screens and wireframes are checked against the approved design direction, file by file."""
        dd = next((f for f in self.files if f.kind == "dd"), None)
        if dd:
            declared = self.appearance_values
            if not declared:
                r.err("[appearance] 02-design-direction.md needs appearances: dark, light", 2)
            bad = [v for v in declared if v.strip().title() not in APPEARANCES]
            for v in bad:
                r.err(f"[appearance] 02-design-direction.md: appearances '{v}' is not dark or light", 2)
            if len({v.strip().title() for v in declared}) != len(declared):
                r.err("[appearance] 02-design-direction.md: appearances lists the same value twice", 2)
        for f in self.files:
            layer = {"wireframe": 3}.get(f.kind)
            if not layer:
                continue
            if not any(e.partition("@")[0].strip() == "02-design-direction" for e in f.built_from):
                r.err(f"[direction] {f.rel}: built_from must list 02-design-direction@<version>", layer)
            if "Direction check" in f.headings2:
                ids = {i for line in self._section(f, "Direction check") for i in ID_RE.findall(line)}
                if not any(id_type(i) == "DD" for i in ids):
                    r.err(f"[direction] {f.rel}: ## Direction check cites no DD", layer)
                if not any(re.search(r"Vocabulary:.*PRD §8", line) for line in self._section(f, "Direction check")):
                    r.err(f"[direction] {f.rel}: ## Direction check has no 'Vocabulary: PRD §8' line", layer)

    def _subsection(self, f, heading2, heading3):
        """Lines of `### heading3` inside `## heading2`, or None when absent."""
        out, inside, found = [], False, False
        for line in self._section(f, heading2):
            if line.startswith("### "):
                inside = line[4:].strip() == heading3
                found = found or inside
                continue
            if inside:
                out.append(line)
        return out if found else None

    @staticmethod
    def _table_rows(lines):
        """Cells of each markdown table body row (header and separator skipped)."""
        rows = [[c.strip().strip("`") for c in line.strip().strip("|").split("|")]
                for line in lines if line.strip().startswith("|")]
        return [r for r in rows[1:] if not all(set(c) <= set("-: ") for c in r)]

    def _check_foundations(self, r):
        """Concrete palette, type, spacing and layout values, with contrast computed from the hex values."""
        dd = next((f for f in self.files if f.kind == "dd"), None)
        if not dd:
            return
        tables = {name: self._subsection(dd, "4. Design tokens", name) for name in FOUNDATIONS}
        for name, lines in tables.items():
            if lines is None or not self._table_rows(lines):
                r.err(f"[foundation] 02-design-direction.md has no '### {name}' table under ## 4. Design tokens", 2)
        colors = {}
        for row in self._table_rows(tables["Color palette"] or []):
            if len(row) < 7:
                r.err(f"[foundation] Color palette row needs Token | Role | Light | Dark | Against | Min | Figma → {row[0]}", 2)
                continue
            token, light, dark = row[0], row[2], row[3]
            if not (HEX_RE.fullmatch(light) and HEX_RE.fullmatch(dark)):
                r.err(f"[foundation] Color palette {token}: Light and Dark must be hex values (got '{light}', '{dark}')", 2)
                continue
            if row[6] in ("", "—", "-"):
                r.err(f"[figma] Color palette {token}: the Figma column names no variable", 2)
            colors[token] = (light, dark, row[4], row[5])
        for token, (light, dark, against, minimum) in colors.items():
            if against in ("—", "-", ""):
                continue
            if against not in colors:
                r.err(f"[foundation] Color palette {token}: 'Against' {against} is not a row of the table", 2)
                continue
            try:
                need = float(minimum.rstrip(":1").strip())
            except ValueError:
                r.err(f"[foundation] Color palette {token}: Min must be a number such as 4.5 or 3", 2)
                continue
            for mode, i in (("light", 0), ("dark", 1)):
                ratio = contrast_ratio((light, dark)[i], colors[against][i])
                if ratio + 1e-9 < need:
                    r.err(f"[foundation] Color palette {token} on {against} ({mode}): {ratio:.2f}:1 is under {need}:1", 2)
        for t in self.of_type("TOK"):
            if t.title.startswith(("color.", "color/")) and t.active and t.title not in colors:
                r.err(f"[foundation] {t.id} {t.title} has no row in ### Color palette", 2)
        for row in self._table_rows(tables["Type scale"] or []):
            style = row[1].lstrip(".").replace(" ", "").lower() if len(row) > 1 else ""
            style = canon("role", style, "02-design-direction.md")
            if style not in TEXT_STYLES:
                r.err(f"[foundation] Type scale {row[0]}: '{row[1] if len(row) > 1 else ''}' is not a text role (glossary.md, kind role)", 2)
        last = 0
        for row in self._table_rows(tables["Spacing scale"] or []):
            m = re.match(r"(\d+)", row[1]) if len(row) > 1 else None
            if not m or int(m.group(1)) <= last:
                r.err(f"[foundation] Spacing scale {row[0]}: values must be px and ascending", 2)
                continue
            if int(m.group(1)) % 2:
                r.warn(f"[foundation] Spacing scale {row[0]}: {m.group(1)} px is odd — confirm it in Figma", 2)
            last = int(m.group(1))
        metrics = {row[0].lower(): row[1] for row in self._table_rows(tables["Layout metrics"] or []) if len(row) > 1}
        if tables["Layout metrics"] is not None:
            for name in LAYOUT_METRICS:
                if name.lower() not in metrics:
                    r.err(f"[foundation] Layout metrics has no '{name}' row", 2)
            m = re.match(r"(\d+)", metrics.get("touch target", ""))
            if m and int(m.group(1)) < VOCAB.min_touch_target:
                r.err(f"[foundation] Layout metrics: Touch target must be at least {VOCAB.min_touch_target} px", 2)
        palette = self._subsection(dd, "4. Design tokens", "Imagery palette") or []
        known = {h.lower() for c in colors.values() for h in c[:2]}
        stray = {h.lower() for line in palette for h in HEX_RE.findall(line)} - known
        if colors and stray:
            r.err("[foundation] Imagery palette uses hex values that are not in ### Color palette: " + ", ".join(sorted(stray)), 2)

    def _check_brief(self, r):
        """The Direction brief names every DD, so downstream files and subagents get all of them."""
        dd = next((f for f in self.files if f.kind == "dd"), None)
        if not dd:
            return
        brief = self._subsection(dd, "2. Visual positioning", "Direction brief")
        if brief is None:
            r.err("[direction] 02-design-direction.md has no '### Direction brief' under ## 2. Visual positioning", 2)
            return
        named = {i for line in brief for i in ID_RE.findall(line)}
        missing = [d.id for d in self.of_type("DD") if d.file == dd.rel and d.id not in named]
        if missing:
            r.err("[direction] Direction brief misses " + ", ".join(sorted(missing)) + " — list every DD with its arbitration sentence", 2)

    def _check_proof(self, r):
        """Three proof screens drawn in Figma with the new system, each in Light and Dark (conventions 13.6)."""
        dd = next((f for f in self.files if f.kind == "dd"), None)
        if not dd:
            return
        proof = self._subsection(dd, "2. Visual positioning", "Direction proof")
        if proof is None:
            r.err("[proof] 02-design-direction.md has no '### Direction proof' under ## 2. Visual positioning — "
                  "draw the three proof screens (conventions 13.6)", 2)
            return
        rows = self._table_dicts(proof)
        if len(rows) < PROOF_SCREENS:
            r.err(f"[proof] Direction proof lists {len(rows)} screens — {PROOF_SCREENS} required", 2)
        shown = set()
        for row in rows:
            name = row.get("screen", "").strip() or "—"
            if not any(id_type(i) == "F" for i in ID_RE.findall(row.get("serves", ""))):
                r.err(f"[proof] Direction proof '{name}': Serves must name the F it shows", 2)
            dds = {i for i in ID_RE.findall(row.get("proves", "")) if id_type(i) == "DD"}
            if not dds:
                r.err(f"[proof] Direction proof '{name}': Proves must cite at least one DD", 2)
            shown |= dds
            node_ids = {}
            for ap in self.appearances:
                cell = row.get(ap.lower(), "")
                if not NODE_RE.search(cell):
                    r.err(f"[proof] Direction proof '{name}': no {ap} frame node id", 2)
                    continue
                node_ids[ap] = NODE_RE.search(cell).group(0)
            if len(set(node_ids.values())) != len(node_ids):
                r.err(f"[proof] Direction proof '{name}': " + " and ".join(self.appearances) +
                      f" reuse the same node id ({', '.join(sorted(set(node_ids.values())))}) — "
                      "each appearance is its own frame", 2)
        for d in self.of_type("DD"):
            if d.file == dd.rel and d.id not in shown:
                r.warn(f"[proof] {d.id} is not shown on any proof screen", 2)

    def _check_naming(self, r):
        """One file per screen: 03-wireframes/WF-SCR-NN-<slug>.md, the slug taken from the screen Name."""
        for f in self.files:
            if f.kind != "wireframe":
                continue
            m = re.match(r"WF-SCR-(\d{2})(?:-(.+))?\.md$", os.path.basename(f.rel))
            if not m:
                continue
            scr = next((it for it in self.items_list if it.file == f.rel and it.type == "SCR"), None)
            if not scr:
                continue
            slug = re.sub(r"[^a-z0-9]+", "-", scr.fields.get("Name", "").lower()).strip("-")
            if slug and m.group(2) != slug:
                r.err(f"[naming] {f.rel}: rename to 03-wireframes/WF-SCR-{m.group(1)}-{slug}.md (slug from the screen Name)", 4)

    def _check_assets(self, r):
        """Image assets: a Source and one spec line per AST; generated ones carry copy-ready prompts that state the palette and screen ground."""
        for a in self.of_type("AST"):
            loc = f"{a.file}:{a.line}"
            source = a.fields.get("Source", "").strip()
            figma = source.startswith("figma")
            if not (source == "generated" or (figma and NODE_RE.search(source))):
                r.err(f"[asset] {loc}: {a.id} needs Source: figma <node id> | generated", 4)
            spec = a.fields.get("Spec", "")
            parts = [p.strip() for p in spec.split("·")]
            if set(a.fields) - {"Spec", "Source"} or len(parts) != 3:
                r.err(f"[asset] {loc}: {a.id} needs one line `<aspect> · <size> · SCR-NN` under its Source", 4)
            else:
                if figma and not FREE_ASPECT_RE.match(parts[0]):
                    r.err(f"[asset] {loc}: aspect '{parts[0]}' must read W:H", 4)
                elif not figma and parts[0] not in AST_ASPECTS:
                    r.err(f"[asset] {loc}: aspect '{parts[0]}' is invalid ({' | '.join(sorted(AST_ASPECTS))})", 4)
                unit = re.search(r"\b(px|pt)\b", parts[1])
                if not unit or not re.search(r"@3x|3×", parts[1]):
                    r.err(f"[asset] {loc}: {a.id} size needs px and the 3× pixel size, e.g. `120 px (3× 360 px)`", 4)
                elif unit.group(1) == "pt":
                    note_deprecated("unit", "pt", "px", loc)
                if not any(id_type(i) == "SCR" for i in ID_RE.findall(parts[2])):
                    r.err(f"[asset] {loc}: {a.id} must name the SCR-NN it appears on", 4)
            if figma:
                continue
            for block in AST_BLOCKS:
                if not a.blocks.get(block):
                    r.err(f"[asset] {loc}: {a.id} is missing its ```{block} block", 4)
            m = TRANSPARENCY_RE.search(a.blocks.get("prompt", ""))
            if m:
                r.err(f"[asset] {loc}: {a.id} prompt asks for '{m.group(0)}' in words — paint the solid Ground hex; transparency is a generator setting", 4)
            if a.blocks.get("prompt") and not COVERAGE_RE.search(a.blocks["prompt"]):
                r.err(f"[asset] {loc}: {a.id} prompt states no coverage — say how much of the frame the art fills (e.g. 'spans 90 percent of the width') or which edges crop it", 4)
        onboarding = {s.id for s in self.of_type("SCR") if clean_enum(s.fields.get("Kind", "")) == "onboarding"}
        for f in self.files:
            if f.kind != "wireframe":
                continue
            slots = [line for line in self._section(f, "Content slots") if IMAGE_SLOT_RE.search(line)]
            for line in slots:
                if not any(id_type(i) == "AST" for i in ID_RE.findall(line)):
                    r.err(f"[asset] {f.rel}: image slot without an AST-NN → \"{line.strip()[:60]}\"", 4)
                m = SURFACE_RE.search(line)
                if not m:
                    r.err(f"[asset] {f.rel}: image slot without a surface code (surface: <code> from mobile-app-imagery) → \"{line.strip()[:60]}\"", 4)
                elif m.group(1).lower() not in SURFACES:
                    r.err(f"[asset] {f.rel}: unknown surface '{m.group(1)}' — use a code from mobile-app-imagery surfaces.md", 4)
            m = re.match(r"WF-SCR-(\d{2})", os.path.basename(f.rel))
            if m and f"SCR-{m.group(1)}" in onboarding and not slots:
                r.warn(f"[asset] {f.rel}: onboarding wireframe has no image slot — check the archetype's image need", 4)
        assets = next((f for f in self.files if f.kind == "assets"), None)
        dd = next((f for f in self.files if f.kind == "dd"), None)
        if assets:
            palette = self._subsection(dd, "4. Design tokens", "Imagery palette") if dd else None
            allowed = {h.lower() for line in (palette or []) for h in HEX_RE.findall(line)}
            generated = [a for a in self.of_type("AST") if a.fields.get("Source", "").strip() == "generated"]
            used = {h.lower() for a in generated for b in AST_BLOCKS for h in HEX_RE.findall(a.blocks.get(b, ""))}
            if used and palette is None:
                r.err("[asset] 04-screens/_assets.md uses hex values but 02-design-direction.md has no '### Imagery palette' under ## 4. Design tokens", 4)
            elif used - allowed:
                r.err("[asset] 04-screens/_assets.md uses hex values outside the confirmed Imagery palette: " + ", ".join(sorted(used - allowed)), 4)
            # Every generated prompt names the screen background it sits on, so the image matches the app.
            grounds = {h.lower() for line in palette or [] for h in GROUND_RE.findall(line)}
            for a in generated:
                loc = f"{a.file}:{a.line}"
                prompt = {h.lower() for h in HEX_RE.findall(a.blocks.get("prompt", ""))}
                if a.blocks.get("prompt") and not prompt:
                    r.err(f"[asset] {loc}: {a.id} prompt names no hex colour — state the palette hex values", 4)
                elif prompt and grounds and not prompt & grounds:
                    r.err(f"[asset] {loc}: {a.id} prompt does not name the screen ground ({', '.join(sorted(grounds))})", 4)

    def inventory_plan(self):
        """F mapped to screens in _inventory.md (lines holding both F-xx and SCR-xx)."""
        planned = defaultdict(set)
        inv = next((f for f in self.files if f.kind == "inventory"), None)
        if not inv:
            return planned
        for line in inv.lines:
            ids = ID_RE.findall(line)
            scr = [i for i in ids if id_type(i) == "SCR"]
            for i in ids:
                if id_type(i) == "F":
                    planned[i].update(scr)
        return planned

    def _check_screen_kinds(self, r):
        """iPhone order, read from the inventory Order column: splash (optional) → onboarding (7–13, consecutive) → home (one) → other main screens."""
        by_kind = defaultdict(list)
        for s in self.of_type("SCR"):
            kind = clean_enum(s.fields.get("Kind", "main")) or "main"
            if kind not in SCR_KINDS:
                r.err(f"[field] {s.file}:{s.line}: Kind '{kind}' is invalid (main | home | splash | onboarding)", 3)
                continue
            if kind != "main" and s.surface != BASE_TARGET:
                r.err(f"[order] {s.file}:{s.line}: Kind: {kind} is only allowed on Surface: {BASE_TARGET}", 3)
                continue
            if s.surface == BASE_TARGET:
                by_kind[kind].append(s)
        if not any(by_kind.values()):
            return
        rows = self.inventory_rows()
        if rows is None:
            r.err("[order] 03-wireframes/_inventory.md needs a '## Screen inventory' table with Order and Name columns", 3)
            return
        order = {scr: o for (o, scr, _) in rows}
        seen_orders, prev_order = set(), None
        for (o, scr, _) in rows:
            if o in seen_orders:
                r.err(f"[order] 03-wireframes/_inventory.md: Order {o} is used twice (latest: {scr}) — Order values are unique (conventions 12)", 3)
            seen_orders.add(o)
            if prev_order is not None and o < prev_order:
                r.err(f"[order] 03-wireframes/_inventory.md: {scr} has Order {o} after Order {prev_order} — rows must be written in increasing Order (conventions 12)", 3)
            prev_order = o
        for s in (x for k in by_kind.values() for x in k):
            if s.id not in order:
                r.err(f"[order] {s.file}:{s.line}: {s.id} has no row in the inventory's ## Screen inventory table", 3)
        pos = lambda x: order.get(x.id, 10 ** 6)
        seq = sorted((x for k in by_kind.values() for x in k), key=pos)
        splash, onb, home, main = (sorted(by_kind[k], key=pos) for k in ("splash", "onboarding", "home", "main"))
        if len(splash) > 1:
            r.err(f"[order] {len(splash)} splash screens (" + ", ".join(x.id for x in splash) + "); at most 1", 3)
        if splash and seq[0] is not splash[0]:
            r.err(f"[order] the splash {splash[0].id} must be the first row of the inventory", 3)
        if not ONBOARDING_MIN <= len(onb) <= ONBOARDING_MAX:
            r.err(f"[onboarding] {len(onb)} onboarding screens — {ONBOARDING_MIN}–{ONBOARDING_MAX} required (mobile-onboarding)", 3)
        first = min(len(splash), 1)
        if [x.id for x in seq[first:first + len(onb)]] != [x.id for x in onb]:
            r.err("[order] onboarding screens must follow each other in the inventory, right after the splash", 3)
        if not home:
            r.err("[order] no iPhone screen has Kind: home — the first screen after onboarding is the home", 3)
            return
        if len(home) > 1:
            r.err("[order] " + ", ".join(x.id for x in home) + " all have Kind: home; exactly one is allowed", 3)
        want = first + len(onb)
        if len(seq) <= want or seq[want] is not home[0]:
            r.err(f"[order] home {home[0].id} must be the inventory row right after the last onboarding screen", 3)
        for s in main:
            if pos(s) < pos(home[0]):
                r.err(f"[order] main screen {s.id} comes before home {home[0].id} in the inventory", 3)

    def _check_coverage(self, r):
        self._check_screen_kinds(r)
        no_screen_files = not self.of_type("SCR", active_only=False)
        planned = self.inventory_plan()
        for f in self.of_type("F"):
            if clean_enum(f.fields.get("Priority", "")) in ("Must", "Should"):
                kids = [c for c in self.children.get(f.id, ()) if id_type(c) in ("SCR", "SCR.B")]
                if no_screen_files and planned.get(f.id):
                    kids = list(planned[f.id])
                if not kids:
                    r.err(f"[coverage] {f.id} ({f.fields.get('Priority')}) has no screen serving it", 3)
        for s in self.of_type("SCR"):
            if ("WF-" + s.id) not in self.by_id:
                r.err(f"[coverage] {s.id} has no wireframe WF-{s.id}", 4)
        wf_refs = set()
        for w in self.of_type("WF"):
            wf_refs |= set(w.trace) | w.body_refs
        for t in ("DD", "TOK"):
            for d in self.of_type(t):
                if d.id not in wf_refs:
                    r.warn(f"[coverage] {d.id} is not used by any wireframe", 4)
        for b in self.of_type("SCR.B"):
            if clean_enum(b.fields.get("Static", "")).lower() == "true":
                continue
            if not [c for c in self.children.get(b.id, ()) if id_type(c) == "FR"]:
                r.err(f"[coverage] {b.id} has no FR (mark Static: true if the block is static)", 6)
        fr_refs = set()
        for it in self.of_type("FR") + self.of_type("FR.AC"):
            fr_refs |= set(it.trace) | it.body_refs
        for s in self.of_type("SCR"):
            if ("WF-" + s.id) not in self.by_id:
                continue
            for st in sorted(self._screen_states(s.id)):
                wid = f"WF-{s.id}.S-{st}"
                if wid not in self.by_id:
                    r.err(f"[coverage] {s.id} state '{st}' has no {wid} in its wireframe", 4)
                elif st != "default" and wid not in fr_refs:
                    r.err(f"[coverage] {wid} has no FR saying when it shows and how the user leaves it — name {wid} in the FR or an AC", 6)
        for t in ("FBK", "TIP"):
            for x in self.of_type(t):
                if x.id not in fr_refs:
                    r.err(f"[coverage] {x.id} has no FR (trigger, copy and dismissal) — name {x.id} in the FR", 6)
        for f in self.of_type("F"):
            if clean_enum(f.fields.get("Priority", "")) in ("Must", "Should"):
                if not any(id_type(d) == "FR" for d in self.descendants(f.id)):
                    r.err(f"[coverage] {f.id} ({f.fields.get('Priority')}) has no FR — no logic makes the feature work", 6)
        for fr in self.of_type("FR"):
            if not any(x.startswith(fr.id + ".AC") for x in self.by_id):
                r.err(f"[coverage] {fr.id} has no acceptance criterion ({fr.id}.AC1)", 6)
        for n in self.of_type("NFR"):
            if clean_enum(n.fields.get("Behaviour", "")).lower() == "none":
                continue
            if n.id not in fr_refs:
                r.warn(f"[coverage] {n.id} is named by no FR — make it testable or declare 'Behaviour: none'", 6)
        for fr in self.of_type("FR"):
            if not [c for c in self.children.get(fr.id, ()) if id_type(c) == "PH.T"]:
                r.err(f"[coverage] {fr.id} has no task in the roadmap", 7)
        if self.of_type("PH.T"):
            for s in self.of_type("SCR"):
                related = {s.id} | {x for x in self.by_id if x.startswith(s.id + ".B")}
                frs = {c for x in related for c in self.children.get(x, ()) if id_type(c) == "FR"}
                if not any(id_type(c) == "PH.T" for x in related | frs for c in self.children.get(x, ())):
                    r.warn(f"[coverage] {s.id} has no roadmap task (directly or through the FRs of its blocks)", 7)
        if self.of_type("PH.T"):
            for c in self.of_type("CMP"):
                if not [x for x in self.children.get(c.id, ()) if id_type(x) == "PH.T"]:
                    r.warn(f"[coverage] {c.id} has no task in the roadmap", 7)

    def _check_flows(self, r):
        edges = self.of_type("FL.E")
        fr_refs = set()
        for it in self.of_type("FR") + self.of_type("FR.AC"):
            fr_refs |= set(it.trace) | it.body_refs
        screens = {s.id for s in self.of_type("SCR")}
        # Widget and extension surfaces are entered by the system, not by navigation.
        roots = {s.id for s in self.of_type("SCR")
                 if s.surface == "widget" or s.surface.startswith("extension:")}
        in_edge = set()
        out = defaultdict(set)
        incoming_nav = defaultdict(set)
        modal_in = set()
        starts = set(roots)
        for e in edges:
            frm = e.fields.get("From", "").strip().strip("`")
            to = e.fields.get("To", "").strip().strip("`")
            nav = canon("nav", clean_enum(e.fields.get("Nav", "")), f"{e.file}:{e.line}")
            in_edge.update([frm, to])
            if frm.startswith("ENTRY:"):
                starts.add(to)
            else:
                out[frm].add(to)
                if nav == "modal":
                    modal_in.add(to)
            incoming_nav[to].add(nav)
            entry = frm[len("ENTRY:"):] if frm.startswith("ENTRY:") else ""
            data, cond = self.edge_payload(e)
            why = self.edge_fr_reason(e, data, cond)
            if why and e.id not in fr_refs and \
                    not [c for c in self.children.get(e.id, ()) if id_type(c) == "FR"]:
                r.err(f"[coverage] {e.id} ({why}) has no FR — "
                      "say what data arrives and which stack is built", 6)
        for s in sorted(screens):
            if s not in in_edge:
                r.err(f"[flow] {s} is not part of any FL.E edge", 5)
        if self.layer >= 5 and edges and not (starts - roots):
            r.err("[flow] no edge starts from ENTRY:<name>", 5)
        seen, stack = set(starts), list(starts)
        while stack:
            cur = stack.pop()
            for nxt in out.get(cur, ()):
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        for s in sorted(screens & in_edge - seen):
            r.err(f"[flow] {s} is not reachable from any entry point", 5)
        for s in sorted(screens):
            if incoming_nav[s] & {"modal-full", "replace"} and not out.get(s):
                r.err(f"[flow] {s} is entered by {'/'.join(sorted(incoming_nav[s] & {'modal-full', 'replace'}))} but has no outgoing edge (dead end)", 5)
        for s in sorted(screens & modal_in):
            if not out.get(s):
                r.err(f"[flow] {s} is entered by modal but has no outgoing edge (add its dismiss edge)", 5)
        for fl in self.of_type("FL"):
            if not [x for x in self.by_id if x.startswith(fl.id + ".E")]:
                r.err(f"[flow] {fl.id} has no edges", 5)
        if edges:
            for f in self.of_type("F"):
                if clean_enum(f.fields.get("Priority", "")) in ("Must", "Should") and \
                        not [c for c in self.children.get(f.id, ()) if id_type(c) == "FL"]:
                    r.warn(f"[flow] {f.id} ({f.fields.get('Priority')}) has no FL — which journey uses it?", 5)
        pairs = {(e.fields.get("From", "").strip().strip("`"), e.fields.get("To", "").strip().strip("`")) for e in edges}
        for w in self.of_type("WF"):
            src = w.id[len("WF-"):]
            f = next((x for x in self.files if x.rel == w.file), None)
            if not f:
                continue
            for row in self._table_dicts(self._section(f, "Interactions")):
                for dest in ID_RE.findall(row.get("result", "")):
                    if id_type(dest) == "SCR" and dest != src and (src, dest) not in pairs:
                        r.err(f"[flow] {w.file}: interaction '{row.get('control', '?')}' opens {dest} but no FL.E goes {src} → {dest}", 5)

    @staticmethod
    def edge_fr_reason(e, data=None, cond=None):
        """Why an edge needs an FR: 'open-app', 'ENTRY:x', 'carries data', 'condition' — else None.

        Data and Condition are bullet fields in 05-flows.md, so the caller passes what it read
        from the item body when the header block does not carry them.
        """
        nav = canon("nav", clean_enum(e.fields.get("Nav", "")), f"{e.file}:{e.line}")
        frm = e.fields.get("From", "").strip().strip("`")
        entry = canon("entry", frm[len("ENTRY:"):], f"{e.file}:{e.line}") if frm.startswith("ENTRY:") else ""
        if nav == "open-app":
            return "open-app"
        if entry in DATA_ENTRIES:
            return "ENTRY:" + entry
        raw_data = data if data is not None else e.fields.get("Data", "")
        raw_cond = cond if cond is not None else e.fields.get("Condition", "")
        if clean_enum(raw_data).lower() not in NONE_VALUES:
            return "carries data"
        if clean_enum(raw_cond).lower() not in NONE_VALUES:
            return "condition"
        return None

    def edge_payload(self, e):
        """(Data, Condition) of an edge, from its header block or its bullet list."""
        text = self._item_text(e)

        def pick(key):
            if key in e.fields:
                return e.fields[key]
            m = re.search(r"(?m)^\s*[-*]\s*" + key + r":\s*(.*?)\s*$", text, re.IGNORECASE)
            return m.group(1) if m else ""
        return pick("Data"), pick("Condition")

    def _item_text(self, it):
        """Body text of one item, from its heading to the next heading of the same or a higher level."""
        f = next((x for x in self.files if x.rel == it.file), None)
        if not f:
            return ""
        lines, out = f.lines, []
        for idx in range(it.line, len(lines)):
            m = HEADING_RE.match(lines[idx])
            if m and len(m.group(1)) <= it.level:
                break
            out.append(lines[idx])
        return "\n".join(out)

    def _mermaid_blocks(self, f, heading):
        """Fenced ```mermaid blocks of a `## heading` section: [(line number, text)]."""
        lines, out, inside, idx = f.lines, [], False, 0
        while idx < len(lines):
            line = lines[idx]
            if line.startswith("## "):
                inside = line[3:].strip() == heading
                idx += 1
                continue
            if inside and line.lstrip().startswith("```"):
                info = line.strip()[3:].strip().lower()
                close = idx + 1
                while close < len(lines) and not lines[close].lstrip().startswith("```"):
                    close += 1
                if info == MERMAID_FENCE:
                    out.append((idx + 1, "\n".join(lines[idx + 1:close])))
                idx = close + 1
                continue
            idx += 1
        return out

    def _check_diagram(self, r, f, heading, need, label, layer=6):
        """A logic map in mermaid, every node labelled with a real ID, showing everything the file drives."""
        blocks = self._mermaid_blocks(f, heading)
        if not blocks:
            r.err(f"[diagram] {f.rel}: needs a ```mermaid block under ## {heading} — draw the map "
                  f"(conventions 13.7)", layer)
            return
        shown = set()
        for ln, text in blocks:
            first = next((x for x in text.splitlines() if x.strip()), "")
            if not MERMAID_RE.match(first):
                r.err(f"[diagram] {f.rel}:{ln}: the mermaid block must start with "
                      f"flowchart | graph | stateDiagram | erDiagram", layer)
            ids = set(ID_RE.findall(text))
            for i in sorted(ids):
                if i not in self.by_id:
                    r.err(f"[diagram] {f.rel}:{ln}: {i} is not defined in the spec — "
                          f"label every node with a real ID", layer)
            shown |= ids
        missing = sorted(need - shown)
        if missing:
            r.err(f"[diagram] {f.rel}: the map does not show {', '.join(missing)} — {label} "
                  f"must appear (conventions 13.7)", layer)

    def _check_logic(self, r):
        """Layer 6: every FR declares the data it touches and every logic file carries its map (13.7)."""
        cited = set()
        for fr in self.of_type("FR"):
            text = self._item_text(fr)
            loc = f"{fr.file}:{fr.line}"
            raw = fr.fields.get("Data")
            if raw is None:
                r.err(f"[data] {loc}: {fr.id} needs a 'Data: DM-NN' line (or 'Data: none') — "
                      f"the model must hold what the requirement writes", 6)
            else:
                val = clean_enum(raw).lower()
                if val in NONE_VALUES:
                    if PERSIST_RE.search(text):
                        r.warn(f"[data] {loc}: {fr.id} says Data: none but the requirement persists "
                               f"something — name the DM it writes", 6)
                else:
                    ids = ID_RE.findall(raw)
                    if not ids:
                        r.err(f"[data] {loc}: {fr.id} Data must name DM ids or 'none'", 6)
                    for i in ids:
                        if i not in self.by_id:
                            r.err(f"[data] {loc}: {fr.id} Data names {i}, which is not defined", 6)
                        elif id_type(i) != "DM":
                            r.err(f"[data] {loc}: {fr.id} Data must name DM ids, not {i}", 6)
                        else:
                            cited.add(i)
            clause = len(re.findall(r"(?m)^\s*(?:WHEN|WHILE|IF|WHERE)\b", text))
            if clause > 1:
                r.warn(f"[ears] {loc}: {fr.id} carries {clause} conditional clauses — one behaviour per FR, "
                       f"split it so the roadmap can assign it", 6)
        for dm in self.of_type("DM"):
            if dm.id not in cited:
                r.warn(f"[data] {dm.file}:{dm.line}: {dm.id} is defined but no FR lists it in Data: — "
                       f"which behaviour writes it?", 6)
        for f in self.files:
            if f.kind != "fr":
                continue
            need = set()
            for it in self.of_type("FR"):
                if it.file != f.rel:
                    continue
                need.add(it.id)
                need |= {i for i in it.trace if id_type(i) in ("SCR.B", "FL.E", "WF.S", "DM")}
                need |= {i for i in it.body_refs if id_type(i) in ("FL.E", "WF.S", "DM")}
            self._check_diagram(r, f, "Logic diagram", need,
                                "every FR of this group and the states, edges and data it names")
        dm = next((f for f in self.files if f.kind == "datamodel"), None)
        if dm:
            self._check_diagram(r, dm, "Diagram", {d.id for d in self.of_type("DM")}, "every DM")

    def _check_pin_gate(self, r):
        """Layer 6+ files may only build on approved upstream files (mobile-logic, Before you start 3)."""
        for f in self.files:
            layer = KIND_LAYER.get(f.kind, 0)
            if layer < 6:
                continue
            for entry in f.built_from:
                name, _, ver = entry.partition("@")
                up = self.file_by_spec.get(name.strip())
                if up is None or up.status == "approved":
                    continue
                r.err(f"[gate] {f.rel}: built from {name.strip()}@{ver or '?'} which is "
                      f"{up.status or 'without status'} — approve the upstream layer first "
                      f"(mobile-logic, Before you start 3)", layer)

    @staticmethod
    def _todo_token(cell):
        """First token of a figma-todo status cell: the status vocabulary is open|done (conventions 13.5)."""
        parts = [p for p in re.split(r"[\s—–·|/]+", clean_enum(cell or "")) if p]
        return parts[0].lower() if parts else ""

    def readiness(self):
        """Go/no-go for building: [(condition, ok, [reasons])]. Used by `trace.py ready`."""
        out = []

        def add(label, reasons):
            out.append((label, not reasons, reasons))

        rep = self.check()
        add("no trace errors", [e for e in rep.errors])
        add("every spec file approved", [f"{f.rel}: {f.status or 'no status'}" for f in self.files
                                         if KIND_LAYER.get(f.kind, 0) > 0 and f.status != "approved"])
        add("no open change request", [cr.id for cr in self.of_type("CR", active_only=False)
                                       if clean_enum(cr.fields.get("Status", "")) == "open"])
        todo = next((f for f in self.files if f.kind == "figmatodo"), None)
        open_rows = []
        if todo:
            for row in self._table_rows(self._section(todo, "To draw")):
                if len(row) >= 4 and self._todo_token(row[3]) == "open":
                    open_rows.append(f"{row[0]} · {row[1]}")
                elif len(row) >= 4 and self._todo_token(row[3]) not in ("done",):
                    open_rows.append(f"{row[0]} · {row[1]} (status must be open|done, is '{row[3]}')")
        add("Figma has drawn every open row", open_rows)
        add("every Must/Should feature reaches an FR",
            [f"{f.id} ({f.fields.get('Priority', '?')}) has no FR" for f in self.of_type("F")
             if clean_enum(f.fields.get("Priority", "")) in ("Must", "Should")
             and not any(id_type(d) == "FR" for d in self.descendants(f.id))])
        add("every interactive block has an FR",
            [b.id for b in self.of_type("SCR.B")
             if clean_enum(b.fields.get("Static", "")).lower() != "true"
             and not any(id_type(c) == "FR" for c in self.children.get(b.id, ()))])
        fr_refs = set()
        for it in self.of_type("FR") + self.of_type("FR.AC"):
            fr_refs |= set(it.trace) | it.body_refs
        states = []
        for s in self.of_type("SCR"):
            for st in sorted(self._screen_states(s.id)):
                wid = f"WF-{s.id}.S-{st}"
                if wid not in self.by_id:
                    states.append(f"{s.id} state '{st}': no {wid}")
                elif st != "default" and wid not in fr_refs:
                    states.append(f"{wid}: no FR says when it shows or how the user leaves it")
        add("every state has a wireframe state and an FR", states)
        add("every feedback, tip and toast has an FR",
            [x.id for t in ("FBK", "TIP") for x in self.of_type(t) if x.id not in fr_refs])
        edges = []
        for e in self.of_type("FL.E"):
            why = self.edge_fr_reason(e, *self.edge_payload(e))
            if why and not [c for c in self.children.get(e.id, ()) if id_type(c) == "FR"] \
                    and e.id not in fr_refs:
                edges.append(f"{e.id} ({why}) has no FR")
        add("every edge that carries data or a condition has an FR", edges)
        add("every FR has an acceptance criterion",
            [fr.id for fr in self.of_type("FR") if not any(x.startswith(fr.id + ".AC") for x in self.by_id)])
        add("every NFR is made testable",
            [n.id for n in self.of_type("NFR")
             if clean_enum(n.fields.get("Behaviour", "")).lower() != "none" and n.id not in fr_refs])
        add("every FR declares the data it touches (Data:)",
            [fr.id for fr in self.of_type("FR") if "Data" not in fr.fields])
        add("every logic file carries a mermaid map",
            [f"{f.rel}: no mermaid block" for f in self.files
             if f.kind in ("fr", "datamodel")
             and not self._mermaid_blocks(f, "Logic diagram" if f.kind == "fr" else "Diagram")])
        if not self.of_type("PH"):
            add("the roadmap assigns every FR a task", ["07-roadmap.md has no phases — run mobile-roadmap"])
        else:
            add("the roadmap assigns every FR a task",
                [fr.id for fr in self.of_type("FR")
                 if not any(id_type(c) == "PH.T" for c in self.children.get(fr.id, ()))])
        add("no stale or over-claimed built_from",
            [f"{f.rel}: {n}@{v} but {n} is {c}" for (f, n, v, c, _) in self.pin_issues()])
        return out

    def _check_roadmap(self, r):
        phases = sorted(self.of_type("PH"), key=lambda p: id_number(p.id))
        if self.layer >= 7 and len(phases) < MIN_PHASES:
            r.err(f"[roadmap] only {len(phases)} phases, at least {MIN_PHASES} required", 7)
        for p in phases:
            deps = ID_RE.findall(p.fields.get("Depends", ""))
            for d in deps:
                if d not in self.by_id:
                    continue
                if id_type(d) != "PH" or id_number(d) >= id_number(p.id):
                    r.err(f"[roadmap] {p.id} Depends: {d} — may only depend on a lower-numbered phase", 7)
            if not [x for x in self.by_id if x.startswith(p.id + ".T")]:
                r.err(f"[roadmap] {p.id} has no tasks", 7)
        ranked = [(p, release_rank(p.fields.get("Release", ""))) for p in phases]
        ranked = [(p, k) for (p, k) in ranked if k is not None]
        for (a, ka), (b, kb) in zip(ranked, ranked[1:]):
            if kb < ka:
                r.err(f"[roadmap] {b.id} ({clean_enum(b.fields.get('Release'))}) comes after {a.id} ({clean_enum(a.fields.get('Release'))}) — order phases by release", 7)
        if not phases:
            return
        todo = next((f for f in self.files if f.kind == "figmatodo"), None)
        if todo:
            for row in self._table_rows(self._section(todo, "To draw")):
                if len(row) >= 4 and self._todo_token(row[3]) not in ("open", "done"):
                    r.err(f"[figma-todo] {todo.rel}: '{row[0]}' status must be open|done (first word of the cell), is '{row[3]}' — planned/closed are not statuses (conventions 13.5)", 7)
                elif len(row) >= 4 and self._todo_token(row[3]) == "open":
                    r.err(f"[figma-todo] {todo.rel}: '{row[0]} · {row[1]}' is still open — Figma must draw it (mobile-screens) before the roadmap (conventions 13.5)", 7)
        phase_release = {p.id: clean_enum(p.fields.get("Release", "")) for p in phases}
        for f in self.of_type("F"):
            if clean_enum(f.fields.get("Release", "")) != "MVP":
                continue
            rels = {phase_release.get(id_container(t)) for t in self.descendants(f.id) if id_type(t) == "PH.T"}
            if rels and "MVP" not in rels:
                r.warn(f"[release] {f.id} ships in MVP but its tasks only sit in {', '.join(sorted(x for x in rels if x))} phases", 7)
        tasks = self.of_type("PH.T")
        for t in self.optional_targets:
            hits = [x for x in tasks if any(
                (id_type(a) == "SCR" and self.by_id.get(a) and self.by_id[a].surface == t) or
                (id_type(a) == "F" and self.by_id.get(a) and t in self.by_id[a].targets)
                for a in self.ancestors(x.id))]
            if not hits:
                r.warn(f"[target] '{t}' has no roadmap task", 7)

    def _check_fanin(self, r):
        counts = defaultdict(lambda: defaultdict(int))
        totals = defaultdict(int)
        for it in self.by_id.values():
            if not it.active or not it.trace:
                continue
            totals[it.type] += 1
            for p in set(it.trace):
                counts[p][it.type] += 1
        for p, per in counts.items():
            for t, n in per.items():
                if totals[t] >= 6 and n / totals[t] >= 0.6:
                    r.warn(f"[token tracing?] {n}/{totals[t]} {t} items all trace to {p} — re-check each Trace line")

    def _check_cr(self, r):
        for cr in self.of_type("CR", active_only=False):
            if clean_enum(cr.fields.get("Status", "")) != "open":
                continue
            for a in ID_RE.findall(cr.fields.get("Affects", "")):
                it = self.by_id.get(a)
                if not it:
                    continue
                f = next((x for x in self.files if x.rel == it.file), None)
                if f and f.status == "approved":
                    r.err(f"[CR] {cr.id} is open and affects {a} in approved file {f.rel} — resolve it before approving", KIND_LAYER.get(f.kind, 0))


# ---------------------------------------------------------------- output files

def esc(s):
    return s.replace("|", "\\|")


def write_registry(m, report):
    stale = {f.rel: (name, ver, cur) for (f, name, ver, cur) in m.stale_files()}
    out = ["# Registry", "",
           f"> Generated by mobile-trace on {date.today().isoformat()}. **Do not edit by hand.**", "",
           f"Market: {m.market_mode} · Targets: {', '.join(m.targets)}", "",
           "## Files", "",
           "| File | Version | Status | Built from | Drift |", "|---|---|---|---|---|"]
    for f in m.files:
        if f.kind is None:
            continue
        drift = ""
        if f.rel in stale:
            name, ver, cur = stale[f.rel]
            drift = f"⚠️ {name} {ver}→{cur}"
        ver = f.fm.get("version", "") if f.fm else ""
        out.append(f"| `{f.rel}` | {ver} | {f.status or '—'} | {', '.join(f.built_from) or '—'} | {drift} |")
    out += ["", "## IDs", "",
            f"Total: {len(m.by_id)} IDs · Errors: {len(report.errors)} · Warnings: {len(report.warnings)}", "",
            "| ID | Type | Title | Location | Status | Trace |", "|---|---|---|---|---|---|"]

    def sort_key(i):
        it = m.by_id[i]
        return (LAYER.get(it.type, 9), it.file, it.line)

    for iid in sorted(m.by_id, key=sort_key):
        it = m.by_id[iid]
        trace = ", ".join(it.trace)
        if it.type == "FL.E":
            trace = f"{it.fields.get('From', '?')} → {it.fields.get('To', '?')} ({clean_enum(it.fields.get('Nav', '?'))})"
        out.append(f"| `{iid}` | {it.type} | {esc(it.title)} | {it.file}:{it.line} | {it.status} | {esc(trace)} |")
    with open(os.path.join(m.spec_dir, "00-registry.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")


def write_matrix(m, report):
    def containers(ids, base_type, sub_type):
        res = set()
        for i in ids:
            ty = id_type(i)
            if ty == base_type:
                res.add(i)
            elif ty == sub_type:
                res.add(id_container(i))
        return res

    out = ["# Traceability Matrix", "",
           f"> Generated by mobile-trace on {date.today().isoformat()}. **Do not edit by hand.**", "",
           f"Checked up to layer: {m.layer:02d}", "",
           "## Features → full chain", "",
           "| F | Priority | Release | Target | SCR | WF | FL | FR | PH |",
           "|---|---|---|---|---|---|---|---|---|"]
    for f in sorted(m.of_type("F", active_only=False), key=lambda x: x.id):
        d = m.descendants(f.id)
        scr = containers(d, "SCR", "SCR.B")
        wf = {i for i in d if id_type(i) == "WF"} | {"WF-" + s for s in scr if ("WF-" + s) in m.by_id}
        fl = containers(d, "FL", "FL.E")
        frs = {i for i in d if id_type(i) == "FR"}
        ph = containers(d, "PH", "PH.T")
        cell = lambda s: ", ".join(sorted(s)) or "—"
        name = f.id + ("" if f.active else " ~~deprecated~~")
        out.append(f"| {name} · {esc(f.title)} | {clean_enum(f.fields.get('Priority', '—'))} | "
                   f"{clean_enum(f.fields.get('Release', '—'))} | {', '.join(f.targets)} | "
                   f"{cell(scr)} | {cell(wf)} | {cell(fl)} | {cell(frs)} | {cell(ph)} |")

    out += ["", "## Coverage", "", "| Check | Pass | Total | % |", "|---|---|---|---|"]

    def row(label, ok, total, layer):
        if layer > m.layer:
            out.append(f"| {label} | — | — | not yet applied |")
        else:
            pct = f"{(100 * ok // total) if total else 100}%"
            out.append(f"| {label} | {ok} | {total} | {pct} |")

    must = [f for f in m.of_type("F") if clean_enum(f.fields.get("Priority", "")) in ("Must", "Should")]
    row("Must/Should F with a screen", sum(1 for f in must if any(id_type(c) in ("SCR", "SCR.B") for c in m.children.get(f.id, ()))), len(must), 3)
    scrs = m.of_type("SCR")
    row("SCR with a wireframe", sum(1 for s in scrs if "WF-" + s.id in m.by_id), len(scrs), 4)
    edge_scr = set()
    for e in m.of_type("FL.E"):
        edge_scr.update([e.fields.get("From", "").strip("` "), e.fields.get("To", "").strip("` ")])
    row("SCR in a flow", sum(1 for s in scrs if s.id in edge_scr), len(scrs), 5)
    blocks = [b for b in m.of_type("SCR.B") if clean_enum(b.fields.get("Static", "")).lower() != "true"]
    row("SCR.B with an FR", sum(1 for b in blocks if any(id_type(c) == "FR" for c in m.children.get(b.id, ()))), len(blocks), 6)
    frs = m.of_type("FR")
    row("FR with a task", sum(1 for x in frs if any(id_type(c) == "PH.T" for c in m.children.get(x.id, ()))), len(frs), 7)
    row(f"Phases ≥ {MIN_PHASES}", min(len(m.of_type('PH')), MIN_PHASES), MIN_PHASES, 7)
    for t in m.optional_targets:
        row(f"Target {t}: SCR with Surface", 1 if any(s.surface == t for s in scrs) else 0, 1, 3)

    out += ["", "## Errors", ""] + ([f"- {e}" for e in report.errors] or ["None."])
    out += ["", "## Warnings", ""] + ([f"- {w}" for w in report.warnings] or ["None."])
    with open(os.path.join(m.spec_dir, "00-matrix.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")


# ---------------------------------------------------------------- commands

def cmd_scan(args):
    figma_nodes = None
    if getattr(args, "figma", None):
        try:
            with open(args.figma, encoding="utf-8") as fh:
                figma_nodes = json.load(fh)
        except (OSError, ValueError) as e:
            print(f"Cannot read Figma snapshot {args.figma}: {e}")
            return 2
    m = Model(args.spec, args.layer, figma_nodes=figma_nodes)
    report = m.check()
    write_registry(m, report)
    write_matrix(m, report)
    print(f"mobile-trace · {len(m.files)} files · {len(m.by_id)} IDs · checked up to layer {m.layer:02d}")
    print(f"Errors: {len(report.errors)} · Warnings: {len(report.warnings)}")
    for e in report.errors:
        print("  ❌ " + e)
    for w in report.warnings:
        print("  ⚠️  " + w)
    if report.skipped:
        print("Checks not yet applied for layer: " + ", ".join(f"{x:02d}" for x in sorted(report.skipped)))
    print("Wrote spec/00-registry.md and spec/00-matrix.md")
    return 1 if report.errors else 0


def cmd_gate(args):
    m = Model(args.spec)
    ok = True
    for target in args.targets:
        target = target.rstrip("/")
        if target.endswith(".md"):
            target = target[:-3]
        matched = [f for f in m.files if f.kind and (f.rel[:-3] == target or f.rel.startswith(target + "/"))]
        if not matched:
            if target == "00-market" and m.market_mode == "skipped":
                print("✅ 00-market: skipped (01-prd market: skipped)")
                continue
            print(f"❌ {target}: no file yet")
            ok = False
            continue
        for f in matched:
            if f.status == "approved":
                print(f"✅ {f.rel}: approved")
            else:
                print(f"❌ {f.rel}: {f.status or 'no status'} — needs user approval (approved)")
                ok = False
    norm = [t.rstrip("/")[:-3] if t.rstrip("/").endswith(".md") else t.rstrip("/") for t in args.targets]
    gated = {f.rel for f in m.files if any(f.rel[:-3] == t or f.rel.startswith(t + "/") for t in norm)}
    for cr in m.of_type("CR", active_only=False):
        if clean_enum(cr.fields.get("Status", "")) != "open":
            continue
        hit = sorted({a for a in ID_RE.findall(cr.fields.get("Affects", ""))
                      if m.by_id.get(a) and m.by_id[a].file in gated})
        if hit:
            print(f"❌ {cr.id} is open and affects {', '.join(hit)} — the user must accept or reject it first")
            ok = False
    for (f, name, ver, cur) in m.stale_files():
        if any(f.rel[:-3] == t or f.rel.startswith(t + "/") for t in norm):
            print(f"⚠️  {f.rel}: written from {name}@{ver}, upstream is now {cur} (stale)")
            ok = False
    return 0 if ok else 1


def cmd_ready(args):
    m = Model(args.spec)
    checks = m.readiness()
    blocking = [(label, reasons) for (label, ok, reasons) in checks if not ok]
    print(f"mobile-trace ready · {len(m.files)} files · {len(m.by_id)} IDs · {len(checks)} conditions")
    for (label, ok, reasons) in checks:
        print(("  ✅ " if ok else "  ❌ ") + label)
        if ok:
            continue
        for x in reasons[:6]:
            print(f"       - {x}")
        if len(reasons) > 6:
            print(f"       - … and {len(reasons) - 6} more (trace.py scan)")
    if blocking:
        print(f"\nNOT READY — {len(blocking)} blocking condition(s). Close them, then run again.")
        return 1
    print("\nREADY — every feature, state, action, edge, requirement and data entity is covered. "
          "Build from 07-roadmap.md.")
    return 0


def cmd_next_id(args):
    m = Model(args.spec)
    t = args.type.strip()
    pool = set(m.by_id) | m.old_ids | {r[0] for r in m.refs if r[1] == "03-wireframes/_inventory.md"}
    if "." in t:
        base, letter = t.split(".", 1)
        letter = letter.rstrip("0123456789")
        nums = [id_number(i) for i in pool if i.startswith(base + "." + letter)
                and re.fullmatch(re.escape(base + "." + letter) + r"\d+", i)]
        n = max(nums, default=0) + 1
        print(f"{base}.{letter}{n}" if letter == "AC" else f"{base}.{letter}{n:02d}")
        return 0
    prefix = t.rstrip("-")
    if prefix not in LAYER or prefix in ("WF",):
        print("Invalid type. Use: MKT KPI PER F NFR DD TOK CMP SCR FBK TIP FL FR DM PH CR, or SCR-05.B, FL-02.E, FR-018.AC, PH-09.T")
        return 2
    nums = [id_number(i) for i in pool if "." not in i and i.rsplit("-", 1)[0] == prefix]
    n = max(nums, default=0) + 1
    print(f"{prefix}-{n:03d}" if prefix == "FR" else f"{prefix}-{n:02d}")
    return 0


def cmd_context(args):
    m = Model(args.spec)
    iid = args.id
    it = m.by_id.get(iid)
    if not it:
        print(f"{iid} is not defined")
        return 1

    def show(ids):
        for i in sorted(ids, key=lambda x: (LAYER.get(id_type(x), 9), x)):
            x = m.by_id.get(i)
            if x:
                print(f"  {i:<20} {x.file}:{x.line}  {x.title}")
            elif i.startswith("ENTRY:"):
                print(f"  {i}")

    print(f"{iid} · {it.title}  ({it.file}:{it.line})")
    print("Upstream (read these to understand this item):")
    show(m.ancestors(iid))
    subs = [x for x in m.by_id if x.startswith(iid + ".")]
    if subs:
        print("Sub-items:")
        show(subs)
    desc = set(m.descendants(iid))
    for s in subs:
        desc |= m.descendants(s)
    if it.type == "SCR":
        edges = m.edges_touching(iid)
        if edges:
            print("Flow edges into / out of this screen:")
            show(edges)
            for e in edges:
                desc |= m.descendants(e)
    if desc:
        print("Downstream (affected when this item changes):")
        show(desc)
    return 0


def cmd_mark_stale(args):
    m = Model(args.spec)
    done = set()
    for (f, name, ver, cur) in m.stale_files():
        if f.rel in done:
            continue
        path = os.path.join(args.spec, f.rel)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        new = re.sub(r"(?m)^status:.*$", "status: stale", text, count=1)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(new)
        done.add(f.rel)
        print(f"stale: {f.rel} (written from {name}@{ver}, now {cur})")
    if not done:
        print("No drifted files.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="mobile-trace — check ID traceability in spec/")
    ap.add_argument("--spec", default="spec", help="spec directory (default ./spec)")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("scan")
    p.add_argument("--layer", type=int, default=None, help="only apply checks up to this layer (1–7)")
    p.add_argument("--figma", default=None, help="read-only Figma snapshot JSON [{id,name,type,section?}] — check every claimed node id exists")
    p = sub.add_parser("gate")
    p.add_argument("targets", nargs="+")
    sub.add_parser("ready")
    p = sub.add_parser("next-id")
    p.add_argument("type")
    p = sub.add_parser("context")
    p.add_argument("id")
    sub.add_parser("mark-stale")
    args = ap.parse_args()
    if not args.cmd:
        args.cmd = "scan"
        args.layer = None
    if not os.path.isdir(args.spec):
        print(f"Directory {args.spec}/ not found. Run from the project root or pass --spec.")
        return 2
    return {"scan": cmd_scan, "gate": cmd_gate, "ready": cmd_ready, "next-id": cmd_next_id,
            "context": cmd_context, "mark-stale": cmd_mark_stale}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
