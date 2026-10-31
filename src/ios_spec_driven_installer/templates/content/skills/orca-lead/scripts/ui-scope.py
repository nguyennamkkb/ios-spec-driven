#!/usr/bin/env python3
"""List the UI tests a diff touches, so the tester runs only those.

  ui-scope.py <base> [<head>] [--repo <path>] [--map <ui-scope.json>]

Prints one `--only-testing` argument per line, then [SHARED] files the lead
judges by hand (app shell, Core, DesignSystem).

The map lives in the project, default <main checkout>/.plans/ui-scope.json, written by the lead
from the UI-test table in CLAUDE.md (Project facts):
{
  "app": "MyApp",                         source folder (default: the .xcodeproj name)
  "uiTests": "MyAppUITests",              UI-test target folder (default: <app>UITests)
  "features": {"Home": ["HomeUITests", "AccessibilityAuditTests/testHome"]},   <app>/Features/<name>/
  "paths": {"MyApp/Features/Settings/Language": ["LanguageUITests"]},          extra prefixes
  "shared": ["MyApp/App/", "MyApp/Core/", "MyApp/DesignSystem/"],             default as shown
  "gallery": {"feature": "DebugGallery", "markers": ["Component Gallery"]}     optional
}
"""
import glob
import json
import os
import re
import subprocess
import sys


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout


def load_map(repo, path):
    if not path:
        common = git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()
        path = os.path.join(os.path.dirname(common), ".plans", "ui-scope.json")
    if not os.path.exists(path):
        print(f"[ERROR] no UI-test map at {path}; write it from the UI-test table in CLAUDE.md (see --help)")
        sys.exit(2)
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    app = cfg.get("app")
    if not app:
        projects = glob.glob(os.path.join(repo, "*.xcodeproj"))
        if not projects:
            print('[ERROR] set "app" in the map: no .xcodeproj at the repo root')
            sys.exit(2)
        app = os.path.basename(projects[0])[:-len(".xcodeproj")]
    cfg["app"] = app
    cfg.setdefault("uiTests", f"{app}UITests")
    cfg.setdefault("features", {})
    cfg.setdefault("paths", {})
    cfg["shared"] = tuple(cfg.get("shared") or [f"{app}/App/", f"{app}/Core/", f"{app}/DesignSystem/"])
    cfg.setdefault("gallery", {})
    return cfg


def test_blocks(text):
    starts = [(m.start(), m.group(1)) for m in re.finditer(r"func (test\w+)\(", text)]
    for index, (start, name) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else len(text)
        yield name, start, end, text[start:end]


def func_blocks(text):
    starts = [(m.start(), m.group(1)) for m in re.finditer(r"func (\w+)\(", text)]
    for index, (start, name) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else len(text)
        yield name, text[start:end]


def expand_markers(repo, ui_tests, markers):
    markers = set(markers)
    sources = [open(f"{repo}/{p}", encoding="utf-8").read() for p in git(repo, "ls-files", ui_tests).split() if p.endswith(".swift")]
    while True:
        grown = {name for text in sources for name, body in func_blocks(text)
                 if not name.startswith("test") and name not in markers and any(m in body for m in markers)}
        if not grown:
            return markers
        markers |= grown


def classes_using(repo, ui_tests, markers):
    markers = expand_markers(repo, ui_tests, markers)
    found = set()
    for path in git(repo, "ls-files", ui_tests).split():
        if not path.endswith("Tests.swift"):
            continue
        text = open(f"{repo}/{path}", encoding="utf-8").read()
        if not any(m in text for m in markers):
            continue
        name = path.rsplit("/", 1)[1][:-6]
        setup = any(n.startswith("setUp") and any(m in b for m in markers) for n, b in func_blocks(text))
        hits = [f"{name}/{test}" for test, _, _, body in test_blocks(text) if any(re.search(rf"\b{re.escape(m)}\b", body) if m.isidentifier() else m in body for m in markers)]
        found.update([name] if setup or not hits else hits)
    return found


def changed_tests(repo, rng, path):
    name = path.rsplit("/", 1)[1][:-6]
    lines = set()
    for hunk in re.finditer(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", git(repo, "diff", "-U0", rng, "--", path), re.M):
        first, count = int(hunk.group(1)), int(hunk.group(2) or 1)
        lines.update(range(first, first + max(count, 1)))
    text = open(f"{repo}/{path}", encoding="utf-8").read()
    hits = []
    for test, start, end, _ in test_blocks(text):
        first = text[:start].count("\n") + 1
        last = text[:end].count("\n") + 1
        if lines & set(range(first, last + 1)):
            hits.append(f"{name}/{test}")
    return hits or [name]


def helper_markers(repo, path):
    text = open(f"{repo}/{path}", encoding="utf-8").read()
    return re.findall(r"func (\w+)\(", text)


def changed_strings(repo, rng, path):
    values = []
    for line in git(repo, "diff", "-U0", rng, "--", path).splitlines():
        match = re.match(r'^-"[^"]+"\s*=\s*"(.+)";$', line)
        if match:
            values.append(match.group(1))
    return values


def option(name):
    if name in sys.argv:
        i = sys.argv.index(name)
        value = sys.argv[i + 1]
        del sys.argv[i:i + 2]
        return value
    return None


def main():
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        return
    repo = option("--repo") or "."
    map_path = option("--map")
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    cfg = load_map(repo, map_path)
    app, ui = cfg["app"], cfg["uiTests"]
    gallery = cfg["gallery"]
    rng = f"{args[0]}...{args[1] if len(args) > 1 else 'HEAD'}"
    tests, shared = set(), []
    for path in git(repo, "diff", "--name-only", rng).split():
        for prefix, extra in cfg["paths"].items():
            if path.startswith(prefix):
                tests.update(extra)
        feature = re.match(rf"{re.escape(app)}/Features/([^/]+)/", path)
        if feature and feature.group(1) in cfg["features"]:
            tests.update(cfg["features"][feature.group(1)])
        elif feature and gallery and feature.group(1) == gallery.get("feature"):
            tests.update(classes_using(repo, ui, gallery.get("markers", [])))
        elif path.startswith(f"{ui}/") and path.endswith("Tests.swift"):
            tests.update(changed_tests(repo, rng, path))
        elif path.startswith(f"{ui}/") and path.endswith(".swift"):
            tests.update(classes_using(repo, ui, helper_markers(repo, path)))
        elif path.endswith("en.lproj/Localizable.strings"):
            tests.update(classes_using(repo, ui, [f'"{v}"' for v in changed_strings(repo, rng, path)]))
        elif path.startswith(cfg["shared"]):
            shared.append(path)
    tests = {t for t in tests if "/" not in t or t.split("/")[0] not in tests}
    for test in sorted(tests):
        print(f"--only-testing {ui}/{test}")
    for path in shared:
        print(f"[SHARED] {path}")
    if not tests:
        print("[NONE] no UI test maps to this diff")


if __name__ == "__main__":
    main()
