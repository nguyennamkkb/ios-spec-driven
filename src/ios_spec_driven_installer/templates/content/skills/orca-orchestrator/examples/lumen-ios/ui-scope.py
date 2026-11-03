#!/usr/bin/env python3
"""List the UI tests a diff touches, so the tester runs only those.

  ui-scope.py <base> [<head>] [--repo <path>]

Prints one `--only-testing` argument per line, then [SHARED] files the lead
judges by hand (app shell, Core, DesignSystem). Source of the map: the UI-test
table in CLAUDE.md (Project facts).
"""
import re
import subprocess
import sys

FEATURES = {
    "Onboarding": ["OnboardingFlowTests", "OnboardingUITests", "AccessibilityAuditTests/testOnboardingAuditsWelcomeToFirstWallpaper", "AccessibilityAuditTests/testOnboardingAuditsSeeItLiveAndPhotosAccess"],
    "Paywall": ["ProFlowTests", "OnboardingFlowTests", "AccessibilityAuditTests/testPaywall"],
    "ChoosePhoto": ["CreateProjectFlowTests", "AccessibilityAuditTests/testChoosePhoto"],
    "Home": ["CreateProjectFlowTests", "LibraryUITests", "RotationUITests", "AccessibilityAuditTests/testHome"],
    "Crop": ["CreateProjectFlowTests", "ProFlowTests", "SplitUITests", "AccessibilityAuditTests/testPhotoAndCrop"],
    "Editor": ["CutoutUITests", "MotionUITests", "TemplatesUITests", "DecorateFlowTests", "EditorCanvasUITests", "EditorKeyboardUITests", "AccessibilityAuditTests/testEditorAuditsEditorAndItsSheets"],
    "Stickers": ["CutoutUITests", "FinishUITests", "DecorateFlowTests", "StickerPickerUITests", "AccessibilityAuditTests/testEditorAuditsEditorAndItsSheets"],
    "TextEmoji": ["DecorateFlowTests", "StickerPickerUITests", "AccessibilityAuditTests/testEditorAuditsEditorAndItsSheets"],
    "Adjust": ["AdjustUITests", "AccessibilityAuditTests/testLargestTextScreens"],
    "Layers": ["CutoutUITests", "DecorateFlowTests", "AccessibilityAuditTests/testEditorAuditsEditorAndItsSheets"],
    "Preview": ["PreviewSaveFlowTests", "LiveFormatUITests", "SplitUITests", "AccessibilityAuditTests/testEditorAuditsEditorAndItsSheets"],
    "ExportSuccess": ["PreviewSaveFlowTests", "AccessibilityAuditTests/testExportSuccess"],
    "Templates": ["TemplatesUITests"],
    "Settings": ["RotationUITests", "LibraryUITests", "AnalyticsLogUITests", "ProFlowTests", "AccessibilityAuditTests/testSettings"],
    "Rotation": ["RotationUITests"],
}
EXTRA = {
    "Lumen/Features/Settings/Language": ["LanguageUITests", "AccessibilityAuditTests/testLanguage"],
}
DEBUG_GALLERY_MARKERS = ["Component Gallery", "DebugMenuView", "openSampleEditor"]
SHARED = ("Lumen/App/", "Lumen/Core/", "Lumen/DesignSystem/")


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout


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


def expand_markers(repo, markers):
    markers = set(markers)
    sources = [open(f"{repo}/{p}", encoding="utf-8").read() for p in git(repo, "ls-files", "LumenUITests").split() if p.endswith(".swift")]
    while True:
        grown = {name for text in sources for name, body in func_blocks(text)
                 if not name.startswith("test") and name not in markers and any(m in body for m in markers)}
        if not grown:
            return markers
        markers |= grown


def classes_using(repo, markers):
    markers = expand_markers(repo, markers)
    found = set()
    for path in git(repo, "ls-files", "LumenUITests").split():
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


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--repo")]
    repo = "."
    if "--repo" in sys.argv:
        repo = sys.argv[sys.argv.index("--repo") + 1]
        args = [a for a in args if a != repo]
    if not args:
        print(__doc__)
        sys.exit(1)
    rng = f"{args[0]}...{args[1] if len(args) > 1 else 'HEAD'}"
    tests, shared = set(), []
    for path in git(repo, "diff", "--name-only", rng).split():
        for prefix, extra in EXTRA.items():
            if path.startswith(prefix):
                tests.update(extra)
        feature = re.match(r"Lumen/Features/([^/]+)/", path)
        if feature and feature.group(1) in FEATURES:
            tests.update(FEATURES[feature.group(1)])
        elif feature and feature.group(1) == "DebugGallery":
            tests.update(classes_using(repo, DEBUG_GALLERY_MARKERS))
        elif path.startswith("LumenUITests/") and path.endswith("Tests.swift"):
            tests.update(changed_tests(repo, rng, path))
        elif path.startswith("LumenUITests/") and path.endswith(".swift"):
            tests.update(classes_using(repo, helper_markers(repo, path)))
        elif path.endswith("en.lproj/Localizable.strings"):
            tests.update(classes_using(repo, [f'"{v}"' for v in changed_strings(repo, rng, path)]))
        elif path.startswith(SHARED):
            shared.append(path)
    tests = {t for t in tests if "/" not in t or t.split("/")[0] not in tests}
    for test in sorted(tests):
        print(f"--only-testing LumenUITests/{test}")
    for path in shared:
        print(f"[SHARED] {path}")
    if not tests:
        print("[NONE] no UI test maps to this diff")


if __name__ == "__main__":
    main()
