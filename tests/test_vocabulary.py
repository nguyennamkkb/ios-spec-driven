"""trace.py reads the spec vocabulary from glossary.md and profiles/: neutral terms pass,
legacy spellings pass with a [deprecated] warning, unknown terms fail, and 01-prd's
`platforms:` selects the profiles."""

import importlib.util
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_ios_spec_trace as base  # noqa: E402

TRACE, build = base.TRACE, base.build

spec = importlib.util.spec_from_file_location("mobile_trace", TRACE)
trace = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trace)


def neutral(files):
    return {rel: text.replace("iphone", "phone").replace(" pt (@3x ", " px (3× ").replace(" pt |", " px |") for rel, text in files.items()}


def with_prd(files, old, new):
    files = dict(files)
    files["01-prd.md"] = files["01-prd.md"].replace(old, new)
    return files


class VocabularyUnit(unittest.TestCase):
    def test_read_platforms_defaults_to_ios(self):
        self.assertEqual(["ios"], trace.read_platforms(""))
        self.assertEqual(["ios", "android"], trace.read_platforms("[ios, android]"))
        self.assertEqual(["android"], trace.read_platforms("android"))

    def test_canonical_maps_legacy_and_flags_it(self):
        v = trace.load_vocabulary(["ios"])
        self.assertEqual(("modal", True), v.canonical("nav", "sheet"))
        self.assertEqual(("modal", False), v.canonical("nav", "modal"))
        self.assertEqual(("modal-full", True), v.canonical("nav", "fullScreenCover"))
        self.assertEqual(("phone", True), v.canonical("target", "iphone"))
        self.assertEqual(("ongoing-activity", True), v.canonical("entry", "live-activity"))
        self.assertEqual(("display", True), v.canonical("role", "largetitle"))
        self.assertEqual(("caption", False), v.canonical("role", "caption"))
        self.assertEqual(("extension:quick-action", True), v.canonical_target("extension:intents"))

    def test_unknown_term_is_returned_unchanged(self):
        v = trace.load_vocabulary(["ios"])
        self.assertEqual(("tv", False), v.canonical("target", "tv"))

    def test_profiles_decide_which_extension_kinds_exist(self):
        ios, android = trace.load_vocabulary(["ios"]), trace.load_vocabulary(["android"])
        self.assertIn("web-extension", ios.extension_kinds)
        self.assertNotIn("web-extension", android.extension_kinds)
        both = trace.load_vocabulary(["ios", "android"])
        self.assertTrue(ios.extension_kinds <= both.extension_kinds)

    def test_missing_profile_is_an_error(self):
        with self.assertRaises(trace.VocabularyError):
            trace.load_vocabulary(["tv"])


class VocabularyScan(unittest.TestCase):
    scan = base.TraceScan.scan
    assert_error = base.TraceScan.assert_error

    def test_neutral_spec_is_clean_without_warnings(self):
        res = self.scan(neutral(build()))
        self.assertEqual(0, res.returncode, res.stdout)
        self.assertNotIn("[deprecated]", res.stdout)

    def test_legacy_spec_is_clean_with_deprecated_warning(self):
        res = self.scan(build())
        self.assertEqual(0, res.returncode, res.stdout)
        self.assertIn("[deprecated]", res.stdout)
        self.assertIn("target 'iphone' is now 'phone'", res.stdout)

    def test_android_platform_accepts_the_neutral_spec(self):
        files = with_prd(neutral(build()), "targets:", "platforms: android\ntargets:")
        files["02-design-direction.md"] = files["02-design-direction.md"].replace("| Touch target | 44 px |", "| Touch target | 48 px |")
        res = self.scan(files)
        self.assertEqual(0, res.returncode, res.stdout)

    def test_android_profile_raises_the_touch_target_minimum(self):
        self.assert_error(with_prd(neutral(build()), "targets:", "platforms: android\ntargets:"),
                          "Touch target must be at least 48 px")

    def test_unknown_target_is_an_error(self):
        self.assert_error(with_prd(neutral(build()), "targets: phone, widget", "targets: phone, widget, tv"),
                          "unknown target 'tv'")

    def test_extension_kind_missing_on_the_selected_platform_is_unknown(self):
        files = with_prd(neutral(build()), "targets: phone, widget",
                         "platforms: android\ntargets: phone, widget, extension:web-extension")
        self.assert_error(files, "unknown target 'extension:web-extension'")

    def test_platform_without_a_profile_is_an_error(self):
        self.assert_error(with_prd(neutral(build()), "targets:", "platforms: tv\ntargets:"), "no profile")


if __name__ == "__main__":
    unittest.main()
