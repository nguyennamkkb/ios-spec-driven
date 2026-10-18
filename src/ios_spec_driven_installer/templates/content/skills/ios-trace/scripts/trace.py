#!/usr/bin/env python3
"""ios-trace v1.2 — quét thư mục spec/, kiểm tra truy vết ID, sinh 00-registry.md và 00-matrix.md.

Chỉ dùng thư viện chuẩn của Python 3.8+.

Lệnh:
  trace.py scan [--layer N]          quét, kiểm tra, ghi registry + matrix (thoát 1 nếu có lỗi)
  trace.py gate <spec> [<spec> ...]  kiểm tra các file/thư mục đã approved chưa
  trace.py next-id <TYPE>            ID kế tiếp: F, SCR, FR, SCR-05.B, FL-02.E, FR-018.AC, PH-09.T ...
  trace.py context <ID>              các ID liên quan (lên/xuống) kèm file:dòng
  trace.py mark-stale                ghi status: stale vào frontmatter các file bị drift

Tuỳ chọn chung: --spec <đường dẫn thư mục spec> (mặc định ./spec)
"""
import argparse
import os
import re
import sys
from collections import defaultdict
from datetime import date

# ---------------------------------------------------------------- hằng số

ID_PATTERN = (r"(?:MKT|PER|F|NFR|DD|TOK|SCR|WF-SCR|FL|FR|DM|PH|CR)-\d{2,3}"
              r"(?:\.(?:B\d{2}|E\d{2}|T\d{2}|AC\d+|S-[a-z]+))?")
ID_RE = re.compile(r"\b" + ID_PATTERN + r"\b")
DEF_HEADING_RE = re.compile(r"^(#{1,6})\s+`?(" + ID_PATTERN + r")`?\s*·\s*(.+?)\s*$")
LOOSE_DEF_RE = re.compile(r"^(#{1,6})\s+`?(" + ID_PATTERN + r")`?(\s|$)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
FIELD_RE = re.compile(r"^([A-Z][A-Za-z-]*):\s*(.*?)\s*$")

LAYER = {
    "MKT": 1, "PER": 1, "F": 1, "NFR": 1,
    "DD": 2, "TOK": 2,
    "SCR": 3, "SCR.B": 3,
    "WF": 4, "WF.S": 4,
    "FL": 5, "FL.E": 5,
    "FR": 6, "FR.AC": 6, "DM": 6,
    "PH": 7, "PH.T": 7,
    "CR": 0,
}

# Mỗi phần tử là một tập "ít nhất một trong"; mọi phần tử đều phải thoả (AND của OR).
TRACE_RULES = {
    "PER": [{"MKT"}],
    "F": [{"MKT", "PER"}],
    "NFR": [{"F", "PER", "MKT"}],
    "DD": [{"PER", "NFR"}],
    "TOK": [{"DD"}],
    "SCR": [{"F", "NFR"}],
    "SCR.B": [{"F", "NFR"}],
    "WF": [{"SCR"}, {"DD"}],
    "FL": [{"F"}],
    "FR": [{"SCR.B", "FL.E"}],
    "DM": [{"FR"}],
    "PH.T": [{"FR", "SCR", "DM", "TOK", "NFR"}],
}

KIND_TYPES = {
    "prd": {"MKT", "PER", "F", "NFR"},
    "dd": {"DD", "TOK"},
    "inventory": set(),
    "screen": {"SCR", "SCR.B"},
    "wireframe": {"WF", "WF.S"},
    "flows": {"FL", "FL.E"},
    "fr": {"FR", "FR.AC"},
    "datamodel": {"DM"},
    "roadmap": {"PH", "PH.T"},
    "cr": {"CR"},
}

KIND_LAYER = {"prd": 1, "dd": 2, "inventory": 3, "screen": 3, "wireframe": 4,
              "flows": 5, "fr": 6, "datamodel": 6, "roadmap": 7, "cr": 0}

REQUIRED_HEADINGS = {
    "prd": ["1. Tổng quan", "2. Thị trường", "3. Persona", "4. Tính năng",
            "5. Yêu cầu phi chức năng", "6. Ngoài phạm vi", "Câu hỏi mở", "Self-check", "Changelog"],
    "dd": ["1. Tinh thần thương hiệu", "2. Định vị thị giác", "3. Nguyên tắc thiết kế",
           "4. Design tokens", "5. Chuyển động và phản hồi", "6. Accessibility",
           "Câu hỏi mở", "Self-check", "Changelog"],
    "inventory": ["Splash và onboarding", "Danh mục màn hình", "Ma trận F → SCR", "Tính năng chưa có màn hình",
                  "Self-check", "Changelog"],
    "screen": ["Mục tiêu", "Bối cảnh sử dụng", "Khối chức năng", "Phương án triển khai",
               "Điểm hấp dẫn", "Trường hợp biên", "Self-check", "Changelog"],
    "wireframe": ["Tham chiếu", "Vùng bố cục", "Slot nội dung", "Tương tác", "Trạng thái",
                  "Thích ứng", "Self-check", "Changelog"],
    "flows": ["1. Điểm vào", "2. Cấu trúc điều hướng", "3. Luồng", "4. Bản đồ tổng",
              "Self-check", "Changelog"],
    "fr": ["Yêu cầu", "Self-check", "Changelog"],
    "datamodel": ["Thực thể", "Lưu trữ", "Self-check", "Changelog"],
    "roadmap": ["1. Tổng quan", "2. Đồ thị phụ thuộc", "3. Các phase", "4. Rủi ro",
                "Self-check", "Changelog"],
    "cr": ["Change requests"],
}

WF_STATES = {"default", "empty", "loading", "error", "success", "offline", "permission"}
NAV_VALUES = {"push", "sheet", "fullScreenCover", "tab", "replace", "pop", "dismiss"}
ENTRY_VALUES = {"first-launch", "launch", "notification", "widget", "deeplink", "shortcut",
                "live-activity"}
PRIORITY_VALUES = {"Must", "Should", "Could", "Won't"}
SCR_KINDS = {"main", "splash", "onboarding"}
FILE_STATUS = {"draft", "review", "approved", "stale"}
CR_STATUS = {"open", "accepted", "rejected"}
MIN_PHASES = 15

VAGUE_WORDS = ["thân thiện", "hiện đại", "trực quan", "mượt mà", "tối ưu", "đơn giản", "đẹp",
               "user-friendly", "clean", "modern", "intuitive", "seamless"]
VAGUE_RE = re.compile(r"(?<!\w)(" + "|".join(re.escape(w) for w in VAGUE_WORDS) + r")(?!\w)",
                      re.IGNORECASE)

WF_FORBIDDEN = [
    (re.compile(r"(?<![\w&/])#(?:[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b"), "mã màu hex"),
    (re.compile(r"\brgba?\s*\(", re.IGNORECASE), "mã màu rgb"),
    (re.compile(r"\b\d+(?:\.\d+)?\s?(?:px|pt|dp)\b", re.IGNORECASE), "kích thước px/pt"),
    (re.compile(r"\b(?:x|y)\s*[:=]\s*\d+", re.IGNORECASE), "toạ độ"),
    (re.compile(r"\b(?:width|height|frame|padding)\s*[:=(]\s*\d+", re.IGNORECASE), "kích thước số"),
    (re.compile(r"[┌┐└┘─│├┤┬┴┼╔╗╚╝═║▢□■]"), "ký tự vẽ khung"),
    (re.compile(r"\+[-=]{3,}|[-=]{3,}\+"), "khung ASCII"),
]

GENERATED = {"00-registry.md", "00-matrix.md"}


# ---------------------------------------------------------------- tiện ích ID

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
    """ID cha chứa khối con, hoặc None."""
    if "." in i:
        return i.split(".", 1)[0]
    return None


def id_number(i):
    """Số của phần cuối ID: F-07 -> 7, SCR-05.B02 -> 2."""
    if "." in i:
        sub = i.split(".", 1)[1]
        m = re.search(r"(\d+)$", sub)
        return int(m.group(1)) if m else None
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


# ---------------------------------------------------------------- mô hình

class Item:
    def __init__(self, iid, title, file, line, level):
        self.id = iid
        self.type = id_type(iid)
        self.title = title
        self.file = file
        self.line = line
        self.level = level
        self.fields = {}
        self.trace = []
        self.body_refs = set()

    @property
    def status(self):
        return clean_enum(self.fields.get("Status", "active")) or "active"

    @property
    def active(self):
        return self.status != "deprecated"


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


# ---------------------------------------------------------------- đọc file

def classify(rel):
    name = os.path.basename(rel)
    if rel == "01-prd.md":
        return "prd"
    if rel == "02-design-direction.md":
        return "dd"
    if rel == "03-screens/_inventory.md":
        return "inventory"
    if rel.startswith("03-screens/") and re.match(r"SCR-\d{2}", name):
        return "screen"
    if rel.startswith("04-wireframes/") and re.match(r"WF-SCR-\d{2}", name):
        return "wireframe"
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
            if rel in GENERATED:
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


# ---------------------------------------------------------------- phân tích

class Model:
    def __init__(self, spec_dir, layer=None):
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
        self._build_graph()

    def _parents(self, it):
        """Cha theo Trace; mục không có Trace (FL.E, FR.AC, WF.S…) thuộc về mục chứa nó."""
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

    def stale_files(self):
        out = []
        for f in self.files:
            for entry in f.built_from:
                name, _, ver = entry.partition("@")
                up = self.file_by_spec.get(name.strip())
                if up is None or not up.version:
                    continue
                rec = parse_version(ver)
                if rec and up.version > rec:
                    out.append((f, name, ver, ".".join(map(str, up.version))))
        return out

    # ------------------------------------------------------------ kiểm tra
    def check(self):
        r = Report(self.layer)
        self._check_files(r)
        self._check_items(r)
        self._check_refs(r)
        self._check_coverage(r)
        self._check_flows(r)
        self._check_roadmap(r)
        self._check_fanin(r)
        self._check_cr(r)
        for (f, name, ver, cur) in self.stale_files():
            r.warn(f"[stale] {f.rel}: viết từ {name}@{ver}, hiện tại là {cur}")
        return r

    def _check_files(self, r):
        for f in self.files:
            if f.kind is None:
                r.warn(f"[file] {f.rel}: file không thuộc cấu trúc spec/ chuẩn")
                continue
            if f.kind != "cr":
                if not f.fm:
                    r.err(f"[frontmatter] {f.rel}: thiếu frontmatter")
                else:
                    expect = f.rel[:-3]
                    if f.spec_name != expect:
                        r.err(f"[frontmatter] {f.rel}: spec phải là '{expect}' (đang là '{f.spec_name}')")
                    if not f.version:
                        r.err(f"[frontmatter] {f.rel}: version không hợp lệ")
                    if f.status not in FILE_STATUS:
                        r.err(f"[frontmatter] {f.rel}: status phải là draft|review|approved|stale")
                    for entry in f.built_from:
                        name = entry.partition("@")[0].strip()
                        if name not in self.file_by_spec:
                            r.warn(f"[frontmatter] {f.rel}: built_from trỏ tới '{name}' không tồn tại")
            missing = [h for h in REQUIRED_HEADINGS[f.kind] if h not in f.headings2]
            if missing:
                r.err(f"[cấu trúc] {f.rel}: thiếu heading ## " + ", ## ".join(missing))
            for ln in f.selfcheck_fail:
                r.err(f"[self-check] {f.rel}:{ln}: còn tiêu chí ❌ hoặc chưa chấm ⬜")
            self._scan_text(f, r)

    def _scan_text(self, f, r):
        skip = False
        hits = []
        for idx, line in enumerate(f.lines):
            if line.startswith("## "):
                skip = line[3:].strip() in ("Self-check", "Changelog")
            if f.kind == "wireframe":
                for rx, label in WF_FORBIDDEN:
                    if rx.search(line):
                        r.err(f"[wireframe-cấm] {f.rel}:{idx + 1}: {label} → \"{line.strip()[:60]}\"")
                        break
            if skip or getattr(f, "code_mask", [False] * len(f.lines))[idx]:
                continue
            for m in VAGUE_RE.finditer(line):
                hits.append((idx + 1, m.group(1)))
        if hits:
            sample = ", ".join(f"{w}@{ln}" for ln, w in hits[:5])
            more = f" (+{len(hits) - 5})" if len(hits) > 5 else ""
            r.warn(f"[chung chung] {f.rel}: {sample}{more} — cần kèm ID, con số hoặc ví dụ")

    def _check_items(self, r):
        for (_, rel, ln, text) in self.bad_heads:
            r.err(f"[heading] {rel}:{ln}: heading bắt đầu bằng ID nhưng sai mẫu 'ID · Tiêu đề' → {text[:60]}")
        for iid, extra in self.dupes.items():
            locs = ", ".join(f"{x.file}:{x.line}" for x in [self.by_id[iid]] + extra)
            r.err(f"[trùng] {iid} được định nghĩa nhiều lần: {locs}")
        kinds = {f.rel: f.kind for f in self.files}
        for extra in self.dupes.values():
            for it in extra:
                kind = kinds.get(it.file)
                if kind and it.type not in KIND_TYPES.get(kind, set()):
                    r.err(f"[sai file] {it.file}:{it.line}: {it.id} ({it.type}) không được định nghĩa trong file loại '{kind}'")
        for it in self.by_id.values():
            loc = f"{it.file}:{it.line}"
            if not width_ok(it.id):
                r.err(f"[định dạng] {loc}: {it.id} sai số chữ số (FR dùng 3, loại khác dùng 2)")
            kind = kinds.get(it.file)
            if kind and it.type not in KIND_TYPES.get(kind, set()):
                r.err(f"[sai file] {loc}: {it.id} ({it.type}) không được định nghĩa trong file loại '{kind}'")
            cont = id_container(it.id)
            if cont and it.type != "WF.S" and cont not in self.by_id:
                r.err(f"[khối con] {loc}: {it.id} không có mục cha {cont}")
            if it.type == "WF.S":
                cont = it.id.split(".S-")[0]
                if cont not in self.by_id:
                    r.err(f"[khối con] {loc}: {it.id} không có mục cha {cont}")
                st = it.id.split(".S-")[1]
                if st not in WF_STATES:
                    r.err(f"[trạng thái] {loc}: S-{st} không nằm trong danh sách trạng thái cho phép")
            status = it.status
            if it.type == "CR":
                if clean_enum(it.fields.get("Status", "")) not in CR_STATUS:
                    r.err(f"[field] {loc}: CR cần Status: open|accepted|rejected")
                for fld in ("Raised-by", "Affects"):
                    if not it.fields.get(fld):
                        r.err(f"[field] {loc}: CR thiếu {fld}:")
                continue
            if status not in ("active", "deprecated"):
                r.err(f"[field] {loc}: Status phải là active|deprecated")
            if it.type == "MKT" and not it.fields.get("Source"):
                r.err(f"[field] {loc}: MKT thiếu Source:", 1)
            if it.type == "F" and clean_enum(it.fields.get("Priority", "")) not in PRIORITY_VALUES:
                r.err(f"[field] {loc}: F cần Priority: Must|Should|Could|Won't", 1)
            if it.type == "FL.E":
                self._check_edge_fields(it, r)
            rules = TRACE_RULES.get(it.type)
            if rules:
                if not it.trace:
                    r.err(f"[mồ côi] {loc}: {it.id} thiếu Trace:")
                else:
                    types = {id_type(t) for t in it.trace}
                    for need in rules:
                        if not types & need:
                            r.err(f"[mồ côi] {loc}: {it.id} phải trace tới ít nhất một {'/'.join(sorted(need))}")
                    for t in it.trace:
                        if LAYER.get(id_type(t), 0) > LAYER.get(it.type, 0):
                            r.err(f"[hướng trace] {loc}: {it.id} trỏ xuống tầng dưới ({t})")
            if it.type == "WF":
                scr = it.id[3:]
                if scr not in it.trace:
                    r.err(f"[wireframe] {loc}: {it.id} phải trace tới {scr}")
        for old in sorted(self.old_ids - set(self.by_id)):
            r.err(f"[biến mất] {old} có trong registry lần trước nhưng không còn được định nghĩa — dùng Status: deprecated thay vì xoá")

    def _check_edge_fields(self, it, r):
        loc = f"{it.file}:{it.line}"
        for key in ("From", "To", "Nav"):
            if not it.fields.get(key):
                r.err(f"[field] {loc}: FL.E thiếu {key}:", 5)
        frm = it.fields.get("From", "").strip().strip("`")
        to = it.fields.get("To", "").strip().strip("`")
        if frm:
            if frm.startswith("ENTRY:"):
                if frm[6:] not in ENTRY_VALUES:
                    r.err(f"[field] {loc}: điểm vào '{frm}' không hợp lệ", 5)
            elif id_type(frm) != "SCR" or not ID_RE.fullmatch(frm):
                r.err(f"[field] {loc}: From phải là SCR-NN hoặc ENTRY:<tên>", 5)
        if to and (not ID_RE.fullmatch(to) or id_type(to) != "SCR"):
            r.err(f"[field] {loc}: To phải là SCR-NN", 5)
        nav = clean_enum(it.fields.get("Nav", ""))
        if nav and nav not in NAV_VALUES:
            r.err(f"[field] {loc}: Nav '{nav}' không hợp lệ", 5)

    def _check_refs(self, r):
        inventory_only = defaultdict(lambda: True)
        locs = defaultdict(list)
        for (rid, rel, ln, _) in self.refs:
            if rid in self.by_id:
                continue
            locs[rid].append(f"{rel}:{ln}")
            if rel != "03-screens/_inventory.md":
                inventory_only[rid] = False
        for rid, where in sorted(locs.items()):
            shown = ", ".join(where[:3]) + (f" (+{len(where) - 3})" if len(where) > 3 else "")
            if inventory_only[rid] and id_type(rid) in ("SCR",):
                r.warn(f"[đặt chỗ] {rid} có trong danh mục màn hình nhưng chưa có file", 3)
            else:
                r.err(f"[không tồn tại] {rid} được tham chiếu nhưng chưa định nghĩa: {shown}")
        dep_refs = defaultdict(list)
        for (rid, rel, ln, _) in self.refs:
            it = self.by_id.get(rid)
            if it and not it.active and rel != it.file:
                dep_refs[rid].append(f"{rel}:{ln}")
        for rid, where in sorted(dep_refs.items()):
            r.warn(f"[deprecated] {rid} đã deprecated nhưng vẫn được tham chiếu: {', '.join(where[:3])}")

    def inventory_plan(self):
        """F được gán màn hình trong _inventory.md (dòng có cả F-xx và SCR-xx)."""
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
        """Splash/onboarding phải có số nhỏ hơn mọi màn hình chính; tối đa 1 splash."""
        first, main, splash = [], [], []
        for s in self.of_type("SCR"):
            kind = clean_enum(s.fields.get("Kind", "main")) or "main"
            if kind not in SCR_KINDS:
                r.err(f"[field] {s.file}:{s.line}: Kind '{kind}' không hợp lệ (main | splash | onboarding)", 3)
                continue
            (first if kind != "main" else main).append(s)
            if kind == "splash":
                splash.append(s)
        if len(splash) > 1:
            r.err("[onboarding] có " + str(len(splash)) + " màn hình splash (" + ", ".join(x.id for x in splash) + "); tối đa 1", 3)
        if first and main:
            top = max(first, key=lambda x: id_number(x.id))
            low = min(main, key=lambda x: id_number(x.id))
            if id_number(top.id) > id_number(low.id):
                r.err(f"[onboarding] {top.id} ({clean_enum(top.fields.get('Kind'))}) phải được đánh số trước mọi màn hình chính, nhưng {low.id} là màn hình chính có số nhỏ hơn", 3)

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
                    r.err(f"[coverage] {f.id} ({f.fields.get('Priority')}) chưa có màn hình nào phục vụ", 3)
        for s in self.of_type("SCR"):
            if ("WF-" + s.id) not in self.by_id:
                r.err(f"[coverage] {s.id} chưa có wireframe WF-{s.id}", 4)
        wf_refs = set()
        for w in self.of_type("WF"):
            wf_refs |= set(w.trace) | w.body_refs
        for t in ("DD", "TOK"):
            for d in self.of_type(t):
                if d.id not in wf_refs:
                    r.warn(f"[coverage] {d.id} chưa được wireframe nào dùng", 4)
        for b in self.of_type("SCR.B"):
            if clean_enum(b.fields.get("Static", "")).lower() == "true":
                continue
            if not [c for c in self.children.get(b.id, ()) if id_type(c) == "FR"]:
                r.err(f"[coverage] {b.id} chưa có FR nào (ghi Static: true nếu là khối tĩnh)", 6)
        for fr in self.of_type("FR"):
            if not [c for c in self.children.get(fr.id, ()) if id_type(c) == "PH.T"]:
                r.err(f"[coverage] {fr.id} chưa có task nào trong roadmap", 7)

    def _check_flows(self, r):
        edges = self.of_type("FL.E")
        screens = {s.id for s in self.of_type("SCR")}
        in_edge = set()
        out = defaultdict(set)
        incoming_nav = defaultdict(set)
        starts = set()
        for e in edges:
            frm = e.fields.get("From", "").strip().strip("`")
            to = e.fields.get("To", "").strip().strip("`")
            nav = clean_enum(e.fields.get("Nav", ""))
            in_edge.update([frm, to])
            if frm.startswith("ENTRY:"):
                starts.add(to)
            else:
                out[frm].add(to)
            incoming_nav[to].add(nav)
        for s in sorted(screens):
            if s not in in_edge:
                r.err(f"[flow] {s} không xuất hiện trong cạnh FL.E nào", 5)
        if self.layer >= 5 and edges and not starts:
            r.err("[flow] chưa có cạnh nào đi từ ENTRY:<tên>", 5)
        seen, stack = set(starts), list(starts)
        while stack:
            cur = stack.pop()
            for nxt in out.get(cur, ()):
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        for s in sorted(screens & in_edge - seen):
            r.err(f"[flow] {s} không tới được từ điểm vào nào", 5)
        for s in sorted(screens):
            if incoming_nav[s] & {"fullScreenCover", "replace"} and not out.get(s):
                r.err(f"[flow] {s} vào bằng {'/'.join(sorted(incoming_nav[s] & {'fullScreenCover', 'replace'}))} nhưng không có cạnh đi ra (ngõ cụt)", 5)
        fls = self.of_type("FL")
        for fl in fls:
            if not [x for x in self.by_id if x.startswith(fl.id + ".E")]:
                r.err(f"[flow] {fl.id} chưa có cạnh nào", 5)

    def _check_roadmap(self, r):
        phases = self.of_type("PH")
        if self.layer >= 7 and len(phases) < MIN_PHASES:
            r.err(f"[roadmap] mới có {len(phases)} phase, cần tối thiểu {MIN_PHASES}", 7)
        for p in phases:
            deps = ID_RE.findall(p.fields.get("Depends", ""))
            for d in deps:
                if d not in self.by_id:
                    continue
                if id_type(d) != "PH" or id_number(d) >= id_number(p.id):
                    r.err(f"[roadmap] {p.id} Depends: {d} — chỉ được phụ thuộc phase số nhỏ hơn", 7)
            if not [x for x in self.by_id if x.startswith(p.id + ".T")]:
                r.err(f"[roadmap] {p.id} chưa có task nào", 7)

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
                    r.warn(f"[trace đối phó?] {n}/{totals[t]} mục {t} cùng trace tới {p} — kiểm tra lại từng dòng Trace")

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
                    r.warn(f"[CR] {cr.id} đang open, ảnh hưởng {a} trong file đã approved {f.rel}")


# ---------------------------------------------------------------- xuất file

def esc(s):
    return s.replace("|", "\\|")


def write_registry(m, report):
    stale = {f.rel: (name, ver, cur) for (f, name, ver, cur) in m.stale_files()}
    out = ["# Registry", "",
           f"> Sinh tự động bởi ios-trace ngày {date.today().isoformat()}. **Không sửa tay.**", "",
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
            f"Tổng: {len(m.by_id)} ID · Lỗi: {len(report.errors)} · Cảnh báo: {len(report.warnings)}", "",
            "| ID | Loại | Tiêu đề | Vị trí | Status | Trace |", "|---|---|---|---|---|---|"]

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
           f"> Sinh tự động bởi ios-trace ngày {date.today().isoformat()}. **Không sửa tay.**", "",
           f"Tầng đang kiểm tra: ≤ {m.layer:02d}", "",
           "## Tính năng → toàn chuỗi", "",
           "| F | Priority | SCR | WF | FL | FR | PH |", "|---|---|---|---|---|---|---|"]
    for f in sorted(m.of_type("F", active_only=False), key=lambda x: x.id):
        d = m.descendants(f.id)
        scr = containers(d, "SCR", "SCR.B")
        wf = {i for i in d if id_type(i) == "WF"} | {"WF-" + s for s in scr if ("WF-" + s) in m.by_id}
        fl = containers(d, "FL", "FL.E")
        frs = {i for i in d if id_type(i) == "FR"}
        ph = containers(d, "PH", "PH.T")
        cell = lambda s: ", ".join(sorted(s)) or "—"
        name = f.id + ("" if f.active else " ~~deprecated~~")
        out.append(f"| {name} · {esc(f.title)} | {clean_enum(f.fields.get('Priority', '—'))} | {cell(scr)} | {cell(wf)} | {cell(fl)} | {cell(frs)} | {cell(ph)} |")

    out += ["", "## Coverage", "", "| Kiểm tra | Đạt | Tổng | % |", "|---|---|---|---|"]

    def row(label, ok, total, layer):
        if layer > m.layer:
            out.append(f"| {label} | — | — | chưa áp dụng |")
        else:
            pct = f"{(100 * ok // total) if total else 100}%"
            out.append(f"| {label} | {ok} | {total} | {pct} |")

    must = [f for f in m.of_type("F") if clean_enum(f.fields.get("Priority", "")) in ("Must", "Should")]
    row("F Must/Should có màn hình", sum(1 for f in must if any(id_type(c) in ("SCR", "SCR.B") for c in m.children.get(f.id, ()))), len(must), 3)
    scrs = m.of_type("SCR")
    row("SCR có wireframe", sum(1 for s in scrs if "WF-" + s.id in m.by_id), len(scrs), 4)
    edge_scr = set()
    for e in m.of_type("FL.E"):
        edge_scr.update([e.fields.get("From", "").strip("` "), e.fields.get("To", "").strip("` ")])
    row("SCR có trong flow", sum(1 for s in scrs if s.id in edge_scr), len(scrs), 5)
    blocks = [b for b in m.of_type("SCR.B") if clean_enum(b.fields.get("Static", "")).lower() != "true"]
    row("SCR.B có FR", sum(1 for b in blocks if any(id_type(c) == "FR" for c in m.children.get(b.id, ()))), len(blocks), 6)
    frs = m.of_type("FR")
    row("FR có task", sum(1 for x in frs if any(id_type(c) == "PH.T" for c in m.children.get(x.id, ()))), len(frs), 7)
    row(f"Số phase ≥ {MIN_PHASES}", min(len(m.of_type('PH')), MIN_PHASES), MIN_PHASES, 7)

    out += ["", "## Lỗi", ""] + ([f"- {e}" for e in report.errors] or ["Không có."])
    out += ["", "## Cảnh báo", ""] + ([f"- {w}" for w in report.warnings] or ["Không có."])
    with open(os.path.join(m.spec_dir, "00-matrix.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")


# ---------------------------------------------------------------- lệnh

def cmd_scan(args):
    m = Model(args.spec, args.layer)
    report = m.check()
    write_registry(m, report)
    write_matrix(m, report)
    print(f"ios-trace · {len(m.files)} file · {len(m.by_id)} ID · kiểm tra tới tầng {m.layer:02d}")
    print(f"Lỗi: {len(report.errors)} · Cảnh báo: {len(report.warnings)}")
    for e in report.errors:
        print("  ❌ " + e)
    for w in report.warnings:
        print("  ⚠️  " + w)
    if report.skipped:
        print("Chưa áp dụng kiểm tra của tầng: " + ", ".join(f"{x:02d}" for x in sorted(report.skipped)))
    print("Đã ghi spec/00-registry.md và spec/00-matrix.md")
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
            print(f"❌ {target}: chưa có file")
            ok = False
            continue
        for f in matched:
            if f.status == "approved":
                print(f"✅ {f.rel}: approved")
            else:
                print(f"❌ {f.rel}: {f.status or 'không có status'} — cần người dùng duyệt (approved)")
                ok = False
    norm = [t.rstrip("/")[:-3] if t.rstrip("/").endswith(".md") else t.rstrip("/") for t in args.targets]
    for (f, name, ver, cur) in m.stale_files():
        if any(f.rel[:-3] == t or f.rel.startswith(t + "/") for t in norm):
            print(f"⚠️  {f.rel}: viết từ {name}@{ver}, tầng trên đã là {cur} (stale)")
            ok = False
    return 0 if ok else 1


def cmd_next_id(args):
    m = Model(args.spec)
    t = args.type.strip()
    pool = set(m.by_id) | m.old_ids | {r[0] for r in m.refs if r[1] == "03-screens/_inventory.md"}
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
        print("Loại không hợp lệ. Dùng: MKT PER F NFR DD TOK SCR FL FR DM PH CR, hoặc SCR-05.B, FL-02.E, FR-018.AC, PH-09.T")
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
        print(f"{iid} chưa được định nghĩa")
        return 1

    def show(ids):
        for i in sorted(ids, key=lambda x: (LAYER.get(id_type(x), 9), x)):
            x = m.by_id.get(i)
            if x:
                print(f"  {i:<20} {x.file}:{x.line}  {x.title}")
            elif i.startswith("ENTRY:"):
                print(f"  {i}")

    print(f"{iid} · {it.title}  ({it.file}:{it.line})")
    print("Tầng trên (cần đọc để hiểu mục này):")
    show(m.ancestors(iid))
    subs = [x for x in m.by_id if x.startswith(iid + ".")]
    if subs:
        print("Khối con:")
        show(subs)
    desc = set(m.descendants(iid))
    for s in subs:
        desc |= m.descendants(s)
    if it.type == "SCR":
        edges = m.edges_touching(iid)
        if edges:
            print("Cạnh luồng đi vào / ra màn hình này:")
            show(edges)
            for e in edges:
                desc |= m.descendants(e)
    if desc:
        print("Tầng dưới (bị ảnh hưởng khi mục này đổi):")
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
        print(f"stale: {f.rel} (viết từ {name}@{ver}, hiện tại {cur})")
    if not done:
        print("Không có file nào bị drift.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="ios-trace — kiểm tra truy vết ID trong spec/")
    ap.add_argument("--spec", default="spec", help="thư mục spec (mặc định ./spec)")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("scan")
    p.add_argument("--layer", type=int, default=None, help="chỉ áp dụng kiểm tra tới tầng này (1–7)")
    p = sub.add_parser("gate")
    p.add_argument("targets", nargs="+")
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
        print(f"Không tìm thấy thư mục {args.spec}/. Chạy lệnh từ thư mục gốc dự án hoặc dùng --spec.")
        return 2
    return {"scan": cmd_scan, "gate": cmd_gate, "next-id": cmd_next_id,
            "context": cmd_context, "mark-stale": cmd_mark_stale}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
