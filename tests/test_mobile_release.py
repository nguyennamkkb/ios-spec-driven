"""release_check.py finds the release gaps that reached real builds: a missing language,
an untranslated permission text, a store field over its limit, a wrong image, a test ad id."""

import json
import plistlib
import re
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "src/ios_spec_driven_installer/templates/content/skills/mobile-release"
SCRIPT = SKILL / "scripts/release_check.py"
APP = ["en", "vi", "ja", "ko", "zh-Hans", "zh-Hant", "de", "fr", "es", "it", "pt-BR", "nl"]
STORE = ["en-US", "vi", "ja", "ko", "zh-Hans", "zh-Hant", "de-DE", "fr-FR", "es-ES", "it", "pt-BR", "nl-NL"]
TEST_AD = "ca-app-pub-3940256099942544~1458002511"


def png(width, height, color=2):
    return b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + struct.pack(">IIBBBBB", width, height, 8, color, 0, 0, 0) + b"\0" * 4 + b"IDAT"


def jpeg(width, height):
    return b"\xff\xd8\xff\xe0\x00\x04\x00\x00\xff\xc0\x00\x11\x08" + struct.pack(">HH", height, width) + b"\x03" + b"\0" * 9


class ReleaseCheck(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="release-check-")
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def run_check(self, *args):
        res = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)
        self.assertEqual("", res.stderr)
        return res.returncode, res.stdout

    def assert_ok(self, *args):
        code, out = self.run_check(*args)
        self.assertEqual(0, code, out)
        return out

    def assert_fails(self, text, *args):
        code, out = self.run_check(*args)
        self.assertEqual(1, code, out)
        self.assertIn(text, out)

    def tables(self, **override):
        for language in APP:
            folder = self.dir / f"App/{language}.lproj"
            folder.mkdir(parents=True)
            text = override.get(language.replace("-", "_"), '/* "old" = "x"; */\n"home.main.title" = "Hi %@";\n"home.main.count" = "%d of %d";\n')
            (folder / "Localizable.strings").write_text(text, encoding="utf-8")

    def test_twelve_equal_tables_pass(self):
        self.tables(ja='"home.main.title" = "%@さん";\n"home.main.count" = "%2$d / %1$d";\n')
        self.assertIn("2 keys, 12 languages", self.assert_ok("l10n", self.dir))

    def test_missing_language_key_and_format_fail(self):
        self.tables(de='"home.main.title" = "Hallo";\n')
        (self.dir / "App/nl.lproj/Localizable.strings").unlink()
        self.assert_fails("[de]: 1 keys missing: home.main.count", "l10n", self.dir)
        self.assert_fails("format of 'home.main.title'", "l10n", self.dir)
        self.assert_fails("language nl missing", "l10n", self.dir)

    def test_catalog_needs_every_language(self):
        unit = {"stringUnit": {"state": "translated", "value": "x"}}
        entry = {"localizations": {l: unit for l in APP if l not in ("en", "ko")}}
        (self.dir / "A.xcstrings").write_text(json.dumps({"sourceLanguage": "en", "strings": {"Hi": entry, "Raw": {"shouldTranslate": False}}}))
        code, out = self.run_check("l10n", self.dir)
        self.assertEqual((1, 1), (code, out.count("[FAIL]")), out)
        self.assertIn("[ko]: 1 strings", out)

    def listing(self, **changes):
        data = {}
        for locale in STORE:
            data[locale] = {"name": "Brand: Maker", "subtitle": "Photo frames", "keywords": "diary,mood", "promo": "Hello",
                            "description": f"{locale} https://a.b/terms https://a.b/privacy", "iap": [{"id": "p.year", "name": "Pro", "description": "All"}]}
        for locale, fields in changes.items():
            locale = locale.replace("_", "-")
            if fields is None:
                del data[locale]
            else:
                data[locale].update(fields)
        path = self.dir / "localizations.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def test_listing(self):
        self.assert_ok("listing", self.listing())
        self.assert_fails("locale vi missing", "listing", self.listing(vi=None))
        self.assert_fails("name is 31 characters", "listing", self.listing(it={"name": "x" * 31}))
        self.assert_fails("space next to a comma", "listing", self.listing(ko={"keywords": "a, b"}))
        self.assert_fails("already in name or subtitle: maker", "listing", self.listing(ja={"keywords": "maker,b"}))
        self.assert_fails("shows a price", "listing", self.listing(fr_FR={"promo": "9,99 € par an"}))
        self.assert_fails("still the English text", "listing", self.listing(nl_NL={"description": "en-US https://a.b/terms https://a.b/privacy"}))

    def test_keyword_limit_counts_characters_not_bytes(self):
        self.assert_ok("listing", self.listing(ja={"keywords": "写真" * 50}))

    def images(self):
        for locale in STORE:
            folder = self.dir / locale
            folder.mkdir()
            for n in range(1, 7):
                (folder / f"iphone-0{n}.jpg").write_bytes(jpeg(1206, 2622))
            (folder / "header.png").write_bytes(png(3840, 1646))
            (folder / "search.jpg").write_bytes(jpeg(1920, 1280))

    def test_images(self):
        self.images()
        self.assert_ok("images", self.dir)
        self.assert_fails("0 ipad images", "images", self.dir, "--devices", "iphone,ipad")
        (self.dir / "vi/header.png").write_bytes(png(3840, 1646, color=6))
        self.assert_fails("vi/header.png: has an alpha channel", "images", self.dir)
        (self.dir / "ko/iphone-02.jpg").write_bytes(jpeg(1290, 2796))
        self.assert_fails("ko/iphone-02.jpg: 1290×2796", "images", self.dir)
        (self.dir / "de-DE/search.jpg").unlink()
        self.assert_fails("de-DE: 0 search images", "images", self.dir)

    def app(self, **info):
        app = self.dir / "My.app"
        app.mkdir(exist_ok=True)
        base = {"CFBundleShortVersionString": "1.0", "CFBundleVersion": "1", "ITSAppUsesNonExemptEncryption": False,
                "NSCameraUsageDescription": "Take a photo."}
        (app / "Info.plist").write_bytes(plistlib.dumps({**base, **info}))
        (app / "PrivacyInfo.xcprivacy").write_bytes(plistlib.dumps({"NSPrivacyTracking": False}))
        for language in APP:
            (app / f"{language}.lproj").mkdir(exist_ok=True)
            (app / f"{language}.lproj/InfoPlist.strings").write_bytes(plistlib.dumps({"NSCameraUsageDescription": "x"}, fmt=plistlib.FMT_BINARY))
        return app

    def test_bundle(self):
        self.assert_ok("bundle", self.app())
        self.assert_fails("permission texts not translated: NSUserTrackingUsageDescription", "bundle", self.app(NSUserTrackingUsageDescription="Ads"))
        self.assert_fails("not an App Store key", "bundle", self.app(RevenueCatAPIKey="test_abc"))
        self.assert_fails("Google's test ad ids", "bundle", self.app(GADApplicationIdentifier=TEST_AD))
        self.assert_fails("unresolved", "bundle", self.app(GADApplicationIdentifier="$(ADMOB_APP_ID)"))
        (self.app() / "Products.storekit").write_text("{}")
        self.assert_fails("StoreKit test file", "bundle", self.dir / "My.app")
        self.assert_fails("no Info.plist", "bundle", self.dir)

    def test_every_file_the_skill_names_exists(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        named = set(re.findall(r"(?:references|assets|scripts)/[\w.-]+\.(?:md|py)", text))
        shipped = {str(p.relative_to(SKILL)) for d in ("references", "assets", "scripts") for p in (SKILL / d).glob("*.*") if p.suffix in (".md", ".py")}
        self.assertLessEqual(named - {"references/analytics-firebase.md"}, shipped)
        self.assertEqual(set(), {f for f in shipped if f.startswith("references/")} - named, "reference nobody is sent to")


if __name__ == "__main__":
    unittest.main()
