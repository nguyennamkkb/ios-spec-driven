"""The mobile spec chain speaks the neutral vocabulary of tools/ios-spec-shared/glossary.md.

The glossary and the two profiles must agree with each other. A scan of the
spec skills reports every banned spelling (legacy names and platform-only
terms) outside the files allowed to carry them; `python3 tests/test_neutral_vocabulary.py --report`
prints the violations.
"""

import re
import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / "tools" / "ios-spec-shared"
GLOSSARY = SHARED / "glossary.md"
PROFILES = SHARED / "profiles"
SKILLS = ROOT / "src" / "ios_spec_driven_installer" / "templates" / "content" / "skills"
LINT_SKILLS = ["mobile-spec", "mobile-prd", "mobile-design-direction", "mobile-screens", "mobile-wireframe", "mobile-flow",
               "mobile-logic", "mobile-roadmap", "mobile-trace", "mobile-onboarding", "mobile-app-imagery"]
COPIES = {"spec-conventions.md", "trace.py", "glossary.md"}
TEXT_SUFFIXES = {".md", ".json", ".txt", ".template"}
PLAIN_WORD = re.compile(r"[a-z][a-z0-9 -]*")
PT_SIZE = re.compile(r"\b\d+ ?pt\b")


def table_rows(text):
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


def spellings(cell):
    out = []
    for part in cell.split(","):
        part = part.strip().strip("`").strip()
        if part and part != "—":
            out.append(part)
    return out


def glossary_terms(text):
    return [r for r in table_rows(text) if "Legacy" in r]


def legacy_spellings(text):
    return {s: r["Term"].strip("`") for r in glossary_terms(text) for s in spellings(r["Legacy"])}


def platform_only(text):
    return [s for r in table_rows(text) if "Why banned in the spec" in r for s in spellings(r["Term"])]


def banned_spellings(text):
    return set(legacy_spellings(text)) | set(platform_only(text))


def strip_frontmatter(lines):
    if lines and lines[0].strip() == "---":
        for i, line in enumerate(lines[1:], 1):
            if line.strip() == "---":
                return [""] * (i + 1) + lines[i + 1:]
    return lines


def find_violations(text, banned):
    found = []
    for n, line in enumerate(strip_frontmatter(text.splitlines()), 1):
        spans = re.findall(r"`([^`]*)`", line)
        for s in sorted(banned):
            word = re.compile(r"(?<![\w.-])" + re.escape(s) + r"(?![\w-])")
            if any(word.search(span) for span in spans) if PLAIN_WORD.fullmatch(s) else word.search(line):
                found.append((n, s))
        if PT_SIZE.search(line):
            found.append((n, "pt"))
    return found


def lint_files():
    files = [SHARED / "spec-conventions.md"]
    for skill in LINT_SKILLS:
        for p in sorted((SKILLS / skill).rglob("*")):
            if p.is_file() and p.suffix in TEXT_SUFFIXES and p.name not in COPIES and not {"profiles", "platform"} & set(p.parts):
                files.append(p)
    return files


def scan():
    banned = banned_spellings(GLOSSARY.read_text(encoding="utf-8"))
    out = []
    for p in lint_files():
        text = p.read_text(encoding="utf-8")
        if p.name == "evals.json":
            text = "\n".join("" if '"prompt":' in line else line for line in text.splitlines())
        for n, s in find_violations(text, banned):
            out.append((p.relative_to(ROOT), n, s))
    return out


class VocabularyHelperTests(unittest.TestCase):
    TEXT = (
        "| Term | Kind | Definition | ios | android | Legacy |\n|---|---|---|---|---|---|\n"
        "| `modal` | nav | layer | sheet | dialog | `sheet` |\n"
        "| `shared-storage` | concept | shared | App Group | store | `App Group`, `Info.plist` |\n"
        "| `placeholder` | state | redacted | x | y | — |\n"
        "\n| Term | Platform | Why banned in the spec |\n|---|---|---|\n| `Swift`, `Xcode` | ios | toolchain |\n")

    def test_legacy_and_platform_only_are_read(self):
        self.assertEqual({"sheet": "modal", "App Group": "shared-storage", "Info.plist": "shared-storage"},
                         legacy_spellings(self.TEXT))
        self.assertEqual(["Swift", "Xcode"], platform_only(self.TEXT))

    def test_plain_word_matches_only_inside_backticks(self):
        banned = {"sheet", "App Group"}
        self.assertEqual([], find_violations("a bottom sheet of paper", banned))
        self.assertEqual([(1, "sheet")], find_violations("Nav: `sheet`", banned))
        self.assertEqual([(1, "App Group")], find_violations("uses the App Group container", banned))

    def test_frontmatter_and_unit_rule(self):
        banned = {"Swift"}
        self.assertEqual([], find_violations("---\ndescription: Swift\n---\nbody", banned))
        self.assertEqual([(1, "Swift")], find_violations("Swift body", banned))
        self.assertEqual([(1, "pt")], find_violations("a 16 pt margin", banned))


class GlossaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = GLOSSARY.read_text(encoding="utf-8")
        cls.rows = glossary_terms(cls.text)

    def test_every_term_has_a_definition_and_both_platform_columns(self):
        bad = [r["Term"] for r in self.rows if not (r["Definition"] and r["ios"] and r["android"])]
        self.assertEqual([], bad)

    def test_term_and_kind_pair_is_unique(self):
        pairs = Counter((r["Term"], r["Kind"]) for r in self.rows)
        self.assertEqual([], [p for p, n in pairs.items() if n > 1])

    def test_a_legacy_spelling_is_never_another_terms_name(self):
        names = {r["Term"].strip("`") for r in self.rows}
        clash = [(s, t) for s, t in legacy_spellings(self.text).items() if s in names and s != t]
        self.assertEqual([], clash)

    def test_a_legacy_spelling_belongs_to_one_term(self):
        owners = Counter(s for r in self.rows for s in spellings(r["Legacy"]))
        self.assertEqual([], [s for s, n in owners.items() if n > 1])


class ProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.glossary = glossary_terms(GLOSSARY.read_text(encoding="utf-8"))
        cls.profiles = {p.stem: p.read_text(encoding="utf-8") for p in sorted(PROFILES.glob("*.md"))}

    def column(self, profile, first):
        return {s for r in table_rows(self.profiles[profile]) if first in r for s in spellings(r[first])}

    def test_both_platforms_have_a_profile(self):
        self.assertEqual(["android", "ios"], sorted(self.profiles))

    def test_every_text_role_is_mapped_on_every_platform(self):
        roles = {r["Term"].strip("`") for r in self.glossary if r["Kind"] == "role"}
        for name in self.profiles:
            self.assertEqual(roles, self.column(name, "Role"), name)

    def test_every_extension_kind_is_listed_on_every_platform(self):
        kinds = {r["Term"].strip("`") for r in self.glossary if r["Kind"] == "ext-kind"}
        for name in self.profiles:
            self.assertEqual(kinds, self.column(name, "Kind"), name)

    def test_every_profile_sets_the_shared_parameters(self):
        for name in self.profiles:
            params = self.column(name, "Parameter")
            self.assertTrue({"min-touch-target", "screen-margin", "text-scaling", "largest-text",
                             "reduced-motion", "screen-reader"} <= params, name)

    def test_every_nav_and_entry_term_is_realised_on_every_platform(self):
        nav = {r["Term"].strip("`") for r in self.glossary if r["Kind"] == "nav"}
        entry = {r["Term"].strip("`") for r in self.glossary if r["Kind"] == "entry"}
        for name in self.profiles:
            self.assertEqual(nav, self.column(name, "Nav"), name)
            self.assertTrue(self.column(name, "Entry") <= entry, name)

    def test_every_profile_names_the_phone_target(self):
        for name in self.profiles:
            self.assertIn("phone", self.column(name, "Target"), name)


class SyncTests(unittest.TestCase):
    def test_glossary_and_profiles_are_shipped_to_every_spec_skill(self):
        for skill in ["mobile-prd", "mobile-design-direction", "mobile-screens", "mobile-wireframe",
                      "mobile-flow", "mobile-logic", "mobile-roadmap", "mobile-trace"]:
            ref = SKILLS / skill / "references"
            self.assertEqual(GLOSSARY.read_text(), (ref / "glossary.md").read_text(), skill)
            for p in PROFILES.glob("*.md"):
                self.assertEqual(p.read_text(), (ref / "profiles" / p.name).read_text(), f"{skill}/{p.name}")


class RenameTests(unittest.TestCase):
    OLD_STEMS = ["spec", "prd", "design-direction", "screens", "wireframe", "flow", "logic",
                 "roadmap", "trace", "onboarding", "app-imagery"]

    def test_only_the_swiftui_architect_keeps_the_ios_prefix(self):
        self.assertEqual(["ios-swiftui-architect"], sorted(p.name for p in SKILLS.glob("ios-*")))

    def test_every_chain_skill_exists_under_its_mobile_name(self):
        for stem in self.OLD_STEMS:
            self.assertTrue((SKILLS / f"mobile-{stem}" / "SKILL.md").is_file(), stem)

    def test_no_tracked_text_still_names_an_old_skill(self):
        old = re.compile(r"(?<![\w.-])ios-(?:" + "|".join(self.OLD_STEMS) + r")(?![\w]|-driven|-shared)")
        allowed = {"CHANGELOG.md", "src/ios_spec_driven_installer/installer.py", "tests/test_neutral_vocabulary.py"}
        files = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT, text=True).split("\0")
        left = []
        for f in files:
            if not f or f.startswith(".claude/") or f in allowed:
                continue
            try:
                text = (ROOT / f).read_text(encoding="utf-8")
            except (UnicodeDecodeError, FileNotFoundError):
                continue
            if old.search(text):
                left.append(f)
        self.assertEqual([], left)


class NeutralBodiesTests(unittest.TestCase):
    def test_spec_skills_use_only_neutral_vocabulary(self):
        found = scan()
        self.assertEqual([], [f"{p}:{n} {s}" for p, n, s in found][:20])


if __name__ == "__main__":
    if "--report" in sys.argv:
        found = scan()
        print(f"{len(found)} violations in {len({str(p) for p, _, _ in found})} files")
        for s, n in Counter(s for _, _, s in found).most_common(40):
            print(f"{n:5d}  {s}")
    else:
        unittest.main()
